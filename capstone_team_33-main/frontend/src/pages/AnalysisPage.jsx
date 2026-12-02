import { useNavigate } from 'react-router-dom'
import Sidebar from '../components/layout/Sidebar'
import ChatHistory from '../components/chat/ChatHistory'
import ChatInput from '../components/chat/ChatInput'
import ContractUpload from '../components/upload/ContractUpload'
import { useChatStore } from '../store/useChatStore'
import { useReviewStore } from '../store/useReviewStore'

export default function AnalysisPage() {
  const navigate = useNavigate()
  const chatStore = useChatStore()
  const reviewStore = useReviewStore()

  const handleSendMessage = (question) => {
    chatStore.sendMessage(question)
  }

  const handleNewSession = () => {
    chatStore.clearHistory()
  }

  const handleUpload = async (file) => {
    await reviewStore.uploadFile(file)
  }

  // ✅ FINAL CORRECT LOGIC
  const handleStartReview = async () => {
    try {
      if (!reviewStore.extractedClauses || reviewStore.extractedClauses.length === 0) {
        alert("No clauses to review")
        return
      }

      // 🔥 USE STORE FUNCTION (IMPORTANT)
      await reviewStore.startReview()

      // 🔥 navigate AFTER results are stored
      navigate('/review')

    } catch (err) {
      console.error("Review failed:", err)
      alert("Review failed")
    }
  }

  const handleSelectMessage = (messageId) => {
    const element = document.getElementById(`msg-${messageId}`)
    if (element) {
      element.scrollIntoView({ behavior: 'smooth' })
    }
  }

  return (
    <div className="flex w-full h-full bg-surface-50">
      <Sidebar 
        messages={chatStore.messages} 
        onSelectMessage={handleSelectMessage} 
        onClearHistory={handleNewSession} 
      />
      
      <div className="flex-1 flex flex-col bg-white">
        <ChatHistory 
          messages={chatStore.messages} 
          isLoading={chatStore.isLoading} 
        />
        <ChatInput 
          onSend={handleSendMessage} 
          isLoading={chatStore.isLoading} 
        />
      </div>

      <ContractUpload
        onUpload={handleUpload}
        onReview={handleStartReview}
        isUploading={reviewStore.isUploading}
        uploadProgress={reviewStore.uploadProgress}
        extractedClauses={reviewStore.extractedClauses}
      />
    </div>
  )
}