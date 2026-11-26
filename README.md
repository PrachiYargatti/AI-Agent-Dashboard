# 🤖 AI Agent Dashboard

<<<<<<< HEAD
A full-stack productivity dashboard for busy IT professionals. It brings live weather, tech news, GitHub activity and a persistent task list into one page, and adds an AI agent (Google Gemini) that answers questions and writes a personalised daily briefing.

**Live demo:** https://ai-agent-dashboard-eta-fawn.vercel.app  
**API:** https://ai-agent-dashboard-api-ghad.onrender.com (free tier, so the first request after a quiet period can take up to a minute while the server wakes up)

## Features
=======
An **AI-powered productivity dashboard** that combines real-time information, task management, and a Gemini-powered AI assistant in one place.

Built using **React.js, Python, FastAPI, MongoDB Atlas, and Google Gemini**, the application helps users monitor weather conditions, explore technology news, track GitHub activity, manage tasks, and generate personalized daily briefings.

The project demonstrates practical applications of **Generative AI, LLM integration, intent-based query routing, REST APIs, and full-stack development**.
>>>>>>> 0d3113235e12bed284662ff81808063d8f175072

- **Weather**: search any city for temperature, condition, humidity and wind, plus a 5-day high/low forecast chart built from real forecast data.
- **Tech news**: top technology headlines with source and link.
- **GitHub activity**: recent public events for any username.
- **Tasks**: add and delete tasks, stored in MongoDB Atlas.
- **AI agent**: ask in natural language. Questions about weather, news, GitHub or tasks are answered from live data; anything else goes to Gemini.
- **Generate My Day**: combines weather, headlines and your tasks into one short briefing written by Gemini. If one data source is down, the briefing still generates and says that section is unavailable.

<<<<<<< HEAD
## Architecture

```text
React (Vite) ──HTTP──▶ FastAPI
                         │
                routes → services
                         │
      ┌──────────┬───────┼──────────┬──────────────┐
      ▼          ▼       ▼          ▼              ▼
 OpenWeather   NewsAPI  GitHub   MongoDB Atlas   Gemini
=======
## ✨ Key Features

### 🤖 1. Gemini-Powered AI Assistant

- Integrated the **Google Gemini 2.5 Flash API** for natural-language processing and AI-generated responses.
- Implemented **intent-based query routing** to identify requests related to weather, news, GitHub activity, tasks, and daily briefings.
- Connected the AI assistant to backend functions that retrieve relevant information from external APIs and MongoDB.
- Supports natural-language questions through an interactive React interface.

### ☀️ 2. AI-Generated Daily Briefing

The **Generate My Day** feature creates a personalized productivity briefing using information collected from multiple sources.

It combines:
- Current weather information for Mumbai.
- Recent technology news headlines.
- Tasks stored in the database.
- Gemini-generated recommendations and suggested focus areas.

The collected information is incorporated into a structured prompt to generate a concise daily summary.

### 🌦️ 3. Weather Monitoring

- Retrieves current weather information using the **OpenWeather API**.
- Allows users to search for weather conditions by city.
- Displays temperature, weather conditions, humidity, and wind speed.
- Presents weather information through a dedicated React component.

### 📰 4. Technology News Feed

- Retrieves technology headlines using the **NewsAPI**.
- Displays article titles and links to the original sources.
- Allows users to open articles directly from the dashboard.

### 💻 5. GitHub Activity Tracker

- Retrieves recent public GitHub events using the **GitHub REST API**.
- Supports searching for GitHub usernames.
- Displays recent event types and associated repository names.
- Helps users inspect public developer activity from the dashboard.

### 📋 6. Task Management

- Add tasks through the dashboard interface.
- Store task information in MongoDB.
- Retrieve saved tasks from the backend.
- Include existing tasks in the AI-generated daily briefing.

---

## 🛠️ Tech Stack

| Category | Technologies |
|---|---|
| Frontend | React.js, JavaScript, HTML5, CSS3 |
| UI Components | React components, custom CSS |
| Data Visualization | Recharts |
| HTTP Client | Axios |
| Backend | Python, FastAPI |
| AI and Generative AI | Google Gemini API, Gemini 2.5 Flash |
| AI Workflow | Prompt engineering, intent-based query routing |
| Database | MongoDB, MongoDB Atlas |
| External APIs | OpenWeather API, NewsAPI, GitHub REST API |
| Environment Configuration | python-dotenv |
| HTTP Requests | Python Requests |
| Development Tools | Git, GitHub, npm, Uvicorn |

---

## 🏗️ System Architecture

```text
                 ┌─────────────────────────┐
                 │       React Frontend    │
                 │                         │
                 │  Weather | News         │
                 │  GitHub  | Tasks        │
                 │  AI Assistant           │
                 └────────────┬────────────┘
                              │
                         Axios Requests
                              │
                              ▼
                 ┌─────────────────────────┐
                 │      FastAPI Backend    │
                 │                         │
                 │  REST API Endpoints     │
                 │  Request Processing     │
                 └────────────┬────────────┘
                              │
                              ▼
                 ┌─────────────────────────┐
                 │     AI Agent Layer      │
                 │                         │
                 │  Intent-Based Routing   │
                 │  Data Retrieval         │
                 │  Prompt Construction    │
                 └───────┬────────┬────────┘
                         │        │
              ┌──────────┘        └──────────┐
              ▼                              ▼
    ┌───────────────────┐         ┌───────────────────┐
    │ External Services │         │  MongoDB Database │
    │                   │         │                   │
    │ OpenWeather API   │         │ Tasks Collection  │
    │ NewsAPI            │         │                   │
    │ GitHub REST API    │         └───────────────────┘
    └─────────┬─────────┘
              │
              ▼
    ┌────────────────────┐
    │ Google Gemini API  │
    │                    │
    │ AI Responses       │
    │ Daily Briefings    │
    └────────────────────┘
>>>>>>> 0d3113235e12bed284662ff81808063d8f175072
```

Routes only validate input and call a service. Services talk to the outside world and raise a `ServiceError` with an HTTP status, which `main.py` turns into a JSON `{"detail": "..."}` response. The frontend shows that message directly.

<<<<<<< HEAD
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
=======
## 🧠 AI Agent Workflow

The AI assistant uses **intent-based routing** to select an appropriate backend function for a user's request.

### Step 1: Receive User Query

The user enters a natural-language question through the React interface.

Example:

```text
Show me the latest technology news.
```

### Step 2: Route the Query

The FastAPI backend passes the query to the agent service.

The service checks for keywords associated with supported categories:

- Weather
- Tasks
- News
- GitHub
- Daily briefing

### Step 3: Retrieve Relevant Information

Based on the detected intent, the backend invokes the corresponding function.

For example, a news request retrieves technology headlines from NewsAPI, while a task request retrieves saved tasks from MongoDB.

### Step 4: Generate an AI Response

For general queries, the application sends the prompt to **Google Gemini 2.5 Flash**.

For daily briefings, the backend first gathers weather information, news headlines, and saved tasks, then combines them into a structured prompt for Gemini.

### Step 5: Display the Result

The backend returns the response to the React frontend, where the AI assistant displays it to the user.

---

## 🔄 Generate My Day Workflow

```text
            User Clicks
          "Generate My Day"
                  |
                  ▼
           FastAPI Backend
                  |
                  ▼
          AI Agent Service
                  |
        ┌─────────┼─────────┐
        ▼         ▼         ▼
     Weather     News      Tasks
        |         |         |
        ▼         ▼         ▼
   OpenWeather  NewsAPI   MongoDB
        |         |         |
        └─────────┼─────────┘
                  |
                  ▼
          Structured Prompt
                  |
                  ▼
        Google Gemini 2.5 Flash
                  |
                  ▼
        Personalized Daily
             Briefing
                  |
                  ▼
           React Dashboard
```

---

## 📁 Project Structure

```text
AI-Agent-Dashboard/
│
├── backend/
│   ├── app/
│   │   ├── database/
│   │   │   └── connection.py
│   │   │
│   │   ├── routes/
│   │   │   ├── agent.py
│   │   │   ├── github.py
│   │   │   ├── news.py
│   │   │   ├── tasks.py
│   │   │   └── weather.py
│   │   │
│   │   ├── services/
│   │   │   ├── agent_service.py
│   │   │   ├── gemini_service.py
│   │   │   ├── github_service.py
│   │   │   ├── news_service.py
│   │   │   └── weather_service.py
│   │   │
│   │   └── main.py
│   │
│   ├── requirements.txt
│   └── test_model.py
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── assets/
│   │   ├── components/
│   │   │   ├── Agent.jsx
│   │   │   ├── Github.jsx
│   │   │   ├── News.jsx
│   │   │   ├── Tasks.jsx
│   │   │   ├── Weather.jsx
│   │   │   └── WeatherChart.jsx
│   │   │
│   │   ├── services/
│   │   │   └── api.js
│   │   │
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── index.css
│   │   └── main.jsx
│   │
│   ├── package.json
│   └── vite.config.js
│
├── .gitignore
└── README.md
>>>>>>> 0d3113235e12bed284662ff81808063d8f175072
```

## Getting started

<<<<<<< HEAD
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
=======
## ⚙️ Installation and Setup

### Prerequisites

Make sure you have installed:

- Python 3.10 or a compatible version supported by the dependencies.
- Node.js and npm.
- A MongoDB database, either local MongoDB or MongoDB Atlas.
- API keys for Google Gemini, OpenWeather, and NewsAPI.

### 1. Clone the Repository

```bash
git clone https://github.com/PrachiYargatti/AI-Agent-Dashboard.git
cd AI-Agent-Dashboard
```

### 2. Configure the Backend

Navigate to the backend directory:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

On macOS or Linux:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file inside the `backend/` directory:

```env
GEMINI_API_KEY=your_gemini_api_key
OPENWEATHER_API_KEY=your_openweather_api_key
NEWS_API_KEY=your_newsapi_key
MONGO_URI=your_mongodb_connection_string
GITHUB_USERNAME=your_github_username
```

**Important:**
- `GEMINI_API_KEY` is used to authenticate requests to the Gemini API.
- `OPENWEATHER_API_KEY` is used to retrieve weather information.
- `NEWS_API_KEY` is used to retrieve technology headlines.
- `MONGO_URI` is used by the MongoDB connection module.
- `GITHUB_USERNAME` is used by the AI agent's GitHub activity retrieval function.

Keep your `.env` file private. Never commit API keys or database credentials to GitHub.

### 4. Start the Backend

From the `backend/` directory, run:

```bash
uvicorn app.main:app --reload
```

The backend will run at:

```text
http://127.0.0.1:8000
```

Open the interactive API documentation at:

```text
http://127.0.0.1:8000/docs
```

### 5. Configure the Frontend

Open a new terminal and navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

Vite will display the local frontend address, normally:
>>>>>>> 0d3113235e12bed284662ff81808063d8f175072

### Tests and linting

```bash
cd backend && python -m unittest discover -s tests -t .
cd frontend && npm run lint
```

<<<<<<< HEAD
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
=======
**API configuration:** The current `frontend/src/services/api.js` file uses the deployed backend URL directly. For local development, change the Axios `baseURL` to `http://127.0.0.1:8000`.

---

## 🔌 Backend API Endpoints

The main FastAPI application exposes the following endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check whether the backend is running |
| GET | `/weather?city=Pune` | Retrieve current weather for a city |
| GET | `/github?username=octocat` | Retrieve recent public GitHub events |
| GET | `/news` | Retrieve technology headlines |
| POST | `/agent` | Submit a query to the AI assistant |
| GET | `/tasks` | Retrieve saved tasks |
| POST | `/tasks` | Add a task to MongoDB |

### Example: Ask the AI Agent

**Request:**

```http
POST /agent
Content-Type: application/json
```

```json
{
  "query": "Show me the latest technology news"
}
```

**Response format:**

```json
{
  "response": "The latest technology news headlines..."
}
```

The exact response depends on the query, API availability, and Gemini's generated output.

---

## 🗄️ Database

The project uses **MongoDB** to store task information.

The database connection is configured in:

```text
backend/app/database/connection.py
```

The application uses the database:

```text
ai_dashboard
```

The task collection is:

```text
tasks
```

A task can contain fields such as:

```json
{
  "title": "Complete AI project documentation",
  "status": "Pending"
}
```

The task structure is based on the data submitted by the frontend.

---

## 🎨 Frontend Components

| Component | Responsibility |
|---|---|
| `App.jsx` | Organizes the dashboard layout |
| `Agent.jsx` | Provides AI chat and daily briefing interactions |
| `Weather.jsx` | Displays weather information and city search |
| `WeatherChart.jsx` | Visualizes temperature data using Recharts |
| `News.jsx` | Displays technology headlines |
| `Github.jsx` | Searches and displays public GitHub activity |
| `Tasks.jsx` | Supports adding and displaying tasks |
| `api.js` | Configures the Axios client for backend communication |

The interface uses reusable React components to separate individual dashboard features.

---

## 🔐 Security and Configuration

- Store API keys and database credentials in environment variables.
- Never upload the `.env` file to a public repository.
- Configure CORS for trusted frontend origins only.
- Validate and sanitize user input before processing requests.
- Add request timeouts, rate limiting, and robust error handling before production deployment.
- Protect database access with appropriate MongoDB credentials and network restrictions.

---

## ⚠️ Current Limitations

- The AI agent uses **keyword-based intent routing**, rather than a fully autonomous planning or tool-calling framework.
- The weather chart currently uses **sample temperature data**, not a live forecast returned by OpenWeather.
- The task API currently implements retrieval and creation in the main application. The frontend also contains a delete-task request, but the corresponding delete endpoint is not implemented in `main.py`.
- Weather, news, GitHub, and Gemini features depend on external service availability and valid configuration.
- The current implementation does not include user authentication or per-user task isolation.
- API error handling and production security can be improved before public deployment.

---

## 🚀 Future Enhancements

Potential improvements include:

- Add **LLM-based tool calling** and more flexible agent orchestration.
- Introduce structured output validation for AI-generated responses.
- Add task completion, editing, deletion, priorities, and deadlines.
- Implement authentication and user-specific dashboards.
- Replace sample chart data with historical weather or forecast data.
- Add automated backend and frontend tests.
- Improve API retries, logging, and rate-limit handling.
- Add conversation history and persistent AI chat sessions.
- Deploy the application with environment-specific configuration and production monitoring.

---

## 🎯 Project Highlights

This project demonstrates practical experience with:

- **Generative AI and LLM integration** using the Google Gemini API.
- **Prompt engineering** for structured, context-aware daily briefings.
- **AI agent workflows** using intent-based query routing.
- **Python and FastAPI** for backend development.
- **REST API integration** with external data sources.
- **MongoDB** for persistent task storage.
- **React.js** for an interactive, component-based dashboard.
>>>>>>> 0d3113235e12bed284662ff81808063d8f175072
