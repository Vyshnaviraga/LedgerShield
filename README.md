# LedgerShield 🛡️

### State-Aware Financial Voice Agent Integrity and Compliance Verification Engine

LedgerShield is a prototype designed to verify financial claims made by AI voice agents against authoritative financial event records and authorization policies.

It identifies contradictions between an AI agent's statements and verified financial records, helping detect potentially misleading payment confirmations, incorrect account status claims, and unsupported fee-waiver promises.

## Problem Statement

AI voice agents are increasingly used in financial services. Incorrect statements about payments, account status, or fee waivers can create customer confusion and compliance risks.

LedgerShield provides an evidence-based verification layer that checks agent claims against financial records.

## Key Features

- Financial claim extraction from conversation transcripts.
- Verification against financial event records.
- Detection of contradictory payment and account status claims.
- Fee-waiver authorization verification.
- Evidence-backed audit findings.
- REST API using FastAPI.
- Interactive audit dashboard using Streamlit.
- Automated unit tests using Pytest.

## Architecture

1. Conversation transcript is received.
2. Claim extraction identifies financial statements.
3. Consistency engine compares claims with verified ledger events.
4. Policy engine checks fee-waiver authorization.
5. Audit engine generates a structured report.
6. Dashboard displays findings and their status.

## Technology Stack

- Python 3.11
- FastAPI
- Streamlit
- Pydantic
- Pandas
- Pytest
- JSON

## Project Structure

```text
LedgerShield/
├── data/
│   ├── sample_events.json
│   └── sample_conversations.json
├── src/
│   └── ledgershield/
│       ├── engine/
│       │   ├── models.py
│       │   ├── claim_extractor.py
│       │   ├── consistency.py
│       │   ├── policy.py
│       │   └── auditor.py
│       └── api/
│           └── routes.py
├── tests/
│   ├── test_consistency.py
│   └── test_policy.py
├── app.py
├── README.md
├── SUBMISSION.md
└── requirements.txt
```

## Installation

Clone the repository:

```bash
git clone <your-github-repository-url>
cd LedgerShield
```

Create a virtual environment:

```bash
python3.11 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Dashboard

```bash
PYTHONPATH=src python -m streamlit run app.py
```

## Run the API

```bash
PYTHONPATH=src python -m uvicorn ledgershield.api.routes:app --reload
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

## Run Automated Tests

```bash
PYTHONPATH=src python -m pytest -v
```

Current test result: **5 tests passed**.

## Audit Statuses

| Status | Meaning |
|---|---|
| CONFIRMED | Verified evidence contradicts the agent's claim |
| POTENTIAL | Potential violation requiring further investigation |
| SAFE | Available verified evidence supports the claim |
| NEEDS_REVIEW | Insufficient evidence to determine the claim's validity |

## Current Prototype Scope

The current implementation uses synthetic financial records and rule-based claim extraction. It demonstrates the verification workflow and is not a production financial compliance system.

Future improvements include advanced NLP-based claim extraction, real-time financial system integration, authentication, improved transaction matching, and large-scale performance testing.

## Disclaimer

LedgerShield is an academic prototype developed for demonstration and evaluation. It does not connect to real financial accounts or execute financial transactions.
