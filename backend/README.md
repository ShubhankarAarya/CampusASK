# CampusASK Backend

The backend is a modular FastAPI application. It is one application with separate modules, not a set of microservices.

## Requirements

- Python 3.11 or newer
- pip

## Local setup (Windows PowerShell)

From the repository root:

```powershell
cd backend
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
uvicorn app.main:app --reload
```

If PowerShell blocks virtual-environment activation, invoke the environment's Python directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

## Verify the API

- Health check: http://127.0.0.1:8000/health
- Versioned health check: http://127.0.0.1:8000/api/v1/health
- Interactive API docs: http://127.0.0.1:8000/docs

Expected health response:

```json
{"status": "ok", "service": "CampusASK API"}
```

## Run tests

From the `backend` directory:

```powershell
python -m pytest
```

## Configuration

Settings use the `CAMPUSASK_` environment-variable prefix. Copy `.env.example` to `.env` for local development. Never commit real passwords, tokens, or API keys.

Current configuration:
- `CAMPUSASK_APP_NAME`
- `CAMPUSASK_ENVIRONMENT`
- `CAMPUSASK_API_V1_PREFIX`

The health endpoint checks that the API process responds; it does not claim that PostgreSQL, Qdrant, or other future dependencies are healthy.
