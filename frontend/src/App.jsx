import React, { useState, useEffect, useRef } from "react";

export default function App() {
  const [msg, setMsg] = useState("");
  const [chat, setChat] = useState([]);
  const [loading, setLoading] = useState(false);
  const bottomRef = useRef(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [chat]);

  async function sendMessage() {
    if (!msg.trim()) return;
    const userMsg = msg.trim();
    setChat((c) => [...c, { role: "user", text: userMsg }]);
    setMsg("");
    setLoading(true);

    try {
      const res = await fetch("http://localhost:8000/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text: userMsg })
      });

      const data = await res.json();
      if (res.ok) {
        setChat((c) => [...c, { role: "assistant", text: data.reply }]);
      } else {
        setChat((c) => [...c, { role: "assistant", text: `Error: ${data.detail || JSON.stringify(data)}` }]);
      }
    } catch (err) {
      setChat((c) => [...c, { role: "assistant", text: `Network error: ${err.message}` }]);
    } finally {
      setLoading(false);
    }
  }

  function handleKey(e) {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      sendMessage();
    }
  }

  return (
    <div style={{ maxWidth: 700, margin: "40px auto", fontFamily: "Inter, Arial" }}>
      <h1>Minimal Chatbot</h1>
      <div style={{ border: "1px solid #ddd", padding: 16, borderRadius: 8, minHeight: 300 }}>
        {chat.map((c, i) => (
          <div key={i} style={{ marginBottom: 12 }}>
            <div style={{ fontSize: 12, color: "#666" }}>{c.role}</div>
            <div style={{ background: c.role === "user" ? "#e6f7ff" : "#f5f5f5", padding: 10, borderRadius: 6 }}>
              {c.text}
            </div>
          </div>
        ))}
        <div ref={bottomRef} />
      </div>

      <div style={{ marginTop: 12, display: "flex", gap: 8 }}>
        <textarea
          value={msg}
          onChange={(e) => setMsg(e.target.value)}
          onKeyDown={handleKey}
          placeholder="Type a message and press Enter"
          style={{ flex: 1, minHeight: 80, padding: 8 }}
        />
        <button onClick={sendMessage} disabled={loading} style={{ padding: "10px 16px" }}>
          {loading ? "..." : "Send"}
        </button>
      </div>
    </div>
  );
}
