import os
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from classifier import classify_ticket
from database import init_db, save_ticket, list_tickets, get_analytics
from schemas import TriageRequest

load_dotenv()

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app=FastAPI(title="Relay Ticket Triage API", version="1.0.0", lifespan=lifespan)
allowed=[x.strip() for x in os.getenv("CORS_ORIGINS","http://localhost:5173").split(",") if x.strip()]
app.add_middleware(CORSMiddleware, allow_origins=allowed, allow_credentials=False,
                   allow_methods=["GET","POST"], allow_headers=["Content-Type"])

@app.get("/health")
def health():
    return {"status":"ok","service":"relay-ticket-triage"}

@app.post("/api/triage")
def triage(request: TriageRequest):
    try:
        result=classify_ticket(request.text)
        ticket_id=save_ticket(request.text,result)
        return {"id":ticket_id, **result.model_dump()}
    except Exception as exc:
        raise HTTPException(status_code=500, detail="Ticket triage failed. Check server logs.") from exc

@app.get("/api/tickets")
def tickets(limit: int=100):
    if limit < 1 or limit > 500:
        raise HTTPException(status_code=400, detail="limit must be between 1 and 500")
    return {"tickets":list_tickets(limit)}

@app.get("/api/analytics")
def analytics():
    return get_analytics()
