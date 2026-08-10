from pydantic import BaseModel


class TicketRequest(BaseModel):
    message: str


class TicketResponse(BaseModel):
    category: str
    priority: str
    summary: str
    recommended_action: str