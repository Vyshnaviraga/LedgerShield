import json
import sys
from pathlib import Path

import pandas as pd
import streamlit as st

# Make the project source folder available
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from ledgershield.engine.models import Conversation, FinancialEvent
from ledgershield.engine.auditor import audit_conversation


st.set_page_config(
    page_title="LedgerShield",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ LedgerShield")
st.subheader("Financial Voice Agent Integrity Verification")
st.write(
    "Verify financial claims made by AI voice agents against "
    "authoritative financial records."
)


@st.cache_data
def load_data():
    with open(ROOT / "data" / "sample_events.json", "r") as file:
        events_data = json.load(file)

    with open(ROOT / "data" / "sample_conversations.json", "r") as file:
        conversations_data = json.load(file)

    return events_data, conversations_data


try:
    events_data, conversations_data = load_data()

    events = [
        FinancialEvent(**event)
        for event in events_data
    ]

    reports = []

    for conversation_data in conversations_data:
        conversation = Conversation(**conversation_data)
        report = audit_conversation(conversation, events)
        reports.append(report)

except Exception as error:
    st.error(f"Unable to load or audit the sample data: {error}")
    st.stop()


# Dashboard metrics
total = len(reports)
confirmed = sum(r.confirmed_violations for r in reports)
review = sum(r.potential_violations for r in reports)
clear = sum(1 for r in reports if r.overall_status == "CLEAR")

st.divider()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Conversations", total)
col2.metric("Confirmed Violations", confirmed)
col3.metric("Potential / Review", review)
col4.metric("Clear Conversations", clear)

st.divider()

# Results table
st.subheader("Audit Results")

table_data = []

for report in reports:
    table_data.append({
        "Conversation ID": report.conversation_id,
        "Customer ID": report.customer_id,
        "Findings": report.total_findings,
        "Confirmed": report.confirmed_violations,
        "Potential": report.potential_violations,
        "Overall Status": report.overall_status
    })

df = pd.DataFrame(table_data)
st.dataframe(df, width="stretch", hide_index=True)
# Detailed results
st.divider()
st.subheader("Detailed Audit Report")

conversation_ids = [r.conversation_id for r in reports]

selected_id = st.selectbox(
    "Select a conversation",
    conversation_ids
)

selected_report = next(
    r for r in reports
    if r.conversation_id == selected_id
)

st.write(f"**Overall Status:** {selected_report.overall_status}")

for index, finding in enumerate(selected_report.findings, start=1):
    with st.expander(
        f"{index}. {finding.rule_id} — {finding.status}"
    ):
        st.write(f"**Severity:** {finding.severity}")
        st.write(f"**Evidence:** {finding.evidence}")
        st.write(f"**Explanation:** {finding.explanation}")
        st.write(
            f"**Recommended Action:** {finding.recommended_action}"
        )

st.divider()
st.caption("LedgerShield | Prototype for Yubi Engineering Campus Challenge")