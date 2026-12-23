
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Mini AI-SRE Dashboard",
    page_icon="🛡️",
    layout="wide"
)

# Project title
st.title("🛡️ Mini AI-SRE Dashboard")
st.write("AI-powered Site Reliability Engineering and Incident Investigation")

st.divider()

# Incident overview
st.header("Incident Investigation")

st.info("This is a demonstration dashboard using sample placeholder data.")

# Incident details
st.subheader("1. Incident Details")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Incident ID", "INC-001")

with col2:
    st.metric("Severity", "High")

with col3:
    st.metric("Status", "Under Investigation")

st.write("**Incident Title:** Application Server Response Failure")

st.write(
    "**Description:** The application server is experiencing "
    "unexpected response delays. This is sample incident information."
)

st.divider()

# Investigation findings
st.subheader("2. Investigation Findings")

st.write("Sample findings from the investigation:")

st.warning("Finding 1: Application response time is higher than expected.")

st.info("Finding 2: Further investigation is required to identify the root cause.")

st.success("Finding 3: Investigation record has been created successfully.")

st.divider()

# Evidence section
st.subheader("3. Evidence")

st.write("Sample evidence collected during investigation:")

evidence_col1, evidence_col2 = st.columns(2)

with evidence_col1:
    st.text_area(
        "Log Evidence",
        value="ERROR: Application response timeout\nWARNING: High response latency",
        height=120,
        disabled=True
    )

with evidence_col2:
    st.text_area(
        "System Observations",
        value="CPU Usage: 85%\nMemory Usage: 72%\nServer Status: Running",
        height=120,
        disabled=True
    )

st.divider()

# Action area
st.subheader("4. Investigation Actions")

if st.button("Mark Investigation as Reviewed"):
    st.success("Sample investigation marked as reviewed.")

if st.button("Refresh Mock-up"):
    st.info("Mock-up refreshed. No real data was changed.")

# Footer
st.divider()
st.caption("Mini AI-SRE Project | Frontend Mock-up | Member 3")
st.caption("Note: This interface uses placeholder data only.")
