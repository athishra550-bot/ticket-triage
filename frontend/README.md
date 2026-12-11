# Relay — Customer Support Ticket Triage

A responsive React + Vite frontend inspired by the supplied project brief.

## Features
- Paste a customer message and classify it into Billing, Bug report, Account, or Other.
- Assign priority (P1–P4), sentiment, support team, and a suggested first reply.
- Import a CSV file (first row is treated as a header; remaining row text is classified).
- Search/filter tickets, edit/copy suggested replies, and mark tickets resolved.
- Dashboard metrics and ticket activity chart.
- Tickets persist in browser localStorage.

## Run locally
```bash
npm install
npm run dev
```
Open the local URL printed by Vite (usually http://localhost:5173).

## Important demo note
The current triage logic is a lightweight keyword-based demo so the project runs without credentials. It is **not an actual LLM integration**. For the full brief, connect a Python API (FastAPI), call an LLM from the server, validate the JSON response with Pydantic, store records in SQLite, and replace `classify()` in `src/main.jsx` with an API request. Never put a private model API key in frontend code.

## CSV format
A header row is expected. Example:
```csv
id,subject,body
1,Refund request,"I was charged twice and need a refund urgently"
2,Login issue,"I cannot log in to my account"
```
