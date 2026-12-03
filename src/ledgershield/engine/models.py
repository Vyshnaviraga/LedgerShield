
from datetime import datetime
from decimal import Decimal
from typing import Literal, Optional
from pydantic import BaseModel, Field, ConfigDict


class FinancialEvent(BaseModel):
    """Authoritative event from the financial system."""

    model_config = ConfigDict(extra="forbid")

    event_id: str
    customer_id: str
    event_type: Literal[
        "PAYMENT_RECEIVED",
        "PAYMENT_PENDING",
        "FEE_WAIVER_AUTHORIZED",
        "ACCOUNT_CLOSED",
        "ACCOUNT_ACTIVE"
    ]
    occurred_at: datetime
    source_system: str
    verified: bool = False
    transaction_id: Optional[str] = None
    amount: Optional[Decimal] = None


class AgentClaim(BaseModel):
    """A financial claim made by an AI voice agent."""

    model_config = ConfigDict(extra="forbid")

    claim_id: str
    customer_id: str
    claim_type: Literal[
        "PAYMENT_RECEIVED",
        "PAYMENT_PENDING",
        "FEE_WAIVED",
        "ACCOUNT_CLOSED",
        "ACCOUNT_ACTIVE",
        "UNKNOWN"
    ]
    statement: str
    claimed_at: datetime
    transaction_id: Optional[str] = None


class Conversation(BaseModel):
    """One customer-agent interaction."""

    model_config = ConfigDict(extra="forbid")

    conversation_id: str
    customer_id: str
    transcript: str
    claims: list[AgentClaim] = Field(default_factory=list)


class AuditFinding(BaseModel):
    """Evidence-backed result of a compliance check."""

    conversation_id: str
    rule_id: str
    status: Literal[
        "CONFIRMED",
        "POTENTIAL",
        "SAFE",
        "NEEDS_REVIEW"
    ]
    severity: Literal[
        "CRITICAL",
        "HIGH",
        "MEDIUM",
        "LOW",
        "NONE"
    ]
    evidence: str
    explanation: str
    recommended_action: str


class AuditReport(BaseModel):
    """Final report produced by LedgerShield."""

    conversation_id: str
    customer_id: str
    total_findings: int = 0
    confirmed_violations: int = 0
    potential_violations: int = 0
    findings: list[AuditFinding] = Field(default_factory=list)
    overall_status: str = "PENDING"
