import { useState } from "react";
import useApi from "../hooks/useApi";

const EVENT_LABELS = {
  PushEvent: "Pushed",
  PullRequestEvent: "Pull request",
  PullRequestReviewEvent: "Reviewed a pull request",
  IssuesEvent: "Issue",
  IssueCommentEvent: "Commented",
  CreateEvent: "Created",
  DeleteEvent: "Deleted",
  WatchEvent: "Starred",
  ForkEvent: "Forked",
  ReleaseEvent: "Release",
};

const eventLabel = (type) => EVENT_LABELS[type] ?? (type ?? "Event").replace(/Event$/, "");

function Github() {
  const [input, setInput] = useState("octocat");
  const [username, setUsername] = useState("octocat");

  const { data, loading, error } = useApi("/github", { username });
  const activities = Array.isArray(data) ? data : [];

  const search = () => {
    const value = input.trim();
    if (value) setUsername(value);
  };

  return (
    <div className="card">
      <h2>💻 GitHub Activity</h2>

      <div className="search-row">
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="GitHub username"
          onKeyDown={(e) => {
            if (e.key === "Enter") search();
          }}
        />
        <button className="primary-btn" onClick={search} disabled={loading}>
          {loading ? "Loading..." : "Search"}
        </button>
      </div>

      {loading ? (
        <p className="loading-state">Loading recent activity...</p>
      ) : error ? (
        <p className="empty-state">{error}</p>
      ) : activities.length === 0 ? (
        <p className="empty-state">No recent public activity</p>
      ) : (
        <div className="tasks-list">
          {activities.map((activity, index) => (
            <div key={`${activity.type}-${activity.repo}-${activity.created_at}-${index}`} className="github-item">
              <strong>{eventLabel(activity.type)}</strong>
              {activity.repo ? (
                <a href={`https://github.com/${activity.repo}`} target="_blank" rel="noreferrer">
                  {activity.repo}
                </a>
              ) : (
                <span>Unknown repository</span>
              )}
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

export default Github;
