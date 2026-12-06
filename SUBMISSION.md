Problem 4 – AI Voice Agent Safety & Invariant Verification

Candidate Name:** Raga Veera Vyshnavi

Institution & Roll Identifier:** VIT-AP | 23BCE9573

GitHub Repository Link:** https://github.com/Vyshnaviraga/LedgerShield

Target Commit Hash:** To be provided separately to the campus coordinator after final code freeze.

1. Problem Definition

Financial institutions increasingly use AI-powered voice agents to communicate with customers about payments, transactions, account status, and service requests. Incorrect statements, unsupported promises, and unauthorized actions can create financial and compliance risks.

LedgerShield addresses this problem by validating claims made by simulated AI voice agents against trusted financial event records and authorization policies.

2. Solution Approach with Use Case

LedgerShield processes conversation records and verifies extracted claims against financial events.

1. Load customer conversation records and financial event data.
2. Extract claims such as payment confirmations, payment status, account status, and fee-waiver statements.
3. Match claims with customer records and relevant transaction events.
4. Verify fee-waiver claims against authorization records.
5. Generate findings with evidence-based statuses.
6. Display audit results through a Streamlit dashboard.

The system distinguishes confirmed contradictions from missing evidence. Missing evidence is treated as requiring review rather than automatically proving a violation.

A rule-based extraction approach was selected for predictable and explainable verification in the current prototype.

3. User Interface Design

The Streamlit dashboard provides:

- Total conversations audited.
- Confirmed violations.
- Potential or review cases.
- Clear conversations.
- Conversation-level audit results.
- Detailed findings for individual conversations.

4. System Architecture & Technical Approach

The project uses Python, FastAPI, Streamlit, Pydantic, and pytest.

The architecture contains the following modules:

- **Claim Extractor:** Extracts financial claims using rule-based pattern matching.
- **Consistency Engine:** Compares claims with verified financial events.
- **Policy Engine:** Checks authorization for fee-waiver claims.
- **Auditor:** Coordinates verification and generates audit reports.
- **FastAPI:** Exposes audit functionality through an API.
- **Streamlit:** Displays audit summaries and detailed findings.

Structured financial records are represented using Pydantic models. JSON files provide synthetic conversation and event data for evaluation.

5. Invariants, Concurrency & Edge Conditions

The prototype follows these verification principles:

- Claims must be associated with the relevant customer.
- Only verified and relevant financial events are considered supporting evidence.
- Events must be consistent with the claim timeline.
- Transaction identifiers are checked when available.
- Unauthorized or contradictory claims must not be classified as safe.
- Missing evidence must result in review rather than an assumed violation.

The automated test suite covers payment contradictions, matching payment records, missing evidence, authorized fee waivers, and missing authorization.

Concurrency guarantees and large-scale stress testing have not yet been implemented.

6. Empirical Benchmarks & Performance Metrics

The current prototype was evaluated using five synthetic conversation scenarios.

Observed results:

- Total conversations: 5
- Confirmed violations: 2
- Clear conversations: 3
- Automated tests passed: 5

These results demonstrate expected behavior on the supplied sample scenarios. Large-scale throughput, latency percentiles, and 100,000-call performance have not yet been benchmarked.

**Environment:** Python 3.11 virtual environment on macOS. Evaluation uses synthetic JSON records.

7. Trade-Off Analysis & Scalability Limits

Rule-based claim extraction provides explainability and predictable behavior but has limited flexibility when handling varied natural-language expressions.

JSON-based sample records simplify prototyping but are not suitable for high-volume production workloads.

At larger scales, the system would require:

- Streaming ingestion and distributed processing.
- Persistent event storage and indexed customer records.
- More robust NLP-based claim extraction.
- Parallel audit workers and workload management.
- Monitoring, observability, and performance benchmarking.

The current implementation is a functional prototype and has not been validated at production scale.

8. AI Assistance Audit Log

ChatGPT was used as an AI development assistant for implementation guidance, debugging, code explanations, and documentation.

During development, overlapping extraction patterns caused duplicate findings for certain claims. The issue was diagnosed by reviewing extracted claims and corrected by limiting duplicate matches for each claim type.

Generated code and test results were reviewed and executed locally. Final verification is based on the implemented rules and automated tests.