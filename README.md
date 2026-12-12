# Investment Agent

A Streamlit frontend uses a FastAPI backend to read and write investment transactions in MongoDB.

## Prerequisites

- Windows with Python 3.14 installed
- A MongoDB connection string with access to the project database

## First-time setup

Run these commands from the repository root in PowerShell:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Create or update the root `.env` file with your local settings:

```env
MONGO_URI=mongodb+srv://<db-user>:<url-encoded-password>@<cluster-host>/
APP_USERNAME=<frontend-login-username>
APP_PASSWORD=<frontend-login-password>
API_BASE_URL=http://127.0.0.1:8000
```

Replace the placeholders with your own values. URL-encode reserved characters in the MongoDB password. The `.env` file is ignored by Git; do not commit credentials.

## Run the application

Keep **two terminals** open, both started from the repository root.

**Terminal 1 — backend API:**

```powershell
.\.venv\Scripts\python.exe -m uvicorn app.main:app --app-dir backend --reload
```

The API is available at <http://127.0.0.1:8000>; interactive API docs are at <http://127.0.0.1:8000/docs>.

**Terminal 2 — frontend:**

```powershell
.\.venv\Scripts\python.exe -m streamlit run frontend\home.py
```

Open the frontend at <http://localhost:8501>. Stop either service with `Ctrl+C` in its terminal.

## Troubleshooting

- If the backend says `MONGO_URI must be set`, check that the root `.env` contains a valid MongoDB URI.
- If the frontend cannot connect to the API, make sure the backend is running and `API_BASE_URL` is `http://127.0.0.1:8000`.
