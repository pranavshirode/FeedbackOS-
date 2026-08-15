import { useState, useEffect } from 'react';
import { fetchAPI } from '../lib/api';
import { useNavigate } from 'react-router-dom';
import { Search, Route, Check, Loader2 } from 'lucide-react';

export default function Intake() {
  const [customers, setCustomers] = useState([]);
  const [customer, setCustomer] = useState('');
  const [source, setSource] = useState('meeting');
  const [text, setText] = useState('');
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const navigate = useNavigate();

  useEffect(() => {
    fetchAPI('/customers').then(setCustomers);
  }, []);

  const handleSubmit = async () => {
    if (!text.trim()) return;
    setLoading(true);
    setResult(null);

    const data = await fetchAPI('/intake', {
      method: 'POST',
      body: JSON.stringify({ raw_text: text, source, customer_id: customer || null })
    });

    // Simulate animation delay for UX
    setTimeout(() => {
      setResult(data);
      setLoading(false);
    }, 800);
  };

  return (
    <>
      <div className="page-header">
        <h1>Intake</h1>
        <div className="subtitle">Submit raw customer feedback for AI triage</div>
      </div>
      
      <div className="detail-grid">
        <div className="card">
          <div className="card-header"><div className="card-title">Raw Feedback</div></div>
          <div className="form-group">
            <label className="form-label">Customer Context (Optional)</label>
            <select className="form-select mb-3" style={{marginBottom: '12px'}} value={customer} onChange={e => setCustomer(e.target.value)}>
              <option value="">Select Customer...</option>
              {customers?.map(c => (
                <option key={c.id} value={c.id}>{c.name} ({c.tier})</option>
              ))}
            </select>
          </div>
          <div className="form-group">
            <label className="form-label">Source</label>
            <select className="form-select mb-3" style={{marginBottom: '12px'}} value={source} onChange={e => setSource(e.target.value)}>
              <option value="meeting">Meeting Note</option>
              <option value="support_ticket">Support Ticket</option>
              <option value="email">Email</option>
              <option value="slack">Slack</option>
            </select>
          </div>
          <div className="form-group">
            <label className="form-label">Customer Quote / Feedback</label>
            <textarea 
              className="form-textarea" 
              placeholder="Paste what the customer said here..."
              value={text}
              onChange={e => setText(e.target.value)}
            />
          </div>
          <button 
            className="btn btn-primary" 
            style={{width: '100%', justifyContent: 'center'}}
            onClick={handleSubmit}
            disabled={loading || !text.trim()}
          >
            {loading ? <><Loader2 size={16} className="spinner" style={{border: 'none'}} /> Processing...</> : 'Run AI Triage'}
          </button>
        </div>
        
        {loading && !result && (
          <div className="card">
            <div className="card-header"><div className="card-title">AI Processing</div></div>
            <div className="ai-processing">
              <div className="ai-step active">
                <Loader2 size={20} className="spinner" style={{border: 'none'}} />
                <div>Classifying intent and extracting details (Kimi K2.6)...</div>
              </div>
              <div className="ai-step">
                <Search size={20} />
                <div>Semantic duplicate check (ChromaDB)...</div>
              </div>
              <div className="ai-step">
                <Route size={20} />
                <div>Routing to team and logging request...</div>
              </div>
            </div>
          </div>
        )}

        {result && (
          <div className="card">
            {result.status === 'matched' ? (
              <>
                <div className="card-header"><div className="card-title">Duplicate Detected</div></div>
                <div className="match-card mb-3" style={{marginBottom: '20px'}}>
                  <div style={{display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: '12px'}}>
                    <div>
                      <div className="match-label">Match Found</div>
                      <div style={{fontSize: '1.2rem', fontWeight: 700, color: 'white', cursor: 'pointer'}} onClick={() => navigate(`/request/${result.match.request_id}`)}>
                        {result.match.request_id} — {result.match.title}
                      </div>
                    </div>
                    <div className="match-score">{Math.round(result.match.similarity_score * 100)}%</div>
                  </div>
                  <p style={{fontSize: '0.9rem', color: 'var(--text-secondary)', marginBottom: '12px'}}>{result.match.description}</p>
                </div>
                
                <div className="triage-result mb-3" style={{marginBottom: '20px'}}>
                  <div className="triage-header">
                    <div className="triage-type">AI Reasoning</div>
                  </div>
                  <div className="triage-body">
                    <p style={{fontSize: '0.9rem'}}>{result.ai_explanation}</p>
                  </div>
                </div>
                
                <p style={{fontSize: '0.85rem', color: 'var(--text-secondary)'}}>Your feedback has been linked to the existing request.</p>
                <button className="btn btn-primary" style={{marginTop: '12px'}} onClick={() => navigate(`/request/${result.match.request_id}`)}>View Request</button>
              </>
            ) : (
              <>
                <div className="card-header"><div className="card-title">New Request Created</div></div>
                <div className="triage-result" style={{marginBottom: '20px'}}>
                  <div className="triage-header">
                    <div className="triage-type">{result.request.request_id} Triage Result</div>
                    <div className="triage-confidence">{Math.round(result.triage.confidence * 100)}% Conf</div>
                  </div>
                  <div className="triage-body">
                    <div className="triage-title">{result.request.title}</div>
                    <p style={{fontSize: '0.9rem', color: 'var(--text-secondary)', marginBottom: '16px'}}>{result.request.description}</p>
                    
                    <div className="triage-meta">
                      <div className="triage-meta-item">
                        <div className="meta-label">Type</div>
                        <div className="meta-value"><span className={`badge badge-${result.request.type}`}>{result.request.type.replace('_', ' ')}</span></div>
                      </div>
                      <div className="triage-meta-item">
                        <div className="meta-label">Priority</div>
                        <div className="meta-value"><span className={`badge badge-${result.request.priority}`}>{result.request.priority}</span></div>
                      </div>
                      <div className="triage-meta-item">
                        <div className="meta-label">Product Area</div>
                        <div className="meta-value">{result.request.product_area || 'Other'}</div>
                      </div>
                      <div className="triage-meta-item">
                        <div className="meta-label">Owner Team</div>
                        <div className="meta-value" style={{textTransform: 'capitalize'}}>{result.request.owner_team}</div>
                      </div>
                    </div>
                    
                    <div style={{marginTop: '16px', paddingTop: '16px', borderTop: '1px solid var(--border-subtle)'}}>
                      <div className="meta-label">AI Reasoning</div>
                      <p style={{fontSize: '0.85rem', marginTop: '4px', color: 'var(--text-secondary)'}}>{result.request.ai_reasoning}</p>
                    </div>
                  </div>
                </div>
                
                {result.slack_notification?.sent && (
                  <div className="badge" style={{background: 'rgba(16,185,129,0.15)', color: 'var(--status-production)', padding: '6px 12px', marginBottom: '20px'}}>
                    <Check size={14} style={{marginRight: '6px'}} />
                    Slack Notification Sent
                  </div>
                )}
                
                <div>
                  <button className="btn btn-primary" onClick={() => navigate(`/request/${result.request.request_id}`)}>Open Request</button>
                </div>
              </>
            )}
          </div>
        )}
      </div>
    </>
  );
}
