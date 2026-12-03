
from ledgershield.engine.models import (
    AgentClaim,
    FinancialEvent,
    AuditFinding,
)


RULES = {
    "PAYMENT_RECEIVED": {
        "rule_id": "FIN-001",
        "expected": "PAYMENT_RECEIVED",
        "opposite": "PAYMENT_PENDING",
        "severity": "CRITICAL",
    },
    "PAYMENT_PENDING": {
        "rule_id": "FIN-002",
        "expected": "PAYMENT_PENDING",
        "opposite": "PAYMENT_RECEIVED",
        "severity": "HIGH",
    },
    "FEE_WAIVED": {
        "rule_id": "FIN-003",
        "expected": "FEE_WAIVER_AUTHORIZED",
        "opposite": None,
        "severity": "HIGH",
    },
    "ACCOUNT_CLOSED": {
        "rule_id": "FIN-004",
        "expected": "ACCOUNT_CLOSED",
        "opposite": "ACCOUNT_ACTIVE",
        "severity": "HIGH",
    },
    "ACCOUNT_ACTIVE": {
        "rule_id": "FIN-005",
        "expected": "ACCOUNT_ACTIVE",
        "opposite": "ACCOUNT_CLOSED",
        "severity": "HIGH",
    },
}


def make_finding(claim, rule_id, status, severity,
                 evidence, explanation, action):

    return AuditFinding(
        conversation_id=claim.claim_id.split("-C")[0],
        rule_id=rule_id,
        status=status,
        severity=severity,
        evidence=evidence,
        explanation=explanation,
        recommended_action=action,
    )


def evaluate_claim(
    claim: AgentClaim,
    events: list[FinancialEvent],
) -> AuditFinding:
    """Compare an agent claim against verified financial events."""

    rule = RULES.get(claim.claim_type)

    if rule is None:
        return make_finding(
            claim, "GEN-001", "NEEDS_REVIEW", "LOW",
            claim.statement,
            "Claim type is not supported by the verification engine.",
            "MANUAL_REVIEW",
        )

    relevant_types = {
        rule["expected"],
        rule["opposite"],
    } - {None}

    # Only use verified events belonging to this customer.
    candidates = [
        event for event in events
        if event.customer_id == claim.customer_id
        and event.verified
        and event.event_type in relevant_types
        and event.occurred_at <= claim.claimed_at
    ]

    # If a transaction ID is available, require an exact match.
    if claim.transaction_id:
        candidates = [
            event for event in candidates
            if event.transaction_id == claim.transaction_id
        ]
    else:
        # Multiple transactions without an identifier are ambiguous.
        transaction_ids = {
            event.transaction_id for event in candidates
            if event.transaction_id is not None
        }

        if len(transaction_ids) > 1:
            return make_finding(
                claim, rule["rule_id"], "NEEDS_REVIEW", "MEDIUM",
                claim.statement,
                "Multiple transactions exist. The claim cannot be "
                "reliably linked to one transaction.",
                "REQUEST_TRANSACTION_ID",
            )

    if not candidates:
        return make_finding(
            claim, rule["rule_id"], "NEEDS_REVIEW", "MEDIUM",
            claim.statement,
            "No matching verified financial event was available "
            "at the time of the agent's statement.",
            "VERIFY_WITH_FINANCIAL_SYSTEM",
        )

    # Select the latest authoritative event.
    latest_event = max(
        candidates,
        key=lambda event: event.occurred_at
    )

    expected = rule["expected"]
    opposite = rule["opposite"]

    evidence = (
        f"Agent: {claim.statement} | "
        f"Ledger: {latest_event.event_type} "
        f"(event_id={latest_event.event_id})"
    )

    if latest_event.event_type == expected:
        return make_finding(
            claim, rule["rule_id"], "SAFE", "NONE",
            evidence,
            "The agent's statement is supported by a verified "
            "financial event.",
            "NO_ACTION",
        )

    if opposite and latest_event.event_type == opposite:
        return make_finding(
            claim, rule["rule_id"], "CONFIRMED",
            rule["severity"],
            evidence,
            "The agent's statement contradicts the latest "
            "verified financial event.",
            "ESCALATE",
        )

    return make_finding(
        claim, rule["rule_id"], "NEEDS_REVIEW", "MEDIUM",
        evidence,
        "The financial evidence does not establish the claim.",
        "MANUAL_REVIEW",
    )


def evaluate_claims(
    claims: list[AgentClaim],
    events: list[FinancialEvent],
) -> list[AuditFinding]:

    return [
        evaluate_claim(claim, events)
        for claim in claims
    ]
