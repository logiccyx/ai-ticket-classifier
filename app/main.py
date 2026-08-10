from fastapi import FastAPI
from app.models import TicketRequest, TicketResponse

from app.ai_service import classify_ticket

app = FastAPI(
    title="AI Support Ticket Classifier",
    version="1.0.0",
)

@app.get("/")
def root():
    return {
        "service": "AI Ticket Classifier",
        "status": "healthy",
        "version": "1.0.0"
    }


@app.post("/classify", response_model=TicketResponse)
def classify(ticket: TicketRequest):
    return classify_ticket(ticket.message)