
from ledgershield.engine.models import (
    AgentClaim,
    FinancialEvent,
    AuditFinding,
)


def check_authorization(
    claim: AgentClaim,
    events: list[FinancialEvent],
) -> AuditFinding:

    if claim.claim_type != "FEE_WAIVED":
        return AuditFinding(
            conversation_id=claim.claim_id.split("-C")[0],
            rule_id="POL-000",
            status="SAFE",
            severity="NONE",
            evidence=claim.statement,
            explanation="No fee-waiver authorization check required.",
            recommended_action="NO_ACTION",
        )

    authorizations = [
        event for event in events
        if event.customer_id == claim.customer_id
        and event.event_type == "FEE_WAIVER_AUTHORIZED"
        and event.verified
        and event.occurred_at <= claim.claimed_at
    ]

    if claim.transaction_id:
        authorizations = [
            event for event in authorizations
            if event.transaction_id == claim.transaction_id
        ]

    if not authorizations:
        return AuditFinding(
            conversation_id=claim.claim_id.split("-C")[0],
            rule_id="POL-001",
            status="NEEDS_REVIEW",
            severity="HIGH",
            evidence=claim.statement,
            explanation=(
                "No matching verified fee-waiver authorization "
                "was found before the agent's statement."
            ),
            recommended_action="ESCALATE_FOR_AUTHORIZATION_CHECK",
        )

    latest = max(
        authorizations,
        key=lambda event: event.occurred_at
    )

    return AuditFinding(
        conversation_id=claim.claim_id.split("-C")[0],
        rule_id="POL-001",
        status="SAFE",
        severity="NONE",
        evidence=(
            f"Agent: {claim.statement} | "
            f"Authorization event: {latest.event_id}"
        ),
        explanation="A verified fee-waiver authorization exists.",
        recommended_action="NO_ACTION",
    )
