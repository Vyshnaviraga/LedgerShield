import re
from datetime import datetime, timezone

from ledgershield.engine.models import AgentClaim

PATTERNS = {
    "PAYMENT_RECEIVED": [
        r"\bpayment\b.{0,40}\b(received|successfully received|completed|successful)\b",
        r"\b(received|completed)\b.{0,30}\bpayment\b",
    ],
    "PAYMENT_PENDING": [
        r"\bpayment\b.{0,40}\b(pending|processing|not completed)\b",
    ],
    "FEE_WAIVED": [
        r"\b(fee|charge|late fee)\b.{0,40}\b(waived|removed|cancelled)\b",
        r"\b(waived|removed|cancelled)\b.{0,30}\b(fee|charge)\b",
    ],
    "ACCOUNT_CLOSED": [
        r"\baccount\b.{0,40}\b(closed|deactivated)\b",
    ],
    "ACCOUNT_ACTIVE": [
        r"\baccount\b.{0,40}\b(active|activated|open)\b",
    ],
}


def is_negated(text, start):
    preceding = text[max(0, start - 70):start].lower()
    negative_words = [
        "not", "never", "cannot", "can't",
        "unable to", "hasn't", "has not",
        "isn't", "is not", "don't"
    ]

    return any(
        re.search(r"\b" + re.escape(word) + r"\b", preceding)
        for word in negative_words
    )


def extract_claims(transcript, customer_id, conversation_id):
    claims = []
    claim_number = 1

    for claim_type, patterns in PATTERNS.items():
        for pattern in patterns:
            match = re.search(pattern, transcript, re.IGNORECASE)

            if not match:
                continue

            if is_negated(transcript, match.start()):
                continue

            claims.append(
                AgentClaim(
                    claim_id=f"{conversation_id}-C{claim_number}",
                    customer_id=customer_id,
                    claim_type=claim_type,
                    statement=transcript,
                    claimed_at=datetime.now(timezone.utc),
                )
            )

            claim_number += 1
            break

    return claims