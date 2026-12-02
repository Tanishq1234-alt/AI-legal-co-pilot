import { useState, useCallback } from 'react'
import { queryAgent, clearHistory } from '../services/api'
import { parseAgentResponse } from '../utils/parseAgentResponse'

let messageId = 0

const getId = () => {
  messageId += 1
  return messageId.toString()
}

export const useChatStore = () => {
  const [messages, setMessages] = useState([])
  const [isLoading, setIsLoading] = useState(false)
  const [error, setError] = useState(null)
  const sessionId = 'default'

  const sendMessage = useCallback(async (question) => {
    if (!question.trim()) return

    // Add user message
    const userMessage = {
      id: getId(),
      role: 'user',
      content: question,
      timestamp: new Date(),
      blocks: []
    }
    
    setMessages(prev => [...prev, userMessage])
    setIsLoading(true)
    setError(null)

    try {
      const response = await queryAgent(question, sessionId)
      
      // Parse the agent response into blocks
      const blocks = parseAgentResponse(response.answer || response.content || '')
      
      const assistantMessage = {
        id: getId(),
        role: 'assistant',
        content: response.answer || response.content || '',
        timestamp: new Date(response.timestamp || new Date()),
        blocks: blocks
      }
      
      setMessages(prev => [...prev, assistantMessage])
    } catch (err) {
      setError(err.message || 'Failed to get response from agent')
      console.error('Error querying agent:', err)
    } finally {
      setIsLoading(false)
    }
  }, [sessionId])

  const clearChatHistory = useCallback(async () => {
    try {
      await clearHistory()
      setMessages([])
      setError(null)
      messageId = 0
    } catch (err) {
      setError(err.message || 'Failed to clear history')
      console.error('Error clearing history:', err)
    }
  }, [])

  const setErrors = useCallback((msg) => {
    setError(msg)
  }, [])

  return {
    messages,
    isLoading,
    error,
    sessionId,
    sendMessage,
    clearHistory: clearChatHistory,
    setError: setErrors
  }
}
