# LedgerShield – Yubi Engineering Campus Challenge

## Project Title
LedgerShield: State-Aware Financial Voice Agent Integrity and Compliance Verification Engine

## Problem Statement
AI voice agents in financial services may communicate incorrect information about payment status, account status, or fee waivers. Such statements can create customer confusion and potential compliance risks.

## Proposed Solution
LedgerShield introduces a verification layer that evaluates financial claims made by voice agents against verified financial event records and authorization policies.

The system identifies contradictions, checks authorization evidence, and generates structured audit reports.

## Core Features
1. Extract financial claims from conversation transcripts.
2. Compare payment and account-status claims against verified ledger events.
3. Verify fee-waiver authorization.
4. Identify unsupported claims requiring human review.
5. Generate evidence-backed audit findings.
6. Display results through an interactive dashboard.

## Technology Stack
- Python
- FastAPI
- Streamlit
- Pydantic
- Pandas
- Pytest

## Demonstration Scenarios
The prototype includes five synthetic conversation scenarios:
- Incorrect payment confirmation.
- Correct payment confirmation.
- Authorized fee waiver.
- Incorrect account status.
- Payment pending confirmation.

## Testing
Five automated unit tests currently pass:
- Three financial consistency tests.
- Two fee-waiver policy tests.

## Limitations
The current prototype uses synthetic records and rule-based text extraction. It does not perform live voice transcription or connect to real banking systems. Production-scale performance has not been tested.

## Future Scope
- Advanced NLP-based claim extraction.
- Real-time financial event integration.
- Improved transaction and timestamp matching.
- Authentication and audit logging.
- Large-scale performance testing.

## Conclusion
LedgerShield demonstrates how financial voice-agent statements can be independently verified using authoritative records and deterministic policy checks, creating a foundation for safer and more accountable AI-assisted financial communication.
