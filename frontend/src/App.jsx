import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Sidebar from './components/Sidebar';
import ChatWidget from './components/ChatWidget';
import Dashboard from './pages/Dashboard';
import Intake from './pages/Intake';
import RequestsList from './pages/RequestsList';
import RequestDetail from './pages/RequestDetail';

function App() {
  return (
    <Router>
      <Sidebar />
      <main className="main-content">
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/intake" element={<Intake />} />
          <Route path="/requests" element={<RequestsList />} />
          <Route path="/request/:id" element={<RequestDetail />} />
        </Routes>
      </main>
      <ChatWidget />
    </Router>
  );
}

export default App;
