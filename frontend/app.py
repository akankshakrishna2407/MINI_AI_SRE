
import streamlit as st
from datetime import datetime, date
from pathlib import Path
import sys
import json;
# Add the project root directory to Python's import path
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))
from database.db import (
    fetch_investigation_reports,
    save_approval,
    fetch_investigation_history
)
# -----------------------------------
# 1. PAGE CONFIGURATION
# -----------------------------------

st.set_page_config(
    page_title="Mini AI-SRE Dashboard",
    page_icon="🛡️",
    layout="wide"
)

# -----------------------------------
# 2. SESSION STATE
# -----------------------------------

if "decision" not in st.session_state:
    st.session_state.decision = "Pending"

if "history" not in st.session_state:
    st.session_state.history = [
        {
            "Time": "25 Dec 2026",
            "Activity": "Incident detected",
            "Status": "Complete"
        },
        {
            "Time": "25 Dec 2026",
            "Activity": "AI investigation completed",
            "Status": "Complete"
        }
    ]


# -----------------------------------
# 3. PROJECT HEADER
# -----------------------------------

st.title("🛡️ Mini AI-SRE Dashboard")

st.write(
    "AI-powered Site Reliability Engineering "
    "and Incident Investigation"
)

st.divider()


# -----------------------------------
# 4. INCIDENT OVERVIEW
# -----------------------------------

st.header("1. Incident Overview")

st.info("Demonstration dashboard using sample placeholder data.")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Incident ID", "INC-001")

with col2:
    st.metric("Severity", "High", delta="Critical attention")

with col3:
    st.metric("Incident Status", "Under Investigation")

st.subheader("Incident Details")

st.write("**Incident Title:** Application Server Response Failure")

st.write(
    "**Description:** The application server is experiencing "
    "unexpected response delays, affecting application performance."
)

st.divider()


# -----------------------------------
# 5. INCIDENT AND TIME SELECTION
# -----------------------------------

st.header("2. Select Incident and Time Period")

st.write(
    "Select an incident and date range to view "
    "the corresponding investigation records."
)

# Incident selection
incident_options = ["INC-001", "INC-002"]

selected_incident = st.selectbox(
    "Select Incident ID",
    incident_options
)

# Date selection
date_col1, date_col2 = st.columns(2)

with date_col1:
    start_date = st.date_input(
        "Start Date",
        value=date(2026, 12, 25)
    )

with date_col2:
    end_date = st.date_input(
        "End Date",
        value=date.today()
    )

# Retrieve button
if st.button("Retrieve Investigation Records"):

    if start_date > end_date:

        st.error("Start date cannot be later than end date.")

    else:

        st.session_state.selected_incident = selected_incident
        st.session_state.start_date = start_date
        st.session_state.end_date = end_date
        st.session_state.filters_submitted = True

# Display retrieved investigation records


if st.session_state.get("filters_submitted", False):

    st.success("Investigation filters applied successfully!")

    st.write(
        f"**Incident:** {st.session_state.selected_incident}"
    )

    st.write(
        f"**Date Range:** "
        f"{st.session_state.start_date} to "
        f"{st.session_state.end_date}"
    )

    reports = fetch_investigation_reports(
        st.session_state.selected_incident,
        st.session_state.start_date,
        st.session_state.end_date
    )

    if reports:

        st.subheader("Retrieved Investigation Records")

        for report in reports:

            with st.expander(
                f"Report {report[0]} - {report[1]} ({report[2]})"
            ):

                st.write("**Problem Summary:**", report[3])
                st.write("**Possible Root Causes:**", report[4])
                st.write("**Recommended Actions:**", report[5])
                st.write("**Confirmed Findings:**", report[6])
                st.write("**Unverified Hypotheses:**", report[7])
                st.write("**Missing Evidence:**", report[8])
                st.write("**Verification Status:**", report[9])
                st.write("**Approval Status:**", report[11])
                st.write("**Created At:**", report[13])

        # Select one report for detailed review
        st.subheader("Choose a report for detailed review")

        report_options = {
            f"Report {report[0]} - {report[1]} ({report[2]})": report
            for report in reports
        }

        selected_report_label = st.selectbox(
            "Select investigation report",
            list(report_options.keys())
        )

        st.session_state.active_report = report_options[
            selected_report_label
        ]

    else:

        st.warning(
            "No investigation records found for the selected filters."
        )

# -----------------------------------
# 6. INVESTIGATION REPORT
# -----------------------------------

st.header("3. Investigation Report")

if "active_report" in st.session_state:

    report = st.session_state.active_report

    st.subheader("Incident Summary")

    st.write("**Incident ID:**", report[1])
    st.write("**Severity:**", report[2])
    st.write("**Problem Summary:**", report[3])

    st.subheader("Possible Root Causes")

    root_causes = json.loads(report[4] or "[]")

    for cause in root_causes:
        st.warning(cause)

    st.subheader("Confirmed Findings")

    confirmed_findings = json.loads(report[6] or "[]")

    for finding in confirmed_findings:
        st.success(finding)

    st.subheader("Unverified Hypotheses")

    hypotheses = json.loads(report[7] or "[]")

    for hypothesis in hypotheses:
        st.warning(hypothesis)

    st.subheader("Missing Evidence")

    missing_evidence = json.loads(report[8] or "[]")

    for evidence in missing_evidence:
        st.info(evidence)

    st.subheader("Recommended Actions")

    recommended_actions = json.loads(report[5] or "[]")

    for i, action in enumerate(recommended_actions, start=1):
        st.write(f"{i}. {action}")

    st.subheader("Verification Status")
    st.write(report[9])

    st.subheader("Review Readiness")

    if report[10]:
        st.success("Ready for human review.")
    else:
        st.warning("Not ready for human review.")

    st.subheader("Approval Status")
    st.write(report[11])

    st.subheader("Reviewer Feedback")
    st.write(report[12] or "No reviewer feedback yet.")

    st.caption(f"Created At: {report[13]}")

else:

    st.info("Select an investigation report above to view its details.")

# -----------------------------------
# ADDITIONAL INVESTIGATION REPORT
# -----------------------------------

st.header("Additional Investigation Details")

# 1. Confirmed Findings
st.subheader("1. Confirmed Findings")

confirmed_findings = [
    "Application logs contain response timeout messages.",
    "CPU utilization is reported as 85%."
]

for finding in confirmed_findings:
    st.success(f"✓ {finding}")


# 2. Unverified Hypotheses
st.subheader("2. Unverified Hypotheses")

hypotheses = [
    "Database query latency may be contributing to delays.",
    "High server resource utilization may affect performance."
]

for hypothesis in hypotheses:
    st.warning(f"⚠ {hypothesis}")


# 3. Missing Evidence
st.subheader("3. Missing Evidence")

missing_evidence = [
    "Database query performance logs.",
    "Historical CPU utilization trends.",
    "Recent application deployment details."
]

for evidence in missing_evidence:
    st.info(f"ℹ {evidence}")


# 4. Recommended Actions
st.subheader("4. Recommended Actions")

recommended_actions = [
    "Investigate slow database queries.",
    "Review server resource utilization.",
    "Compare performance before and after recent changes."
]

for i, action in enumerate(recommended_actions, start=1):
    st.write(f"{i}. {action}")


# 5. GitHub Investigation Results
st.subheader("5. GitHub Investigation Results")

github_col1, github_col2 = st.columns(2)

with github_col1:
    st.write("**Related Commits**")
    st.info("Awaiting investigation data")

with github_col2:
    st.write("**Affected Files**")
    st.info("Awaiting investigation data")

st.write("**Supporting GitHub Evidence**")
st.info("Commit links, code snippets and diffs will appear here.")


# 6. Confidence Score
st.subheader("6. AI Confidence Score")

confidence_score = 75  # Illustrative sample value

st.progress(confidence_score / 100)

st.metric(
    "Investigation Confidence",
    f"{confidence_score}%"
)

st.caption(
    "Illustrative value only. Actual confidence will come "
    "from Member 2's investigation report."
)


# 7. Review Readiness
st.subheader("7. Review Readiness")

ready_for_review = True  # Sample value

if ready_for_review:
    st.success("Investigation report is ready for human review.")
else:
    st.warning("Investigation report is not ready for review.")


# -----------------------------------
# 6. EVIDENCE AND VERIFICATION
# -----------------------------------

st.header("3. Evidence and Verification")

evidence_tab1, evidence_tab2 = st.tabs(
    ["Log Evidence", "System Observations"]
)

with evidence_tab1:

    st.text_area(
        "Application Logs",
        value=(
            "ERROR: Application response timeout\n"
            "WARNING: High response latency"
        ),
        height=120,
        disabled=True
    )

    st.success("Log evidence collected")

with evidence_tab2:

    st.text_area(
        "System Observations",
        value=(
            "CPU Usage: 85%\n"
            "Memory Usage: 72%\n"
            "Server Status: Running"
        ),
        height=120,
        disabled=True
    )

    st.warning("Root cause verification is pending")

st.subheader("Verification Status")

vcol1, vcol2, vcol3 = st.columns(3)

with vcol1:
    st.success("Application Logs: Verified")

with vcol2:
    st.success("System Metrics: Collected")

with vcol3:
    st.warning("Root Cause: Unconfirmed")

st.divider()



# -----------------------------------
# 7. HUMAN APPROVAL SECTION
# -----------------------------------

st.header("4. Human Approval")

if "active_report" in st.session_state:

    report = st.session_state.active_report
    report_id = report[0]

    st.write("Review the investigation report before making a decision.")

    reviewer_feedback = st.text_area(
        "Reviewer Feedback",
        placeholder="Enter your comments or suggestions here..."
    )

    current_decision = report[11]

    st.write(f"**Current Decision:** {current_decision}")

    approve_col, reject_col = st.columns(2)

    with approve_col:

        if st.button("✅ Approve Investigation", use_container_width=True):

            save_approval(
                report_id,
                "Approved",
                reviewer_feedback
            )

            st.success("Investigation approved and saved!")

            st.rerun()

    with reject_col:

        if st.button("❌ Reject Investigation", use_container_width=True):

            save_approval(
                report_id,
                "Rejected",
                reviewer_feedback
            )

            st.warning("Investigation rejected and saved!")

            st.rerun()

else:

    st.info("Select an investigation report before approving or rejecting it.")



# -----------------------------------
# 8. GITHUB ISSUE STATUS
# -----------------------------------

st.header("5. GitHub Issue Status")

if "active_report" in st.session_state:

    report = st.session_state.active_report
    approval_status = report[11]

    if approval_status == "Approved":

        st.success(
            "Investigation approved by human reviewer."
        )

        st.info(
            "Ready for future GitHub integration. "
            "No GitHub issue has been created yet."
        )

    elif approval_status == "Rejected":

        st.error(
            "Investigation rejected. "
            "GitHub issue has not been created."
        )

    else:

        st.warning(
            "GitHub issue status: Not Created. "
            "Waiting for human approval."
        )

else:

    st.info("Select an investigation report first.")


# -----------------------------------
# 9. INVESTIGATION HISTORY
# -----------------------------------

st.header("6. Investigation History")

st.write("Timeline of incident investigation activities.")

if "active_report" in st.session_state:

    report = st.session_state.active_report
    report_id = report[0]

    history = fetch_investigation_history(report_id)

    if history:

        history_data = [
            {
                "Time": item[2],
                "Activity": item[0],
                "Status": item[1]
            }
            for item in history
        ]

        st.dataframe(
            history_data,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No investigation history available.")

else:

    st.info("Select an investigation report to view its history.")

# -----------------------------------
# 10. FOOTER
# -----------------------------------

st.divider()

st.caption("Mini AI-SRE Project | Frontend Mock-up | Member 3")

st.caption(
    "Note: This interface uses sample data. "
    "Approval, rejection and history are simulated locally. "
    "No actual GitHub issue or system action is performed."
)
