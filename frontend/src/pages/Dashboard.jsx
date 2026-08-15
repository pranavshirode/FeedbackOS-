import { useState, useEffect } from 'react';
import { fetchAPI, formatDate, formatTime } from '../lib/api';
import { useNavigate } from 'react-router-dom';
import { AlertCircle } from 'lucide-react';

export default function Dashboard() {
  const [data, setData] = useState(null);
  const navigate = useNavigate();

  useEffect(() => {
    fetchAPI('/dashboard').then(setData);
  }, []);

  if (!data) return <div className="skeleton" style={{ height: '400px' }}></div>;

  const { status_counts, total, blocked_requests, recent_events } = data;

  return (
    <>
      <div className="page-header">
        <h1>Command Center</h1>
        <div className="subtitle">FeedbackOS Pipeline Overview</div>
      </div>

      <div className="pipeline-grid">
        <div className="pipeline-stat" onClick={() => navigate('/requests')}>
          <div className="stat-count">{total}</div>
          <div className="stat-label">Total Requests</div>
        </div>
        <div className="pipeline-stat">
          <div className="stat-count">{status_counts.new || 0}</div>
          <div className="stat-label">New</div>
        </div>
        <div className="pipeline-stat">
          <div className="stat-count">{status_counts.development || 0}</div>
          <div className="stat-label">In Dev</div>
        </div>
        <div className="pipeline-stat">
          <div className="stat-count">{status_counts.shipped || 0}</div>
          <div className="stat-label">Shipped</div>
        </div>
      </div>

      <div className="dashboard-grid">
        <div className="card">
          <div className="card-header"><div className="card-title">Attention Required</div></div>
          <div className="card-body">
            {blocked_requests.length === 0 ? (
              <p className="text-muted" style={{color: 'var(--text-muted)'}}>No blocked requests.</p>
            ) : (
              blocked_requests.map(req => (
                <div key={req.request_id} className="blocker-alert mb-2" style={{marginBottom: '10px', cursor: 'pointer'}} onClick={() => navigate(`/request/${req.request_id}`)}>
                  <AlertCircle size={20} />
                  <div>
                    <strong>{req.request_id} blocked by {req.bug_id}</strong>
                    <div style={{fontSize: '0.75rem', marginTop: '2px'}}>{req.bug_title}</div>
                  </div>
                </div>
              ))
            )}
          </div>
        </div>
        <div className="card">
          <div className="card-header"><div className="card-title">Recent Activity</div></div>
          <div className="card-body timeline">
            {recent_events.map(ev => (
              <div key={ev.id} className="timeline-event">
                <div className="timeline-dot"></div>
                <div className="timeline-content">
                  <div className="timeline-text"><strong>{ev.request_id}</strong> moved to {ev.stage.replace('_', ' ')} by {ev.actor}</div>
                  <div className="timeline-date">{formatDate(ev.started_at)} {formatTime(ev.started_at)}</div>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </>
  );
}
