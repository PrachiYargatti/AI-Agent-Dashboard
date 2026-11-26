import "./App.css";

import Weather from "./components/Weather";
import Github from "./components/Github";
import News from "./components/News";
import Tasks from "./components/Tasks";
import Agent from "./components/Agent";

const highlights = [
  {
    icon: "🌦",
    title: "Live Weather",
    text: "Get current conditions and climate details for any city.",
  },
  {
    icon: "💻",
    title: "GitHub Pulse",
    text: "Spot recent repository activity at a glance.",
  },
  {
    icon: "📰",
    title: "Tech Headlines",
    text: "Stay informed with the latest technology updates.",
  },
  {
    icon: "🤖",
    title: "AI Assistant",
    text: "Ask questions and generate a personalized daily briefing.",
  },
];

function App() {
  return (
    <div className="container">
      <header className="hero">
        <div className="hero-copy">
          <p className="eyebrow">AI • Productivity • Insights</p>
          <h1>AI Agent Dashboard</h1>
          <p>
            Keep track of weather, news, GitHub activity, tasks, and AI help in one calm, modern workspace.
          </p>
          <div className="hero-actions">
            <span className="pill">Live data</span>
            <span className="pill">Fast UI</span>
            <span className="pill">Clean dashboard</span>
          </div>
        </div>

        <div className="hero-panel">
          <h3>Today at a glance</h3>
          <ul>
            <li>Weather updates in seconds</li>
            <li>Fresh tech headlines</li>
            <li>Task tracking with persistence</li>
          </ul>
        </div>
      </header>

      <section className="overview-grid">
        {highlights.map((item) => (
          <div className="overview-card" key={item.title}>
            <span className="overview-icon">{item.icon}</span>
            <h3>{item.title}</h3>
            <p>{item.text}</p>
          </div>
        ))}
      </section>

      <section className="dashboard-grid">
        <Weather />
        <Github />
        <News />
        <Tasks />
      </section>

      <section className="agent-section">
        <Agent />
      </section>
    </div>
  );
}

export default App;