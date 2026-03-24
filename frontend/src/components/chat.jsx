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
                backgroundColor:'#f9f9f9',
                justifyContent:
                  msg.role === "user" ? "flex-end" : "flex-start",
                marginBottom: 10
              }}
            >
              <div
                style={{
                  ...styles.bubble,
                  backgroundColor:'#f9f9f9',
                  backgroundColor:
                    msg.role === "user" ? "#007bff" : "#e5e5ea",
                  color: msg.role === "user" ? "#fff" : "#000"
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
    backgroundColor: '#cfcfcf'
  },
  container: {
    width: "75%",
    margin: "0 auto",
    backgroundColor:'#f9f9f9',
    display: "flex",
    flexDirection: "column",
    height: "100vh",
    fontFamily: "Arial"
  },
  header: {
    textAlign: "center",
    marginBottom: 10
  },
  chatBox: {
    flex: 1,
    overflowY: "auto",
    padding: 15,
    border: "1px solid #ccc",
    borderRadius: 10,
    backgroundColor: "#f9f9f9"
  },
  bubble: {
    padding: "10px 14px",
    borderRadius: 15,
    maxWidth: "60%" // keeps messages readable
  },
  typing: {
    padding: "10px 14px",
    borderRadius: 15,
    backgroundColor: "#e5e5ea",
    fontStyle: "italic",
    maxWidth: "60%"
  },
  inputContainer: {
    display: "flex",
    marginTop: 10
  },
  input: {
    flex: 1,
    padding: 12,
    borderRadius: 25,
    border: "1px solid #ccc",
    outline: "none"
  },
  button: {
    marginLeft: 10,
    padding: "12px 18px",
    borderRadius: 25,
    border: "none",
    backgroundColor: "#007bff",
    color: "#fff",
    cursor: "pointer"
  }
};

export default Chat;