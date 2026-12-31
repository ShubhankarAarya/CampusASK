# CampusASK Backend

The backend is a modular FastAPI application. It is one application with separate modules, not a set of microservices.

## Requirements

- Python 3.11 or newer
- pip
- PostgreSQL 15 or newer (needed for database features)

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
- `CAMPUSASK_API_V1_PREFIX`\n- `CAMPUSASK_CORS_ORIGINS` (comma-separated allowed frontend origins; defaults to local Vite origins)

The `/health` endpoint checks that the API process responds; it does not claim that PostgreSQL or Qdrant is healthy. Database connectivity is checked separately through `/api/v1/health/database`.

## PostgreSQL setup

Create a local PostgreSQL database and a dedicated user using your PostgreSQL administration tool. Put the connection URL in your local `.env` file as `CAMPUSASK_DATABASE_URL`. Example format (replace the username and password with your own values):

`CAMPUSASK_DATABASE_URL=postgresql+asyncpg://campusask_user:YOUR_PASSWORD@localhost:5432/campusask`

Never commit the real connection URL. The application uses SQLAlchemy's async engine and Alembic for schema migrations.

Apply migrations from the `backend` directory after installing dependencies and configuring the database:

```powershell
alembic upgrade head
```
