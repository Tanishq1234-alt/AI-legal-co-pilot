import logging
import asyncio
from functools import partial
from time import sleep
from fastapi import APIRouter, Depends, HTTPException
from src.api.models.request_models import ReviewRequest
from src.api.models.response_models import ReviewResponse
from src.api.dependencies import get_agent

router = APIRouter()
logger = logging.getLogger("legal_ai_copilot_api")

@router.post("/review", response_model=ReviewResponse)
async def review_clauses(request: ReviewRequest, agent=Depends(get_agent)):
    """
    Takes a list of NDA clause texts and runs each through the agent pipeline for risk analysis.
    - Request body: ReviewRequest
    - Response body: ReviewResponse
    Returns risk summary and per-clause analysis. Handles errors per clause and rate limits.
    """
    if not request.clauses or not isinstance(request.clauses, list):
        logger.error("No clauses provided in /api/review")
        raise HTTPException(status_code=400, detail="Clauses list cannot be empty.")
    results = []
    risk_summary = {"CRITICAL": 0, "HIGH": 0, "MEDIUM": 0, "LOW": 0}
    for clause in request.clauses:
        query = f"Review this NDA clause and identify any risks: {clause}"
        try:
            loop = asyncio.get_event_loop()
            analysis = await loop.run_in_executor(
                None, partial(agent.ask, query)
            )
            # Count risk levels
            for level in risk_summary.keys():
                if level in analysis:
                    risk_summary[level] += 1
            results.append({"clause_text": clause, "analysis": analysis})
        except Exception as e:
            logger.error(f"Error processing clause in /api/review: {e}")
            results.append({
                "clause_text": clause,
                "analysis": "Error processing clause — manual review required"
            })
        await asyncio.sleep(1)  # 1 second delay to avoid rate limits
    response = ReviewResponse(
        total_clauses=len(request.clauses),
        results=results,
        risk_summary=risk_summary,
        session_id=request.session_id
    )
    logger.info(f"/api/review completed: {len(request.clauses)} clauses")
    return response
