import { useState, useEffect } from 'react';
import { fetchAPI, formatDate } from '../lib/api';
import { useParams, useNavigate } from 'react-router-dom';
import { ArrowLeft, Loader2, Check } from 'lucide-react';

export default function RequestDetail() {
  const { id } = useParams();
  const navigate = useNavigate();
  const [data, setData] = useState(null);
  const [summary, setSummary] = useState(null);
  const [advancing, setAdvancing] = useState(false);

  const loadData = async () => {
    const res = await fetchAPI(`/requests/${id}`);
    if (res) setData(res);
  };

  useEffect(() => {
    loadData();
    fetchAPI(`/requests/${id}/summary`).then(res => {
      setSummary(res?.summary || "Summary unavailable.");
    });
  }, [id]);

  if (!data) return <div className="skeleton" style={{height: '400px'}}></div>;

  const { request, lifecycle_events, bugs, adoption, feedback, related_requests, customer } = data;
  
  const stages = ["new", "product_review", "development", "testing", "staging", "production", "shipped", "adopted", "closed"];
  const currentStageIdx = stages.indexOf(request.status);

  const handleAdvance = async () => {
    setAdvancing(true);
    await fetchAPI(`/requests/${id}/advance`, { method: 'PATCH', body: JSON.stringify({ actor: "User" }) });
    await loadData();
    setAdvancing(false);
  };

  return (
    <>
      <div style={{display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: '24px'}}>
        <div>
          <button className="btn btn-ghost" style={{marginLeft: '-10px', marginBottom: '12px'}} onClick={() => navigate('/requests')}>
            <ArrowLeft size={16} /> Back to requests
          </button>
          <div style={{display: 'flex', alignItems: 'center', gap: '12px', marginBottom: '8px'}}>
            <h1 style={{fontSize: '1.8rem', fontWeight: 800, margin: 0}}>{request.request_id}</h1>
            <span className={`badge badge-${request.status}`}>{request.status.replace('_', ' ')}</span>
            <span className={`badge badge-${request.priority}`}>{request.priority}</span>
          </div>
          <h2 style={{fontSize: '1.2rem', fontWeight: 500, color: 'var(--text-secondary)', margin: 0}}>{request.title}</h2>
        </div>
        <div style={{display: 'flex', gap: '10px'}}>
          {currentStageIdx < stages.indexOf("shipped") && (
            <button className="btn btn-primary" onClick={handleAdvance} disabled={advancing}>
              {advancing ? 'Updating...' : `Advance to ${stages[currentStageIdx+1].replace('_', ' ')}`}
            </button>
          )}
        </div>
      </div>
      
      <div className="detail-grid">
        <div className="detail-main">
          <div className="card mb-4" style={{marginBottom: '24px'}}>
            <div className="card-header"><div className="card-title">Description</div></div>
            <p style={{fontSize: '0.95rem', lineHeight: 1.6, marginBottom: '16px'}}>{request.description || request.raw_input}</p>
            <div className="triage-meta" style={{background: 'var(--bg-input)', padding: '16px', borderRadius: 'var(--radius-sm)'}}>
              <div className="triage-meta-item">
                <div className="meta-label">Type</div>
                <div className="meta-value"><span className={`badge badge-${request.type}`}>{request.type.replace('_', ' ')}</span></div>
              </div>
              <div className="triage-meta-item">
                <div className="meta-label">Product Area</div>
                <div className="meta-value">{request.product_area || 'N/A'}</div>
              </div>
              <div className="triage-meta-item">
                <div className="meta-label">Owner Team</div>
                <div className="meta-value" style={{textTransform: 'capitalize'}}>{request.owner_team}</div>
              </div>
              <div className="triage-meta-item">
                <div className="meta-label">Created</div>
                <div className="meta-value">{formatDate(request.created_at)}</div>
              </div>
            </div>
          </div>

          {bugs?.length > 0 && (
            <div className="card mb-4" style={{marginBottom: '24px', borderColor: bugs.some(b => b.is_blocking && b.status !== 'resolved') ? 'var(--priority-critical)' : 'var(--border-subtle)'}}>
              <div className="card-header"><div className="card-title">Engineering Bugs</div></div>
              <table className="data-table">
                <thead><tr><th>ID</th><th>Title</th><th>Status</th><th>Severity</th></tr></thead>
                <tbody>
                  {bugs.map(b => (
                    <tr key={b.bug_id}>
                      <td><strong>{b.bug_id}</strong> {b.is_blocking && <span style={{color: 'var(--priority-critical)'}}>[Blocker]</span>}</td>
                      <td>{b.title}</td>
                      <td><span className={`badge badge-${b.status}`}>{b.status}</span></td>
                      <td><span className={`badge badge-${b.severity}`}>{b.severity}</span></td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}

          {related_requests?.length > 0 && (
            <div className="card mb-4" style={{marginBottom: '24px'}}>
              <div className="card-header"><div className="card-title">Related Requests</div></div>
              <table className="data-table">
                <tbody>
                  {related_requests.map(r => {
                    const id = r.source_request_id === request.request_id ? r.linked_request_id : r.source_request_id;
                    return (
                      <tr key={r.id} className="row-link" onClick={() => navigate(`/request/${id}`)}>
                        <td style={{whiteSpace: 'nowrap'}}><span className="badge" style={{background: 'var(--bg-input)', border: '1px solid var(--border-default)'}}>{r.relationship.replace('_', ' ')}</span></td>
                        <td style={{fontWeight: 600}}>{id}</td>
                        <td style={{width: '100%'}}>{r.title}</td>
                        <td><span className={`badge badge-${r.status}`}>{r.status.replace('_', ' ')}</span></td>
                      </tr>
                    );
                  })}
                </tbody>
              </table>
            </div>
          )}
          
          {feedback?.length > 0 && (
            <div className="card mb-4" style={{marginBottom: '24px'}}>
              <div className="card-header"><div className="card-title">Post-Shipment Feedback</div></div>
              {feedback.map(f => (
                <div key={f.id} style={{padding: '16px', background: 'var(--bg-input)', borderRadius: 'var(--radius-sm)', marginBottom: '12px', borderLeft: `3px solid ${f.sentiment === 'positive' ? 'var(--status-production)' : (f.sentiment === 'negative' ? 'var(--priority-critical)' : 'var(--text-muted)')}`}}>
                  <p style={{fontSize: '0.9rem', marginBottom: '12px'}}>"{f.feedback_text}"</p>
                  <div style={{fontSize: '0.8rem', color: 'var(--text-secondary)', display: 'flex', justifyContent: 'space-between', alignItems: 'center'}}>
                    <span>{formatDate(f.created_at)}</span>
                    {f.is_new_request ? <span className="badge badge-new" style={{cursor: 'pointer'}} onClick={() => navigate(`/request/${f.linked_request_id}`)}>Spawned Request: {f.linked_request_id}</span> : <span className="badge badge-closed">Normal Feedback</span>}
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
        
        <div className="detail-sidebar">
          <div className="card">
            <div className="card-header"><div className="card-title">AI Summary</div></div>
            <div style={{fontSize: '0.9rem', lineHeight: 1.5, color: 'var(--text-secondary)'}}>
              {summary || <><Loader2 size={16} className="spinner" style={{display:'inline-block', verticalAlign:'middle', border:'none'}}/> Generating...</>}
            </div>
          </div>

          <div className="card">
            <div className="card-header"><div className="card-title">Lifecycle</div></div>
            <div className="lifecycle-pipeline">
              {stages.map((stage, idx) => {
                let state = idx < currentStageIdx ? 'completed' : (idx === currentStageIdx ? 'current' : 'pending');
                if (stage === 'adopted' && !adoption?.customer_tried && currentStageIdx >= stages.indexOf('shipped')) state = 'pending';
                
                const event = lifecycle_events.slice().reverse().find(e => e.stage === stage);
                
                return (
                  <div key={stage} className={`lifecycle-stage ${state}`}>
                    <div className="stage-indicator">
                      {state === 'completed' ? <Check size={14} strokeWidth={3} /> : (idx + 1)}
                    </div>
                    <div className="stage-info">
                      <div className="stage-name">{stage.replace('_', ' ')}</div>
                      {event && <div className="stage-date">{formatDate(event.started_at)}</div>}
                    </div>
                  </div>
                );
              })}
            </div>
          </div>
          
          {currentStageIdx >= stages.indexOf('shipped') && (
            <div className="card">
              <div className="card-header"><div className="card-title">Customer Adoption</div></div>
              <div className="adoption-grid">
                <div className={`adoption-item ${adoption?.feature_shipped ? 'done' : 'pending'}`}>
                  <div className="adoption-check">{adoption?.feature_shipped ? '✓' : ''}</div>
                  <div>Feature Shipped</div>
                </div>
                <div className={`adoption-item ${adoption?.demo_given ? 'done' : 'pending'}`}>
                  <div className="adoption-check">{adoption?.demo_given ? '✓' : ''}</div>
                  <div>Demo Given</div>
                </div>
                <div className={`adoption-item ${adoption?.customer_tried ? 'done' : 'pending'}`}>
                  <div className="adoption-check">{adoption?.customer_tried ? '✓' : ''}</div>
                  <div>Customer Tried</div>
                </div>
                <div className={`adoption-item ${adoption?.feedback_received ? 'done' : 'pending'}`}>
                  <div className="adoption-check">{adoption?.feedback_received ? '✓' : ''}</div>
                  <div>Feedback Received</div>
                </div>
              </div>
            </div>
          )}
          
          {customer && (
            <div className="card">
              <div className="card-header"><div className="card-title">Customer Context</div></div>
              <div style={{fontWeight: 600, fontSize: '1rem', marginBottom: '4px'}}>{customer.name}</div>
              <div style={{fontSize: '0.85rem', color: 'var(--text-secondary)', marginBottom: '12px'}}>{customer.industry} • {customer.region}</div>
              
              <div className="triage-meta-item mb-2" style={{marginBottom: '8px'}}>
                <div className="meta-label">Tier & ARR</div>
                <div className="meta-value" style={{textTransform: 'capitalize'}}>{customer.tier} — {customer.arr}</div>
              </div>
              <div className="triage-meta-item">
                <div className="meta-label">Health</div>
                <div className="meta-value"><span className={`badge badge-${customer.health}`}>{customer.health}</span></div>
              </div>
            </div>
          )}
        </div>
      </div>
    </>
  );
}
