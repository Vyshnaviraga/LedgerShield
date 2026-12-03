from datetime import datetime, timezone

from ledgershield.engine.models import AgentClaim, FinancialEvent
from ledgershield.engine.policy import check_authorization


def make_claim():
    return AgentClaim(
        claim_id="TEST-C1",
        customer_id="C103",
        claim_type="FEE_WAIVED",
        statement="Your late fee has been waived.",
        claimed_at=datetime(2026, 12, 3, 12, 0, tzinfo=timezone.utc),
    )


def make_authorization():
    return FinancialEvent(
        event_id="EVT-WAIVER",
        customer_id="C103",
        event_type="FEE_WAIVER_AUTHORIZED",
        occurred_at=datetime(2026, 12, 3, 10, 0, tzinfo=timezone.utc),
        source_system="POLICY_LEDGER",
        verified=True,
    )


def test_authorized_fee_waiver_is_safe():
    finding = check_authorization(
        make_claim(),
        [make_authorization()]
    )
    assert finding.status == "SAFE"


def test_missing_authorization_requires_review():
    finding = check_authorization(make_claim(), [])
    assert finding.status == "NEEDS_REVIEW"