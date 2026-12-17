import { useState } from "react";
import api, { getErrorMessage } from "../services/api";

const SUGGESTIONS = [
  "What's the weather in Pune and Mumbai?",
  "Show the latest tech news",
  "Summarize recent GitHub activity for octocat",
  "List my tasks and suggest what to prioritize",
];

const prettyToolName = (name = "") =>
  name.replaceAll("_", " ").replace(/\b\w/g, (letter) => letter.toUpperCase());

function Agent() {
  const [query, setQuery] = useState("");
  const [response, setResponse] = useState("");
  const [toolCalls, setToolCalls] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const send = async (text) => {
    const cleanQuery = text.trim();
    if (!cleanQuery || loading) return;

    try {
      setLoading(true);
      setError("");
      setResponse("");
      setToolCalls([]);
      const res = await api.post("/agent", { query: cleanQuery });
      setResponse(res.data.response || "The agent returned an empty response.");
      setToolCalls(Array.isArray(res.data.tool_calls) ? res.data.tool_calls : []);
    } catch (requestError) {
      setError(getErrorMessage(requestError, "Unable to contact the AI agent."));
    } finally {
      setLoading(false);
    }
  };

  const askAgent = () => {
    const text = query.trim();
    if (text) send(text);
  };

  return (
    <div className="card agent-card">
      <div className="agent-heading">
        <div>
          <p className="eyebrow">Gemini • Function calling</p>
          <h2>🤖 AI Agent</h2>
          <p className="agent-subtitle">
            Ask a question. The agent decides which tools and live data it needs.
          </p>
        </div>
        <span className="agent-status"><span /> Tool-enabled</span>
      </div>

      <div className="agent-input-container">
        <input
          type="text"
          placeholder="Try: Compare today's weather in Pune and Mumbai..."
          value={query}
          maxLength={1000}
          onChange={(event) => setQuery(event.target.value)}
          onKeyDown={(event) => {
            if (event.key === "Enter") askAgent();
          }}
          disabled={loading}
        />
        <button className="primary-btn" onClick={askAgent} disabled={loading || !query.trim()}>
          {loading ? "Working..." : "Ask Agent"}
        </button>
        <button
          className="secondary-btn"
          onClick={() => {
            const prompt = "Generate my day using the weather in Pune, latest technology news, and my saved tasks. Use the relevant tools.";
            setQuery(prompt);
            send(prompt);
          }}
          disabled={loading}
        >
          Generate My Day
        </button>
      </div>

      <div className="suggestion-list">
        {SUGGESTIONS.map((suggestion) => (
          <button key={suggestion} className="suggestion-chip" onClick={() => {
            setQuery(suggestion);
            send(suggestion);
          }} disabled={loading}>
            {suggestion}
          </button>
        ))}
      </div>

      {(loading || response || error) && (
        <section className="agent-result" aria-live="polite">
          <div className="result-label">AGENT RESPONSE</div>
          {loading ? <p className="loading-state">Reasoning and selecting tools...</p> : null}
          {error ? <p className="agent-error">{error}</p> : null}
          {response ? <p className="agent-answer">{response}</p> : null}
        </section>
      )}

      {toolCalls.length > 0 && (
        <section className="tool-trace">
          <div className="tool-trace-heading">
            <strong>Execution trace</strong>
            <span>{toolCalls.length} tool call{toolCalls.length === 1 ? "" : "s"}</span>
          </div>
          {toolCalls.map((tool, index) => (
            <div className="tool-call" key={`${tool.name}-${index}`}>
              <div className="tool-call-main">
                <span className="tool-icon">⚙</span>
                <div>
                  <strong>{prettyToolName(tool.name)}</strong>
                  <small>{JSON.stringify(tool.arguments || {})}</small>
                </div>
              </div>
              <span className={`tool-result-status ${tool.status}`}>
                {tool.status === "success" ? "Completed" : "Failed"}
              </span>
            </div>
          ))}
        </section>
      )}

      {!response && !loading && !error && (
        <p className="agent-hint">The agent can call Weather, News, GitHub and Task tools. It can also combine multiple tools in one request.</p>
      )}
    </div>
  );
}

export default Agent;
