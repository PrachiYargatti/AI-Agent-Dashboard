# AI Agent Dashboard Specification

## 1. Overview
AI Agent Dashboard is a full-stack web application that gathers weather, technology news, GitHub activity, task management and an AI assistant into one dashboard.

## 2. Goals
- Give users a single, clean page for the signals they check every day.
- Integrate several external APIs behind one backend.
- Let users ask an AI assistant questions and get a personalised daily briefing.
- Persist tasks in a database.
- Stay usable when an external service fails.

## 3. Target users
Developers and IT professionals, students and freelancers.

## 4. Functional requirements

### Weather
- Search by city; show temperature, condition, humidity and wind speed.
- Show a 5-day high/low forecast chart.

### News
- Show the top technology headlines with title, source and link.

### GitHub
- Show the most recent public events for a given username.

### Tasks
- Add and delete tasks; tasks persist in MongoDB.

### AI agent
- Accept natural-language queries.
- Answer weather, news, GitHub and task queries from live data; send other queries to Gemini.

### Generate My Day
- Combine weather, news and tasks into a short Gemini-written briefing.
- Still produce a briefing if one source is unavailable.

## 5. Non-functional requirements
- Responsive layout.
- Input validation and meaningful HTTP status codes.
- Timeouts on every outgoing request.
- Secrets only in environment variables; `.env` is never committed.
- Runs locally and deploys to Vercel (frontend) and Render (backend).

## 6. Architecture
React single-page app → FastAPI REST API (routes → services) → OpenWeather, NewsAPI, GitHub API, MongoDB Atlas, Gemini.

## 7. API endpoints
| Method | Endpoint | Purpose |
| --- | --- | --- |
| GET | `/` | Health check |
| GET | `/weather` | Current weather |
| GET | `/weather/forecast` | 5-day forecast |
| GET | `/news` | Tech headlines |
| GET | `/github` | Recent public activity |
| GET | `/tasks` | List tasks |
| POST | `/tasks` | Create a task |
| DELETE | `/tasks/{task_id}` | Delete a task |
| POST | `/agent` | Ask the agent |

## 8. Future enhancements
Gemini function calling, authentication and per-user tasks, task completion tracking, news caching, calendar and email integration.
