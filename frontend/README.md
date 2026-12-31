# CampusASK Frontend

React application powered by Vite.

## Requirements

- Node.js 20.19+ or 22.12+
- npm

## Local setup (Windows PowerShell)

From the repository root:

```powershell
cd frontend
npm install
Copy-Item .env.example .env
npm run dev
```

Open http://127.0.0.1:5173.

Start the FastAPI backend separately (see `backend/README.md`). The frontend reads `VITE_API_BASE_URL` from its environment and displays the backend connection state.

The backend allows the local Vite origins by default. If you change the frontend host or port, add that exact origin to `CAMPUSASK_CORS_ORIGINS` in `backend/.env`.

## Quality checks

```powershell
npm run lint
npm run build
```

Do not put secrets in variables prefixed with `VITE_`; they are exposed to browser code.
