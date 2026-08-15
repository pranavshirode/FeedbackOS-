import { NavLink } from 'react-router-dom';
import { LayoutDashboard, Inbox, List } from 'lucide-react';

export default function Sidebar() {
  return (
    <nav className="sidebar">
      <div className="sidebar-brand">
        <div className="brand-icon">
          <svg width="28" height="28" viewBox="0 0 28 28" fill="none">
            <rect width="28" height="28" rx="8" fill="url(#brand-grad)"/>
            <path d="M8 14L12 18L20 10" stroke="white" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round"/>
            <defs>
              <linearGradient id="brand-grad" x1="0" y1="0" x2="28" y2="28">
                <stop stopColor="#6366F1"/>
                <stop offset="1" stopColor="#8B5CF6"/>
              </linearGradient>
            </defs>
          </svg>
        </div>
        <span className="brand-text">FeedbackOS</span>
      </div>
      <div className="sidebar-nav">
        <NavLink to="/" className={({isActive}) => `nav-item ${isActive ? 'active' : ''}`}>
          <LayoutDashboard size={20} />
          <span>Command Center</span>
        </NavLink>
        <NavLink to="/intake" className={({isActive}) => `nav-item ${isActive ? 'active' : ''}`}>
          <Inbox size={20} />
          <span>Intake</span>
        </NavLink>
        <NavLink to="/requests" className={({isActive}) => `nav-item ${isActive ? 'active' : ''}`}>
          <List size={20} />
          <span>All Requests</span>
        </NavLink>
      </div>
      <div className="sidebar-footer">
        <div className="sidebar-badge">HACKATHON MVP</div>
        <div className="sidebar-subtitle">FlytBase GTM 2026</div>
      </div>
    </nav>
  );
}
