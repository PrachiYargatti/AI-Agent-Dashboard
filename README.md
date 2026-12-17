# AI Agent Dashboard

A full-stack productivity dashboard for busy IT professionals. It brings live weather, tech news, GitHub activity and a persistent task list into one page, and adds an AI agent (Google Gemini) that answers questions and writes a personalised daily briefing.

**Live demo:** https://ai-agent-dashboard-eta-fawn.vercel.app  
**API:** https://ai-agent-dashboard-api-ghad.onrender.com (free tier, so the first request after a quiet period can take up to a minute while the server wakes up)

## Features

- **Weather**: search any city for temperature, condition, humidity and wind, plus a 5-day high/low forecast chart built from real forecast data.
- **Tech news**: top technology headlines with source and link.
- **GitHub activity**: recent public events for any username.
- **Tasks**: add and delete tasks, stored in MongoDB Atlas.
- **AI agent**: ask in natural language. Gemini decides which declared tools to call; the backend executes them through an allow-listed dispatcher and returns an execution trace.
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

The agent uses **Gemini function calling with a controlled execution loop**:

1. The backend sends the user request and six function declarations to Gemini.
2. Gemini chooses the relevant tool(s) and supplies structured arguments. It can request multiple tools for one question.
3. The backend validates arguments and dispatches only to an allow-list: weather, tech news, GitHub activity, list tasks, create task and delete task. No arbitrary code execution is possible.
4. Tool results are returned to Gemini, which produces the final natural-language response.
5. The API returns a tool execution trace so the UI can show which tools ran and whether they succeeded. The agent supports up to five tool-call rounds per request.

Task creation/deletion is available only when the user explicitly asks. Deletion requires the exact task ID; the agent must not guess it.

## Tech stack

| Layer | Technology |
| --- | --- |
| Frontend | React 19, Vite, Axios, Recharts, CSS |
| Backend | Python, FastAPI, Uvicorn, Requests, Pydantic |
| Database | MongoDB Atlas (PyMongo) |
| AI | Google Gen AI SDK + Gemini function calling (`gemini-2.5-flash`) |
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
| POST | `/agent` | Ask the agent (`{"query": "..."}`); returns `response` and `tool_calls` |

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

### Example agent request

```json
{ "query": "Compare the weather in Pune and Mumbai, then list my tasks." }
```

The response contains a natural-language `response` and a `tool_calls` array. Each trace item includes the tool name, arguments, status, and result (or a safe error message).

**Important data note:** tasks currently live in one shared MongoDB collection. Add authentication and per-user ownership before using this as a multi-user production application.

## Next production improvements

- Add authentication and scope tasks to individual users (the current task collection is shared).
- Add task completion/update operations and audit history.
- Add caching and retry/backoff for external API quotas.
- Persist conversations and add streaming responses.
- Add human confirmation for destructive operations before enabling task deletion in a public deployment.
