# IntelliDesk AI

IntelliDesk AI is a full-stack task management application with an AI assistant. It helps users organize work, manage deadlines, and make better decisions about what to work on next.

## Live Demo

[Open IntelliDesk AI](https://intelli-desk-ai-chi.vercel.app/)

> The link above is the previously shared Vercel deployment. Deployment availability and the latest build should be checked in Vercel after the GitHub commits finish building.

## Screenshots

### Dashboard
![IntelliDesk AI dashboard](screenshots/dashboard.png)

### Task management
![IntelliDesk AI tasks](screenshots/tasks.png)

### AI task analysis
![IntelliDesk AI task analysis](screenshots/ai-analysis.png)

## Features

- User registration and login
- Create, update, and delete tasks
- Set task priority, status, and due dates
- AI-based individual task analysis
- AI-powered prioritization of all pending tasks
- Explainable priority recommendations and suggested next actions
- Estimated effort and complexity guidance
- Deadline conflict observations and missing-information assumptions
- Dashboard with task information
- Analytics, notifications, and settings

## AI Capabilities

### 1. Analyze an individual task

Enter a task description and ask the AI to assess its priority, estimated time, complexity, recommended steps, and productivity advice.

Example:

> Fix the production login issue before tomorrow's client demo.

### 2. Prioritize your pending tasks

Open **AI Assistant** and select **Prioritize My Pending Tasks**. IntelliDesk retrieves your saved tasks, excludes completed tasks, and sends the remaining task details to the AI service.

The AI considers the supplied deadlines, saved priority, task descriptions, possible business impact, dependencies mentioned in the task details, and estimated effort. It returns:

- A ranked order of tasks
- Recommended priority for each task
- A reason for each recommendation
- A practical next action
- Scheduling notes and estimated time
- Potential deadline conflicts
- Assumptions where important information is missing

The prioritization endpoint only returns recommendations. It does not automatically change task priority, status, or database records.

## Tech Stack

### Frontend
- React
- JavaScript
- HTML and CSS
- Vite
- Axios
- React Router

### Backend
- Python
- FastAPI
- SQLAlchemy
- REST API

### Database
- SQLite
- SQL

### AI
- Google Gemini API (Gemini model configured in the backend service)

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/ai/analyze` | Analyze one task |
| POST | `/ai/prioritize` | Rank pending tasks and explain recommendations |
| GET | `/tasks/` | Retrieve tasks |

The prioritization request includes task IDs, titles, descriptions, saved priorities, statuses, and due dates. Completed tasks are filtered out by the backend.

## Environment Configuration

Configure the backend environment variable:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Configure the frontend API URL for the deployed backend:

```env
VITE_API_URL=https://your-backend-service-url
```

Do not commit API keys or other secrets to GitHub.

## Run Locally

### Frontend

```bash
npm install
npm run dev
```

### Backend

From the `backend` directory, install dependencies and start the FastAPI application using your deployment/local ASGI configuration. The application entry point is `main:app`.

## Project Structure

```text
IntelliDesk-AI
├── backend
│   ├── models
│   ├── routes
│   ├── schemas
│   ├── services
│   ├── database.py
│   └── main.py
├── src
│   ├── components
│   ├── pages
│   ├── services
│   ├── App.jsx
│   └── main.jsx
├── public
├── screenshots
├── package.json
├── vite.config.js
└── README.md
```

## Repository

[GitHub - rameshreddyeedula/IntelliDesk-AI](https://github.com/rameshreddyeedula/IntelliDesk-AI)
