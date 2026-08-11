import { useState } from "react";
import { Bot, Send, Trash2, User } from "lucide-react";
import { sendChatMessage } from "../services/chatbotService";
import ErrorMessage from "../components/ErrorMessage";

export default function Chatbot() {
  const [messages, setMessages] = useState([
    { role: "assistant", content: "Hello! I am your agriculture assistant. Ask me about crops, soil, rainfall, temperature, humidity, or your recommendation." }
  ]);
  const [input, setInput] = useState("");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");

  const send = async (e) => {
    e?.preventDefault();
    const message = input.trim();
    if (!message || busy) return;
    setError("");
    setMessages((m) => [...m, { role: "user", content: message }]);
    setInput("");
    setBusy(true);
    try {
      const res = await sendChatMessage(message);
      setMessages((m) => [...m, { role: "assistant", content: res.response }]);
    } catch (err) {
      setError(err.response?.data?.error || "Chatbot request failed.");
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="page chatbot-page">
      <div className="page-header"><div><p className="eyebrow">AI AGRICULTURE ASSISTANT</p><h1>Chatbot</h1><p className="muted">Ask agriculture-related questions through the backend AI API.</p></div><div className="header-icon"><Bot size={26} /></div></div>
      <section className="card chat-card">
        <div className="chat-top"><strong>CropWise Assistant</strong><button className="ghost-button" onClick={() => setMessages([])}><Trash2 size={17} /> Clear</button></div>
        <div className="messages">
          {messages.map((m, i) => <div key={i} className={`message ${m.role}`}><div className="message-icon">{m.role === "assistant" ? <Bot size={17} /> : <User size={17} />}</div><div>{m.content}</div></div>)}
          {busy && <div className="message assistant"><div className="message-icon"><Bot size={17} /></div><div className="typing">Thinking...</div></div>}
        </div>
        <ErrorMessage message={error} />
        <form className="chat-form" onSubmit={send}><input value={input} onChange={(e) => setInput(e.target.value)} placeholder="Ask an agriculture question..." /><button className="primary-button" disabled={busy}><Send size={18} /> Send</button></form>
      </section>
    </div>
  );
}
