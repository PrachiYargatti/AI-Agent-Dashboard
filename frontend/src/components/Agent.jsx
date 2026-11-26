import { useState } from "react";
import api, { getErrorMessage } from "../services/api";

const PLACEHOLDER =
  "Ask about the weather, tech news, GitHub activity or your tasks, or tap “Generate My Day”.";

function Agent() {
  const [query, setQuery] = useState("");
  const [response, setResponse] = useState("");
  const [loading, setLoading] = useState(false);

  const send = async (text) => {
    try {
      setLoading(true);
      const res = await api.post("/agent", { query: text });
      setResponse(res.data.response);
    } catch (error) {
      console.error(error);
      setResponse(getErrorMessage(error, "Unable to contact the AI agent."));
    } finally {
      setLoading(false);
    }
  };

  const askAgent = () => {
    const text = query.trim();
    if (text) send(text);
  };

  return (
    <div className="card">
      <h2>🤖 AI Agent</h2>

      <div className="agent-input-container">
        <input
          type="text"
          placeholder="Ask anything..."
          value={query}
          maxLength={1000}
          onChange={(e) => setQuery(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === "Enter") askAgent();
          }}
        />

        <button className="primary-btn" onClick={askAgent} disabled={loading}>
          Ask
        </button>

        <button className="secondary-btn" onClick={() => send("generate my day")} disabled={loading}>
          Generate My Day
        </button>
      </div>

      <div className="response-box" aria-live="polite">
        <p>{loading ? "Thinking..." : response || PLACEHOLDER}</p>
      </div>
    </div>
  );
}

export default Agent;
