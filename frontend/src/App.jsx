import "./App.css";
import { useState, useEffect, useRef } from "react";
import { motion } from "framer-motion";

function App() {
  const [query, setQuery] = useState("");
  const [logs, setLogs] = useState([]);
  const [showCanvas, setShowCanvas] = useState(false);
  const [output, setOutput] = useState("");

  const messagesEndRef = useRef(null);

  // Auto-scroll the terminal down as new logs and responses arrive
  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [logs]);

  const handleSubmit = async () => {
    if (!query.trim()) return;

    const userPrompt = query;
    setQuery("");

    // Append the user prompt to the history stream[cite: 2]
    setLogs((prev) => [...prev, { type: "prompt", text: userPrompt }]);

    try {
      const response = await fetch("http://127.0.0.1:8000/query", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ message: userPrompt }),
      });

      if (!response.body) return;

      const reader = response.body.getReader();
      const decoder = new TextDecoder();
      let buffer = "";

      while (true) {
        const { value, done } = await reader.read();
        if (done) break;

        buffer += decoder.decode(value, { stream: true });
        const lines = buffer.split("\n");
        buffer = lines.pop();

        for (const line of lines) {
          if (!line.trim()) continue;
          
          const packet = JSON.parse(line);

          if (packet.type === "log") {
            // Append real-time agent pipeline actions[cite: 2]
            setLogs((prev) => [...prev, { type: "pipeline", text: packet.message }]);
          } else if (packet.type === "response") {
            const finalAnswer = packet.output || "No response received";
            
            // 1. Update the focused active canvas on the right side
            setOutput(finalAnswer);
            setShowCanvas(true);

            // 2. SAVE THE FULL OUTPUT inside the terminal history stream[cite: 2]
            setLogs((prev) => [
              ...prev, 
              { type: "agent-response", text: finalAnswer }
            ]);
          }
        }
      }

    } catch (err) {
      console.error(err);
      setLogs((prev) => [
        ...prev,
        { type: "error", text: "❌ Failed to connect backend" },
      ]); // cite: 2
    }
  };

  return (
    <div className={`app ${showCanvas ? "split" : ""}`}>
      <motion.div
        className="terminal-container"
        animate={{ x: 0 }}
        transition={{ duration: 0.8 }}
      >
        <div className="terminal-header">
          STUDENT INFORMATION SYSTEM
        </div>

        <div className="terminal-output">
          {logs.map((log, index) => (
            <div key={index} className={`log-item ${log.type}`}>
              {log.type === "prompt" && <span className="prompt-prefix">&gt; </span>}
              
              {/* Render structural block wrappers if the item is a saved output payload */}
              {log.type === "agent-response" ? (
                <div className="saved-response-box">
                  <div className="saved-response-tag">OUTPUT ARCHIVE</div>
                  <pre className="saved-response-text">{log.text}</pre>
                </div>
              ) : (
                <span className="log-text">{log.text}</span>
              )}
            </div>
          ))}
          <div ref={messagesEndRef} />
        </div>

        <div className="terminal-body">
          <span>{">"}</span>
          <input
            className="terminal-input"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Ask about students..."
            onKeyDown={(e) => {
              if (e.key === "Enter") {
                handleSubmit();
              }
            }}
          />
        </div>
      </motion.div>

      {showCanvas && (
        <motion.div
          className="output-canvas"
          initial={{ opacity: 0, x: 100 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ duration: 0.8 }}
        >
          <h2>Agent Response</h2>
          <div
            style={{
              whiteSpace: "pre-wrap",
              lineHeight: "1.7",
              textAlign: "left",
              overflowY: "auto",
            }}
          >
            {output}
          </div>
        </motion.div>
      )}
    </div>
  );
}

export default App;