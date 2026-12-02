import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App.jsx'
import { ReviewStoreProvider } from './store/useReviewStore'
import './index.css'

ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <ReviewStoreProvider>
      <App />
    </ReviewStoreProvider>
  </React.StrictMode>,
)
