
import { useState, useEffect } from 'react';
import { askQuestion, checkStatus, submitFeedback } from './api';
import './App.css';

function App() {
  const [question, setQuestion] = useState('');
  const [response, setResponse] = useState(null);
  const [loading, setLoading] = useState(false);
  const [status, setStatus] = useState('checking...');
  const [error, setError] = useState('');
  const [feedbackGiven, setFeedbackGiven] = useState(false);

  useEffect(() => {
    checkStatus().then(res => setStatus(res.status === 'ok' ? 'Online' : 'Offline'));
  }, []);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!question.trim()) return;

    setLoading(true);
    setError('');
    setResponse(null);
    setFeedbackGiven(false);

    try {
      const res = await askQuestion(question);
      setResponse(res);
    } catch (err) {
      setError('Failed to get response. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  const handleFeedback = (rating) => {
    if (!response || feedbackGiven) return;
    submitFeedback(question, response.answer, rating);
    setFeedbackGiven(true);
  };

  return (
    <div className="app-container">
      <header className="app-header">
        <h1>🧘 Wellness AI</h1>
        <span className={`status-badge ${status.toLowerCase()}`}>{status}</span>
      </header>

      <main className="main-content">
        <div className="search-section">
          <h2>Ask anything about Yoga</h2>
          <form onSubmit={handleSubmit} className="search-form">
            <input
              type="text"
              value={question}
              onChange={(e) => setQuestion(e.target.value)}
              placeholder="E.g., Benefits of Shavasana, Is yoga safe during pregnancy?"
              disabled={loading}
              className="search-input"
            />
            <button type="submit" disabled={loading} className="search-button">
              {loading ? <span className="spinner"></span> : 'Ask'}
            </button>
          </form>
        </div>

        {error && <div className="error-message">{error}</div>}

        {response && (
          <div className="response-section fade-in">
            {/* Red Warning Block for Unsafe Queries */}
            {!response.safety.is_safe && (
              <div className="warning-block">
                <strong>⚠️ Safety Warning</strong>
                <p>Your question touches on an area that can be risky without personalized guidance.</p>
                <ul>
                  {response.safety.reasons.map((reason, idx) => (
                    <li key={idx}>{reason}</li>
                  ))}
                </ul>
                <p className="medical-disclaimer">Please consult a doctor or certified yoga therapist before attempting these poses.</p>
              </div>
            )}

            <div className={`answer-card ${!response.safety.is_safe ? 'has-warning' : ''}`}>
              <h3>AI Answer</h3>
              <p className="answer-text">{response.answer}</p>

              {/* Feedback Section */}
              <div className="feedback-section">
                <span>Was this helpful?</span>
                <button
                  onClick={() => handleFeedback('helpful')}
                  disabled={feedbackGiven}
                  className={`feedback-btn up ${feedbackGiven ? 'disabled' : ''}`}
                >
                  👍
                </button>
                <button
                  onClick={() => handleFeedback('not_helpful')}
                  disabled={feedbackGiven}
                  className={`feedback-btn down ${feedbackGiven ? 'disabled' : ''}`}
                >
                  👎
                </button>
                {feedbackGiven && <span className="feedback-thanks">Thanks!</span>}
              </div>

              {response.sources.length > 0 && (
                <div className="sources-list">
                  <h4>Sources used:</h4>
                  <ul>
                    {response.sources.map((src, idx) => (
                      <li key={idx}>Source {idx + 1}: {src}</li>
                    ))}
                  </ul>
                </div>
              )}
            </div>
          </div>
        )}
      </main>
    </div>
  );
}

export default App;
