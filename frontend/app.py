
import streamlit as st
from datetime import datetime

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
# 5. INVESTIGATION REPORT
# -----------------------------------

st.header("2. Investigation Report")

st.subheader("Incident Summary")

st.write(
    "The application is experiencing increased response time "
    "and unexpected delays."
)

st.subheader("Possible Root Cause")

st.warning(
    "Possible cause: High database query latency or "
    "increased server resource utilization. "
    "The root cause is not yet confirmed."
)

st.subheader("Investigation Findings")

findings_col1, findings_col2 = st.columns(2)

with findings_col1:
    st.info("Finding 1: Application response time is higher than expected.")

    st.info("Finding 2: CPU utilization is approximately 85%.")

with findings_col2:
    st.info("Finding 3: Memory utilization is approximately 72%.")

    st.info("Finding 4: Database latency needs further investigation.")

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

st.write(
    "Review the investigation report and decide "
    "whether to approve or reject the recommendation."
)

st.write(f"**Current Decision:** {st.session_state.decision}")

approve_col, reject_col = st.columns(2)

with approve_col:

    if st.button("✅ Approve Investigation", use_container_width=True):

        if st.session_state.decision != "Approved":

            st.session_state.decision = "Approved"

            st.session_state.history.append({
                "Time": datetime.now().strftime("%d %b %Y %H:%M"),
                "Activity": "Investigation approved by reviewer",
                "Status": "Approved"
            })

        st.rerun()

with reject_col:

    if st.button("❌ Reject Investigation", use_container_width=True):

        if st.session_state.decision != "Rejected":

            st.session_state.decision = "Rejected"

            st.session_state.history.append({
                "Time": datetime.now().strftime("%d %b %Y %H:%M"),
                "Activity": "Investigation rejected by reviewer",
                "Status": "Rejected"
            })

        st.rerun()


if st.session_state.decision == "Approved":

    st.success("Investigation approved by human reviewer.")

elif st.session_state.decision == "Rejected":

    st.error("Investigation rejected. No action will be executed.")

else:

    st.info("Waiting for human approval.")


st.divider()


# -----------------------------------
# 8. GITHUB ISSUE STATUS
# -----------------------------------

st.header("5. GitHub Issue Status")

if st.session_state.decision == "Approved":

    st.info(
        "Investigation approved. Ready for future GitHub integration. "
        "No GitHub issue has been created in this mock-up."
    )

elif st.session_state.decision == "Rejected":

    st.error(
        "Investigation rejected. GitHub issue has not been created."
    )

else:

    st.warning(
        "GitHub issue status: Not Created. "
        "Waiting for human approval."
    )


st.divider()


# -----------------------------------
# 9. INVESTIGATION HISTORY
# -----------------------------------

st.header("6. Investigation History")

st.write("Timeline of incident investigation activities.")

st.dataframe(
    st.session_state.history,
    use_container_width=True,
    hide_index=True
)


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
