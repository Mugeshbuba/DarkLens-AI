
import { useEffect, useState } from 'react'
import './App.css'

function App() {
  const [backendStatus, setBackendStatus] = useState('Checking...')
  const [websiteUrl, setWebsiteUrl] = useState('')
  const [auditMessage, setAuditMessage] = useState('')
  const [auditResult, setAuditResult] = useState(null)
  const [isSubmitting, setIsSubmitting] = useState(false)

  // Check backend connection
useEffect(() => {
fetch('https://darklens-ai.onrender.com/health')
    .then(response => response.json())
    .then(data => {
      setBackendStatus(
        data.status === 'healthy' ? 'Connected' : 'Unavailable'
      )
    })
    .catch(() => setBackendStatus('Disconnected'))
}, [])

  // Submit website URL and inspect website
  const handleStartAudit = async () => {
    if (!websiteUrl.trim()) {
      setAuditMessage('Please enter a website URL.')
      setAuditResult(null)
      return
    }

    setIsSubmitting(true)
    setAuditMessage('')
    setAuditResult(null)

    try {
  const response = await fetch('https://darklens-ai.onrender.com/audit', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          website_url: websiteUrl.trim()
        })
      })

      const data = await response.json()

      if (!response.ok) {
        const detail = data.detail
        const message =
          typeof detail === 'string'
            ? detail
            : detail?.message || 'Website inspection failed.'

        throw new Error(message)
      }

      setAuditResult(data)
      setAuditMessage('Website inspection completed successfully!')

    } catch (error) {
      setAuditMessage(
        error.message || 'Unable to connect to the backend.'
      )
    } finally {
      setIsSubmitting(false)
    }
  }

  return (
    <div className="app">

      {/* Navigation */}
      <header className="header">
        <div className="logo">
          <span className="logo-icon">D</span>
          <span>DarkLens <strong>AI</strong></span>
        </div>

        <nav>
          <a href="#home">Home</a>
          <a href="#about">About</a>
          <a href="#how-it-works">How It Works</a>
        </nav>

        <button
          className="header-button"
          onClick={() =>
            document.getElementById('website-audit')?.scrollIntoView({
              behavior: 'smooth'
            })
          }
        >
          Start Audit
        </button>
      </header>

      {/* Main Section */}
      <main id="home" className="hero">
        <div className="hero-content">

          <div className="connection-status">
            <span
              className={`status-dot ${
                backendStatus === 'Connected' ? 'connected' : ''
              }`}
            ></span>
            Backend: {backendStatus}
          </div>

          <span className="tag">
            AI-POWERED WEBSITE TRANSPARENCY
          </span>

          <h1>
            See Beyond the Design.
            <br />
            <span>Detect the Deception.</span>
          </h1>

          <p>
            DarkLens AI analyses e-commerce shopping journeys
            to identify potentially deceptive design patterns
            and reveal what websites may be hiding.
          </p>

          {/* Website URL Input */}
          <div className="audit-box" id="website-audit">
            <input
              type="url"
              placeholder="Enter an e-commerce website URL..."
              value={websiteUrl}
              onChange={e => setWebsiteUrl(e.target.value)}
              onKeyDown={e => {
                if (e.key === 'Enter') handleStartAudit()
              }}
            />

            <button
              onClick={handleStartAudit}
              disabled={isSubmitting}
            >
              {isSubmitting ? 'Inspecting Website...' : 'Start Website Audit →'}
            </button>
          </div>

          {auditMessage && (
            <p className="audit-message" role="status">
              {auditMessage}
            </p>
          )}

          <div className="hero-note">
            Evidence-based analysis · Automated browsing · Transparent reports
          </div>

          {/* Website Inspection Results */}
          {auditResult && (
            <section className="inspection-results">

              <div className="results-heading">
                <div>
                  <span className="results-label">AUDIT RESULTS</span>
                  <h2>Website Inspection</h2>
                </div>

                <span className="result-status">
                  <span className="status-dot connected"></span>
                  Inspected
                </span>
              </div>

              <div className="result-grid">

                <div className="result-card">
                  <span>Website Title</span>
                  <strong>{auditResult.page_title || 'Not available'}</strong>
                </div>

                <div className="result-card">
                  <span>HTTP Status</span>
                  <strong>{auditResult.http_status ?? 'Not available'}</strong>
                </div>

                <div className="result-card full-width">
                  <span>Website URL</span>
                  <strong className="url-text">
                    {auditResult.website_url}
                  </strong>
                </div>

                <div className="result-card full-width">
                  <span>Collected Page Text</span>
                  <p className="page-text">
                    {auditResult.page_text || 'No page text collected.'}
                  </p>
                </div>

              </div><div className="detector-analysis">
  <div className="results-heading">
    <div>
      <span className="results-label">DARK PATTERN ANALYSIS</span>
      <h2>Detection Results</h2>
    </div>
  </div>

  {auditResult.dark_pattern_analysis && (
    <div className="result-grid">
      {Object.entries(auditResult.dark_pattern_analysis).map(
        ([key, detector]) => (
          <div className="result-card" key={key}>
            <span>{detector.pattern}</span>

            <strong>
              {detector.status}
            </strong>

            <p>
              Signal Score:{" "}
              {detector.signal_score ?? detector.confidence ?? 0}
            </p>

            {detector.evidence?.length > 0 && (
              <div>
                <span>Evidence:</span>
                <ul>
                  {detector.evidence.map((item, index) => (
                    <li key={index}>
                      {item.text || item.matched_text}
                    </li>
                  ))}
                </ul>
              </div>
            )}

            <p className="page-text">
              {detector.message}
            </p>
          </div>
        )
      )}
    </div>
  )}
</div>

<p className="results-note">
  Detection results represent potential signals based on collected website text.
  Additional evidence and contextual review are required to confirm deceptive design.
</p>

          
            </section>
          )}

        </div>
      </main>
    </div>
  )
}

export default App
