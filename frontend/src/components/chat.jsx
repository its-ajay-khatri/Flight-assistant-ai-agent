import { useState, useRef, useEffect } from "react";
import axios from "axios";

function Chat() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [isTyping, setIsTyping] = useState(false);
  const chatEndRef = useRef(null);

  const sendMessage = async () => {
    if (!input.trim()) return;

    const userMsg = { role: "user", text: input };
    setMessages(prev => [...prev, userMsg]);
    setInput("");
    setIsTyping(true);

    try {
      const res = await axios.post("http://localhost:8000/chat", {
        message: input
      });

      const botMsg = { role: "bot", text: res.data.message };

      setMessages(prev => [...prev, botMsg]);
    } catch (err) {
      setMessages(prev => [
        ...prev,
        { role: "bot", text: "⚠️ Error fetching response" }
      ]);
    }

    setIsTyping(false);
  };

  // Auto scroll
  useEffect(() => {
    chatEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, isTyping]);

  return (
    <div style={styles.outerContainer}>
      <div style={styles.container}>
        <h2 style={styles.header}>✈️ Flight AI Assistant</h2>

        <div style={styles.chatBox}>
          {messages.map((msg, i) => (
            <div
              key={i}
              style={{
                display: "flex",
                justifyContent:
                  msg.role === "user" ? "flex-end" : "flex-start",
                marginBottom: 10
              }}
            >
              <div
                style={{
                  ...styles.bubble,
                  ...(msg.role === "user"
                    ? styles.userBubble
                    : styles.botBubble)
                }}
              >
                {msg.text}
              </div>
            </div>
          ))}

          {/* Typing indicator */}
          {isTyping && (
            <div style={{ display: "flex", justifyContent: "flex-start" }}>
              <div style={styles.typing}>...</div>
            </div>
          )}

          <div ref={chatEndRef} />
        </div>

        <div style={styles.inputContainer}>
          <input
            style={styles.input}
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder="Ask about flights..."
            onKeyDown={(e) => e.key === "Enter" && sendMessage()}
          />
          <button style={styles.button} onClick={sendMessage}>
            Send
          </button>
        </div>
      </div>
    </div>
  );
}

const styles = {
  outerContainer: {
    height: "100vh",
    display: "flex",
    justifyContent: "center",
    alignItems: "stretch", // IMPORTANT (was center)
    background: "linear-gradient(135deg, #667eea, #764ba2)"
  },

  container: {
    width: "90%",
    maxWidth: "1200px", // prevents it from becoming too stretched
    height: "100vh",
    background: "#fff",
    borderRadius: "20px",
    display: "flex",
    flexDirection: "column",
    boxShadow: "0 10px 30px rgba(0,0,0,0.2)",
    overflow: "hidden",
    fontFamily: "Segoe UI, sans-serif"
  },

  header: {
    padding: "15px",
    textAlign: "center",
    fontWeight: "600",
    fontSize: "18px",
    color: "#fff",
    background: "linear-gradient(135deg, #007bff, #00c6ff)"
  },

  chatBox: {
    flex: 1,
    overflowY: "auto",
    padding: "15px",
    backgroundColor: "#f4f6fb"
  },

  bubble: {
    padding: "10px 14px",
    borderRadius: "18px",
    maxWidth: "70%",
    fontSize: "14px",
    lineHeight: "1.4",
    boxShadow: "0 2px 6px rgba(0,0,0,0.1)"
  },

  userBubble: {
    background: "linear-gradient(135deg, #007bff, #00c6ff)",
    color: "#fff",
    borderBottomRightRadius: "5px"
  },

  botBubble: {
    background: "#fff",
    color: "#333",
    borderBottomLeftRadius: "5px"
  },

  typing: {
    padding: "10px 14px",
    borderRadius: "18px",
    backgroundColor: "#e0e0e0",
    fontStyle: "italic",
    fontSize: "13px"
  },

  inputContainer: {
    display: "flex",
    padding: "10px",
    borderTop: "1px solid #eee",
    background: "#fff"
  },

  input: {
    flex: 1,
    padding: "12px 15px",
    borderRadius: "25px",
    border: "1px solid #ddd",
    outline: "none",
    fontSize: "14px"
  },

  button: {
    marginLeft: "10px",
    padding: "10px 16px",
    borderRadius: "25px",
    border: "none",
    background: "linear-gradient(135deg, #007bff, #00c6ff)",
    color: "#fff",
    cursor: "pointer",
    fontWeight: "500",
    transition: "0.2s"
  }
};

export default Chat;