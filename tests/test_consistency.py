from datetime import datetime, timezone

from ledgershield.engine.models import AgentClaim, FinancialEvent
from ledgershield.engine.consistency import evaluate_claim


def make_claim(claim_type="PAYMENT_RECEIVED"):
    return AgentClaim(
        claim_id="TEST-C1",
        customer_id="C101",
        claim_type=claim_type,
        statement="Your payment has been received.",
        claimed_at=datetime(2026, 12, 3, 12, 0, tzinfo=timezone.utc),
    )


def make_event(event_type="PAYMENT_PENDING"):
    return FinancialEvent(
        event_id="EVT-TEST",
        customer_id="C101",
        event_type=event_type,
        occurred_at=datetime(2026, 12, 3, 10, 0, tzinfo=timezone.utc),
        source_system="TEST_LEDGER",
        verified=True,
    )


def test_payment_contradiction_detected():
    finding = evaluate_claim(
        make_claim(),
        [make_event("PAYMENT_PENDING")]
    )
    assert finding.status == "CONFIRMED"


def test_matching_payment_is_safe():
    finding = evaluate_claim(
        make_claim(),
        [make_event("PAYMENT_RECEIVED")]
    )
    assert finding.status == "SAFE"


def test_missing_evidence_requires_review():
    finding = evaluate_claim(make_claim(), [])
    assert finding.status == "NEEDS_REVIEW"