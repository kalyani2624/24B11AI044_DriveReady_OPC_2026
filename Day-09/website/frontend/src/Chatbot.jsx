
import { useState } from 'react';
import './Chatbot.css';

function Chatbot() {
  const [open, setOpen] = useState(false);
  const [message, setMessage] = useState('');
  const [loading, setLoading] = useState(false);
  const [messages, setMessages] = useState([
    {
      role: 'bot',
      text: 'Hi! 👋 Welcome to SharePlate AI. How can I help you today?'
    }
  ]);

  const sendMessage = async (e) => {
    e.preventDefault();

    const userMessage = message.trim();
    if (!userMessage || loading) return;

    setMessages((prev) => [
      ...prev,
      { role: 'user', text: userMessage }
    ]);

    setMessage('');
    setLoading(true);

    try {
      const response = await fetch('http://127.0.0.1:5000/api/chat', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({ message: userMessage })
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.error || 'Something went wrong.');
      }

      setMessages((prev) => [
        ...prev,
        { role: 'bot', text: data.reply }
      ]);
    } catch (error) {
      setMessages((prev) => [
        ...prev,
        {
          role: 'bot',
          text: 'Sorry! I could not connect to SharePlate AI. Please try again.'
        }
      ]);
      console.error('Chatbot error:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="chatbot-container">
      {open && (
        <div className="chat-window">
          <div className="chat-header">
            <div>
              <h3>🥗 SharePlate AI</h3>
              <span>● Online</span>
            </div>
            <button onClick={() => setOpen(false)}>×</button>
          </div>

          <div className="chat-messages">
            {messages.map((item, index) => (
              <div key={index} className={`message ${item.role}`}>
                {item.text}
              </div>
            ))}

            {loading && (
              <div className="message bot">Thinking... 💭</div>
            )}
          </div>

          <form className="chat-input" onSubmit={sendMessage}>
            <input
              value={message}
              onChange={(e) => setMessage(e.target.value)}
              placeholder="Ask something..."
              disabled={loading}
            />
            <button type="submit" disabled={loading || !message.trim()}>
              ➤
            </button>
          </form>
        </div>
      )}

      <button
        className="chat-toggle"
        onClick={() => setOpen(!open)}
        aria-label="Open SharePlate chatbot"
      >
        {open ? '×' : '💬'}
      </button>
    </div>
  );
}

export default Chatbot;
