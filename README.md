# Relay — AI Customer Support Ticket Triage

Relay classifies incoming support tickets by category, urgency, sentiment and team, then drafts a safe first response. The project includes a React/Vite frontend, FastAPI backend, Pydantic validation, optional OpenAI LLM integration, SQLite persistence, and a 20-ticket labelled evaluation set.

## Features
- Single-ticket triage and CSV batch import from the React UI.
- Categories: Billing, Bug report, Account, Other.
- Priority: P1 (critical) through P4 (low).
- Sentiment: Positive, Neutral, Negative, Frustrated.
- Team routing and suggested first reply.
- SQLite persistence and `/api/tickets`, `/api/analytics` endpoints.
- LLM JSON output validated with Pydantic; one retry is attempted for invalid model output.
- Safe demo fallback if no API key is configured or the model response cannot be validated.
- Dashboard and local browser persistence.

## Architecture and engineering decisions
- **React + Vite:** component-based interactive UI and fast local development.
- **Python + FastAPI:** readable API layer with automatic OpenAPI docs and typed request/response handling.
- **Pydantic:** rejects invalid categories, priorities, sentiment values, teams and malformed request lengths.
- **OpenAI API (server-side only):** language understanding and drafted replies; model/API key are configurable.
- **SQLite:** lightweight persistent relational storage suitable for a self-contained prototype.
- **Recharts:** dashboard visualizations.
- **Fallback classifier:** allows local demonstration without credentials, but it is rule-based and must not be described as LLM accuracy.

## Run locally (Windows PowerShell)

### 1. Backend
```powershell
cd backend
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```
Open `backend/.env` and add your own `OPENAI_API_KEY`. Leave it blank to run in demo mode. Never paste your key into frontend files or commit `.env`.

Start the API:
```powershell
uvicorn main:app --reload --port 8000
```
API docs: http://localhost:8000/docs

### 2. Frontend (new terminal)
```powershell
cd frontend
npm install
Copy-Item .env.example .env
npm run dev
```
Open the Vite URL, usually http://localhost:5173.

`VITE_API_BASE_URL` in `frontend/.env` should point to the backend. The frontend falls back to demo keyword classification when the backend cannot be reached; the interface will show a notice.

## CSV format
The first row is a header. The app reads ticket text from the remaining columns:
```csv
id,subject,body
1,Refund request,"I was charged twice and need a refund urgently"
2,Login issue,"I cannot log in to my account"
```

## Test and measure accuracy
The file `data/sample_tickets.json` contains 35 synthetic sample tickets. `data/sample_tickets.csv` is a small CSV you can upload in the UI. The file `tests/labelled_tickets.json` contains 20 manually labelled evaluation examples. Start the backend with the intended model configured, then from the repository root run:
```powershell
py tests/evaluate.py
```
The script calls the live API and reports category, priority, sentiment and team accuracy. Record the output in your project report. Accuracy is not pre-claimed: model results depend on the configured model and prompt. The examples are a small development evaluation set, not a statistically representative benchmark.

Run backend unit tests:
```powershell
cd backend
pip install -r pytest-requirements.txt
pytest -q
```

## API
- `GET /health` — health check.
- `POST /api/triage` — body `{ "text": "..." }`; returns structured classification and stores the ticket.
- `GET /api/tickets?limit=100` — recent stored tickets.
- `GET /api/analytics` — counts by category and priority.

## Deployment
- `render.yaml` defines the FastAPI service and persistent disk. Set `OPENAI_API_KEY` and `CORS_ORIGINS` in the Render dashboard.
- Deploy `frontend/` as a Vercel project (or another static host). Set `VITE_API_BASE_URL` to the deployed backend URL, rebuild, and deploy. Set backend `CORS_ORIGINS` to the exact deployed frontend origin.
- The SQLite file is stored on the Render disk at `/var/data/tickets.db`. Use a persistent disk; ephemeral filesystems can be reset on redeploy.
- Do not expose `OPENAI_API_KEY` in any `VITE_` variable. Frontend environment variables are public at build time.

## Security notes
- Secrets are read only by the backend from environment variables.
- `.env` files and local database files are excluded by `.gitignore`; `.env.example` contains placeholders only.
- CORS is restricted to the configured frontend origin.
- Request text is limited to 2,000 characters; database writes use parameterized SQL.
- The prompt treats ticket text as untrusted and forbids asking for passwords, OTPs or full card details.
- Before production, add authentication/authorization, rate limiting, abuse monitoring, retention controls and HTTPS at the hosting layer. This educational prototype is not production-hardened.

## Understanding and improving the AI-generated code
Be prepared to explain:
1. `TriageRequest` validates the incoming ticket text and its length.
2. `SYSTEM_PROMPT` constrains the model to a known JSON schema and safe reply behavior.
3. `TriageResult` validates every model field; malformed output is retried and then safely falls back to deterministic demo classification.
4. `save_ticket` stores the ticket using SQLite parameterized SQL.
5. `tests/evaluate.py` compares live model predictions with hand-labelled expected values.
6. Improvements to consider: multilingual ticket handling, confidence scores, human review for P1/security tickets, better CSV parsing, authentication, rate limiting and larger held-out test sets.

## GitHub checklist
```powershell
git init
git add .
git status
git commit -m "Build AI customer support ticket triage"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/relay-ticket-triage.git
git push -u origin main
```
Create the public repository on GitHub first, then replace `YOUR_USERNAME` with your GitHub username. Confirm that no `.env`, API key, or database file is staged before pushing.
