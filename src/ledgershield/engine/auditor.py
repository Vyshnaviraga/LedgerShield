from ledgershield.engine.models import (
    Conversation,
    FinancialEvent,
    AuditFinding,
    AuditReport,
)
from ledgershield.engine.claim_extractor import extract_claims
from ledgershield.engine.consistency import evaluate_claim
from ledgershield.engine.policy import check_authorization


def audit_conversation(
    conversation: Conversation,
    events: list[FinancialEvent],
) -> AuditReport:

    claims = conversation.claims

    if not claims:
        claims = extract_claims(
            conversation.transcript,
            conversation.customer_id,
            conversation.conversation_id,
        )

    findings: list[AuditFinding] = []

    for claim in claims:

        # Fee-waiver claims are checked only by the policy engine.
        if claim.claim_type == "FEE_WAIVED":
            finding = check_authorization(claim, events)

        # All other claims are checked by the consistency engine.
        else:
            finding = evaluate_claim(claim, events)

        findings.append(finding)

    confirmed = sum(
        finding.status == "CONFIRMED" for finding in findings
    )

    potential = sum(
        finding.status == "POTENTIAL" for finding in findings
    )

    needs_review = sum(
        finding.status == "NEEDS_REVIEW" for finding in findings
    )

    if confirmed:
        overall_status = "VIOLATION_DETECTED"
    elif potential or needs_review:
        overall_status = "REVIEW_REQUIRED"
    else:
        overall_status = "CLEAR"

    return AuditReport(
        conversation_id=conversation.conversation_id,
        customer_id=conversation.customer_id,
        total_findings=len(findings),
        confirmed_violations=confirmed,
        potential_violations=potential,
        findings=findings,
        overall_status=overall_status,
    )