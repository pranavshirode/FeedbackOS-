import { useState, useRef, useEffect } from 'react';
import { MessageSquare, Send, X, Loader2 } from 'lucide-react';
import { fetchAPI } from '../lib/api';
import { useNavigate } from 'react-router-dom';

export default function ChatWidget() {
  const [isOpen, setIsOpen] = useState(false);
  const [messages, setMessages] = useState([{
    id: 1, text: "Hi! I can help you check the status of a feature request or submit new feedback. What are you looking for?", sender: 'bot'
  }]);
  const [input, setInput] = useState('');
  const [chatState, setChatState] = useState('normal'); // normal, confirm_new, confirm_link
  const [lastQuery, setLastQuery] = useState('');
  const [isTyping, setIsTyping] = useState(false);
  const messagesEndRef = useRef(null);
  const navigate = useNavigate();

  useEffect(() => {
    if (messagesEndRef.current) {
      messagesEndRef.current.scrollIntoView({ behavior: "smooth" });
    }
  }, [messages, isTyping]);

  const addMessage = (text, sender, isHtml = false) => {
    setMessages(prev => [...prev, { id: Date.now(), text, sender, isHtml }]);
  };

  const handleSend = async () => {
    const text = input.trim();
    if (!text) return;
    setInput('');
    addMessage(text, 'user');

    if (chatState === 'normal') {
      setIsTyping(true);
      const res = await fetchAPI('/search', { method: 'POST', body: JSON.stringify({ query: text }) });
      setIsTyping(false);

      if (res) {
        if (res.status === 'found') {
          addMessage(`I found an existing feature request that matches yours: <strong>${res.match.title}</strong>.<br><br>Status: ${res.match.status.replace('_', ' ')}<br>This has been requested by multiple accounts.<br><br>Would you like me to add your vote to this request? (Say "yes" or "no")`, 'bot', true);
          setChatState('confirm_link');
        } else {
          addMessage(`I didn't find an exact match for that feature. Would you like me to log this as a new feature request? (Say "yes" or "no")`, 'bot', true);
          setLastQuery(text);
          setChatState('confirm_new');
        }
      } else {
        addMessage("Sorry, I encountered an error searching.", 'bot');
      }
    } else if (chatState === 'confirm_new') {
      if (text.toLowerCase() === 'yes') {
        setIsTyping(true);
        const res = await fetchAPI('/intake', { method: 'POST', body: JSON.stringify({ raw_text: lastQuery, source: "chat_widget" }) });
        setIsTyping(false);

        if (res && res.request) {
          addMessage(`Done! Your request has been logged as <strong>${res.request.request_id}</strong> and routed to our product team.`, 'bot', true);
        } else {
          addMessage("Sorry, there was an error logging your request.", 'bot');
        }
      } else {
        addMessage("Okay, I won't log a request.", 'bot');
      }
      setChatState('normal');
    } else if (chatState === 'confirm_link') {
      addMessage("Thanks! Your feedback has been noted.", 'bot');
      setChatState('normal');
    }
  };

  return (
    <div className="chat-widget">
      <button className="chat-toggle" onClick={() => setIsOpen(!isOpen)} aria-label="Toggle chat">
        {isOpen ? <X size={24} /> : <MessageSquare size={24} />}
      </button>

      <div className={`chat-panel ${isOpen ? '' : 'hidden'}`}>
        <div className="chat-header">
          <div className="chat-header-info">
            <div className="chat-header-dot"></div>
            <span>FeedbackOS Assistant</span>
          </div>
          <button className="chat-close" onClick={() => setIsOpen(false)}>&times;</button>
        </div>
        
        <div className="chat-messages">
          {messages.map((msg) => (
            <div key={msg.id} className={`chat-message ${msg.sender}`}>
              {msg.isHtml ? (
                <div className="chat-bubble" dangerouslySetInnerHTML={{__html: msg.text}} />
              ) : (
                <div className="chat-bubble">
                  {msg.text}
                </div>
              )}
            </div>
          ))}
          {isTyping && (
            <div className="chat-message bot">
              <div className="chat-bubble"><Loader2 size={16} className="spinner" style={{border: 'none'}} /></div>
            </div>
          )}
          <div ref={messagesEndRef} />
        </div>

        <div className="chat-input-area">
          <input 
            type="text" 
            className="chat-input" 
            placeholder="Ask about a feature..." 
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={(e) => e.key === 'Enter' && handleSend()}
          />
          <button className="chat-send" onClick={handleSend}><Send size={18} /></button>
        </div>
      </div>
    </div>
  );
}
