import { useState, useEffect } from 'react';
import { fetchAPI, formatDate } from '../lib/api';
import { useNavigate } from 'react-router-dom';

export default function RequestsList() {
  const [requests, setRequests] = useState([]);
  const [status, setStatus] = useState('');
  const [team, setTeam] = useState('');
  const navigate = useNavigate();

  const loadRequests = async () => {
    let url = '/requests?';
    if (status) url += `status=${status}&`;
    if (team) url += `team=${team}`;
    const data = await fetchAPI(url);
    if (data) setRequests(data);
  };

  useEffect(() => {
    loadRequests();
  }, [status, team]);

  return (
    <>
      <div className="page-header">
        <h1>All Requests</h1>
        <div className="subtitle">Filter and browse feedback across the lifecycle</div>
      </div>
      
      <div className="filter-bar">
        <select className="form-select" value={status} onChange={e => setStatus(e.target.value)}>
          <option value="">All Statuses</option>
          <option value="new">New</option>
          <option value="product_review">Product Review</option>
          <option value="development">Development</option>
          <option value="testing">Testing</option>
          <option value="staging">Staging</option>
          <option value="shipped">Shipped</option>
        </select>
        <select className="form-select" value={team} onChange={e => setTeam(e.target.value)}>
          <option value="">All Teams</option>
          <option value="product">Product</option>
          <option value="engineering">Engineering</option>
        </select>
      </div>
      
      <div className="card" style={{padding: 0, overflow: 'hidden'}}>
        <table className="data-table">
          <thead>
            <tr>
              <th>ID</th>
              <th>Title</th>
              <th>Status</th>
              <th>Type</th>
              <th>Priority</th>
              <th>Created</th>
            </tr>
          </thead>
          <tbody>
            {requests.length === 0 ? (
              <tr><td colSpan="6" style={{textAlign: 'center', color: 'var(--text-muted)'}}>No requests found.</td></tr>
            ) : (
              requests.map(req => (
                <tr key={req.request_id} className="row-link" onClick={() => navigate(`/request/${req.request_id}`)}>
                  <td style={{fontWeight: 600}}>{req.request_id}</td>
                  <td>
                    <div className="table-title">{req.title}</div>
                    <div className="table-subtitle">{req.product_area || 'Other'}</div>
                  </td>
                  <td><span className={`badge badge-${req.status}`}>{req.status.replace('_', ' ')}</span></td>
                  <td><span className={`badge badge-${req.type}`}>{req.type.replace('_', ' ')}</span></td>
                  <td><span className={`badge badge-${req.priority}`}>{req.priority}</span></td>
                  <td>{formatDate(req.created_at)}</td>
                </tr>
              ))
            )}
          </tbody>
        </table>
      </div>
    </>
  );
}
