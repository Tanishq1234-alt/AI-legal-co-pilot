import { createContext, useContext, useMemo, useState, useCallback, createElement } from 'react'
import { uploadContract, reviewContract } from '../services/api'
import { parseAgentResponse } from '../utils/parseAgentResponse'

const ReviewStoreContext = createContext(null)

export const ReviewStoreProvider = ({ children }) => {
  const [uploadedFile, setUploadedFile] = useState(null)
  const [extractedClauses, setExtractedClauses] = useState([])
  const [reviewResults, setReviewResults] = useState([])
  const [riskSummary, setRiskSummary] = useState({ CRITICAL: 0, HIGH: 0, MEDIUM: 0, LOW: 0 })
  const [isUploading, setIsUploading] = useState(false)
  const [isReviewing, setIsReviewing] = useState(false)
  const [uploadProgress, setUploadProgress] = useState(0)
  const [error, setError] = useState(null)

  const uploadFile = useCallback(async (file) => {
    if (!file) return

    setUploadedFile(file)
    setIsUploading(true)
    setError(null)

    try {
      const progressInterval = setInterval(() => {
        setUploadProgress(prev => {
          if (prev >= 90) clearInterval(progressInterval)
          return prev + 10
        })
      }, 200)

      const response = await uploadContract(file)

      clearInterval(progressInterval)
      setUploadProgress(100)

      if (response.clauses) {
        const clauses = response.clauses.map(c => c.text || c)
        setExtractedClauses(clauses)
      }
    } catch (err) {
      setError(err.message || 'File upload failed')
      console.error('Error uploading file:', err)
    } finally {
      setIsUploading(false)
      setTimeout(() => setUploadProgress(0), 1000)
    }
  }, [])

  const startReview = useCallback(async () => {
    if (!extractedClauses || extractedClauses.length === 0) {
      setError('No clauses to review')
      return
    }

    setIsReviewing(true)
    setError(null)

    try {
      const response = await reviewContract(extractedClauses)

      if (response.results) {
        const results = response.results.map(result => {
          let blocks = []

          try {
            blocks = parseAgentResponse(result.analysis || '')
          } catch (e) {
            console.error('Parser failed:', e)
            blocks = []
          }

          return {
            clause_text: result.clause_text,
            analysis: result.analysis,
            blocks: blocks || []
          }
        })
        setReviewResults(results)
      }

      if (response.risk_summary) {
        setRiskSummary(response.risk_summary)
      }
    } catch (err) {
      setError(err.message || 'Review failed')
      console.error('Error reviewing contract:', err)
    } finally {
      setIsReviewing(false)
    }
  }, [extractedClauses])

  const reset = useCallback(() => {
    setUploadedFile(null)
    setExtractedClauses([])
    setReviewResults([])
    setRiskSummary({ CRITICAL: 0, HIGH: 0, MEDIUM: 0, LOW: 0 })
    setIsUploading(false)
    setIsReviewing(false)
    setUploadProgress(0)
    setError(null)
  }, [])

  const store = useMemo(() => ({
    uploadedFile,
    extractedClauses,
    reviewResults,
    riskSummary,
    isUploading,
    isReviewing,
    uploadProgress,
    error,
    uploadFile,
    startReview,
    reset,
    setReviewResults,
    setRiskSummary,
    setIsReviewing,
    setExtractedClauses
  }), [
    uploadedFile,
    extractedClauses,
    reviewResults,
    riskSummary,
    isUploading,
    isReviewing,
    uploadProgress,
    error,
    uploadFile,
    startReview,
    reset,
  ])

  return createElement(ReviewStoreContext.Provider, { value: store }, children)
}

export const useReviewStore = () => {
  const context = useContext(ReviewStoreContext)
  if (!context) {
    throw new Error('useReviewStore must be used within ReviewStoreProvider')
  }
  return context
}
