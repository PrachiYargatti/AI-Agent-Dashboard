# 🤖 AI Agent Dashboard

A full-stack productivity dashboard for busy IT professionals. It brings live weather, tech news, GitHub activity and a persistent task list into one page, and adds an AI agent (Google Gemini) that answers questions and writes a personalised daily briefing.

**Live demo:** https://ai-agent-dashboard-eta-fawn.vercel.app  
**API:** https://ai-agent-dashboard-api-ghad.onrender.com (free tier, so the first request after a quiet period can take up to a minute while the server wakes up)

## Features

- **Weather**: search any city for temperature, condition, humidity and wind, plus a 5-day high/low forecast chart built from real forecast data.
- **Tech news**: top technology headlines with source and link.
- **GitHub activity**: recent public events for any username.
- **Tasks**: add and delete tasks, stored in MongoDB Atlas.
- **AI agent**: ask in natural language. Questions about weather, news, GitHub or tasks are answered from live data; anything else goes to Gemini.
- **Generate My Day**: combines weather, headlines and your tasks into one short briefing written by Gemini. If one data source is down, the briefing still generates and says that section is unavailable.

## Architecture

```text
React (Vite) ──HTTP──▶ FastAPI
                         │
                routes → services
                         │
      ┌──────────┬───────┼──────────┬──────────────┐
      ▼          ▼       ▼          ▼              ▼
 OpenWeather   NewsAPI  GitHub   MongoDB Atlas   Gemini
```

Routes only validate input and call a service. Services talk to the outside world and raise a `ServiceError` with an HTTP status, which `main.py` turns into a JSON `{"detail": "..."}` response. The frontend shows that message directly.

### How the agent works

The agent is **rule-based routing with an LLM fallback**:

1. "generate my day", "daily briefing" or "my day" builds a briefing prompt from weather, news and tasks and sends it to Gemini.
2. Queries mentioning weather, tasks, news or GitHub are answered from the matching service. The city is parsed from phrases like "weather in Mumbai".
3. Everything else is sent to Gemini as a general question.

Keyword routing is simple, fast and predictable, but it is not Gemini function calling (see Future improvements).

## Tech stack

| Layer | Technology |
| --- | --- |
| Frontend | React 19, Vite, Axios, Recharts, CSS |
| Backend | Python, FastAPI, Uvicorn, Requests, Pydantic |
| Database | MongoDB Atlas (PyMongo) |
| AI | Google Gemini (`gemini-2.5-flash`) |
| External APIs | OpenWeather, NewsAPI, GitHub REST API |
| Hosting | Vercel (frontend), Render (backend) |

## API

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/` | Health check |
| GET | `/weather?city=Pune` | Current weather |
| GET | `/weather/forecast?city=Pune` | Daily high/low for the next 5 days |
| GET | `/news` | Top 5 technology headlines |
| GET | `/github?username=octocat` | 5 most recent public events |
| GET | `/tasks` | List tasks |
| POST | `/tasks` | Create a task (`{"title": "...", "status": "Pending"}`) |
| DELETE | `/tasks/{task_id}` | Delete a task |
| POST | `/agent` | Ask the agent (`{"query": "..."}`) |

Interactive docs are available at `/docs` when the backend is running. Errors use proper status codes (400 invalid input, 404 not found, 429 rate limited, 502 upstream failure, 503 not configured or database unavailable).

## Project structure

```text
ai-agent-dashboard/
├── backend/
│   ├── app/
│   │   ├── main.py            # app, CORS, error handler, router wiring
│   │   ├── config.py          # environment variables
│   │   ├── routes/            # weather, news, github, tasks, agent
│   │   ├── services/          # business logic and external API calls
│   │   └── database/          # MongoDB connection
│   ├── tests/                 # unit tests
│   ├── scripts/               # helper scripts
│   ├── requirements.txt
│   └── .env.example
└── frontend/
    └── src/
        ├── components/        # Weather, WeatherChart, News, Github, Tasks, Agent
        ├── hooks/useApi.js    # shared data-fetching hook
        └── services/api.js    # Axios instance and error helper
```

## Getting started

You need Python 3.10+, Node.js 18+, and API keys for OpenWeather, NewsAPI and Gemini, plus a MongoDB Atlas connection string.

### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env            # then fill in your keys
uvicorn app.main:app --reload
```

The API runs at http://127.0.0.1:8000.

### Frontend

```bash
cd frontend
npm install
npm run dev
```

The app runs at http://localhost:5173 and talks to the local backend (set in `.env.development`). For a production build, set `VITE_API_URL` to your backend URL.

### Tests and linting

```bash
cd backend && python -m unittest discover -s tests -t .
cd frontend && npm run lint
```

## Deployment

- **Backend (Render):** root directory `backend`, build command `pip install -r requirements.txt`, start command `uvicorn app.main:app --host 0.0.0.0 --port $PORT`. Add the variables from `.env.example` in the dashboard, and add your frontend URL to `ALLOWED_ORIGINS`.
- **Frontend (Vercel):** root directory `frontend`, and set `VITE_API_URL` to the Render URL.

## Design decisions

- **FastAPI**: fast, type-driven validation, automatic API docs.
- **React + Vite**: component-based UI with quick builds.
- **MongoDB Atlas**: hosted database with a flexible document model, a good fit for simple task documents.
- **Service layer**: keeps external calls out of the routes, so they are easy to test and replace.
- **Graceful failure**: every outgoing call has a timeout, upstream errors are mapped to clear messages, and no secrets or stack traces are returned to the client.

## Future improvements

- Use Gemini function calling so the model decides which tool to run.
- User authentication and per-user tasks.
- Task completion tracking.
- Caching news responses to protect the NewsAPI free quota.
- Chat history, calendar and email integrations.
