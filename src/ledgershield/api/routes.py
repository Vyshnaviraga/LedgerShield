
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from ledgershield.engine.models import Conversation, FinancialEvent
from ledgershield.engine.auditor import audit_conversation

app = FastAPI(
    title="LedgerShield API",
    description="Financial Voice Agent Integrity Verification Engine",
    version="1.0.0",
)


class AuditRequest(BaseModel):
    conversation: Conversation
    events: list[FinancialEvent] = Field(default_factory=list)


@app.get("/")
def home():
    return {
        "project": "LedgerShield",
        "message": "Financial Agent Integrity API is running",
        "status": "operational",
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/audit")
def audit(request: AuditRequest):
    try:
        report = audit_conversation(
            request.conversation,
            request.events,
        )
        return report.model_dump(mode="json")

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Audit processing failed: {str(error)}",
        )
