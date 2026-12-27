
from github_mcp import search_github_issues
from pydantic import BaseModel
from typing import List, Literal
import json
from investigation_schema import InvestigationReport, GitHubEvidence
from log_reader import read_error_logs

from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langchain_groq import ChatGroq
from dotenv import load_dotenv

class IncidentAnalysis(BaseModel):

    severity: Literal["Low", "Medium", "High", "Critical"]

    problem_summary: str

    possible_root_causes: List[str]

    recommended_actions: List[str]

    evidence_needed: List[str]



class EvidenceVerification(BaseModel):

    verification_status: Literal[
        "Verified",
        "Partially Verified",
        "Insufficient Evidence"
    ]

    confirmed_findings: List[str]

    unverified_hypotheses: List[str]

    missing_evidence: List[str]

    ready_for_review: bool


# Load environment variables
load_dotenv()

# Initialize Groq LLM
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)

structured_llm = llm.with_structured_output(
    IncidentAnalysis,
    method="json_schema"
)

verification_llm = llm.with_structured_output(
    EvidenceVerification,
    method="json_schema"
)


# Define shared state
class IncidentState(TypedDict):
    incident: str
    analysis: str
    status: str
    github_results: str
    verification: str
    approval_status: str
    investigation_report: str
    ready_for_review: bool
    log_evidence: str


# Node 1: Receive incident
def receive_incident(state: IncidentState):

    print("\nNode 1: Receiving incident...")
    print("Incident:", state["incident"])

    return {}


# Conditional function
def check_incident(state: IncidentState):

    incident = state["incident"].lower()

    error_keywords = [
        "error",
        "failed",
        "exception",
        "http 500",
        "timeout",
        "crash",
        "unavailable"
    ]

    if any(keyword in incident for keyword in error_keywords):
        return "investigate"

    return "skip"


# Node 2: Analyze incident using Groq
def analyze_incident(state: IncidentState):

    print("\nNode 2: Analyzing incident using Groq AI...")

    prompt = f"""
    You are an experienced Site Reliability Engineer.

    Analyze the following production incident.

    Incident:
    {state["incident"]}

    Provide:
    1. Severity
    2. Problem summary
    3. Possible root causes
    4. Recommended actions
    5. Evidence needed to confirm the root cause

    Important:
    - Do not invent logs or metrics.
    - Treat root causes as possibilities, not confirmed facts.
    - Give practical troubleshooting recommendations.
    """

    analysis = structured_llm.invoke(prompt)

    print("\nGroq Structured Analysis:")
    print(analysis.model_dump_json(indent=2))

    return {
        "analysis": analysis.model_dump_json(indent=2),
        "status": "Investigation Required"
    }



# Node 3: Search GitHub for historical incidents
def github_investigation(state: IncidentState):

    print("\nNode 3: Searching GitHub for similar incidents...")

    import asyncio

    github_results = asyncio.run(
        search_github_issues(state["incident"])
    )

    print("\nGitHub MCP Results:")
    print(github_results)

    return {
        "github_results": str(github_results)
    }


# Node 4: Combine AI analysis with GitHub findings
def synthesize_investigation(state: IncidentState):

    print("\nNode 4: Synthesizing investigation results...")

    prompt = f"""
    You are an experienced Site Reliability Engineer.

    Review the production incident using the information below.

    ORIGINAL INCIDENT:
    {state["incident"]}

    INITIAL GROQ ANALYSIS:
    {state["analysis"]}

    HISTORICAL GITHUB ISSUES:
    {state["github_results"]}

    Instructions:
    1. Refine the initial incident analysis.
    2. Consider relevant historical GitHub issues.
    3. Do not treat historical issues as proof of the current root cause.
    4. Do not invent logs, metrics, or GitHub findings.
    5. If no relevant GitHub issues were found, clearly state that
       historical evidence was unavailable.
    6. Keep root causes as hypotheses until verified.
    7. Provide practical recommended actions and evidence needed.

    Return the result using the IncidentAnalysis structure.
    """

    final_analysis = structured_llm.invoke(prompt)

    print("\nFinal Synthesized Analysis:")
    print(final_analysis.model_dump_json(indent=2))

    return {
        "analysis": final_analysis.model_dump_json(indent=2),
        "status": "Investigation Synthesized"
    }




# Node 6: Verify investigation evidence
def verify_evidence(state: IncidentState):

    print("\nNode 6: Verifying investigation evidence...")

    prompt = f"""
    You are an evidence verification specialist in an SRE team.

    Review the incident and investigation results.

    ORIGINAL APPLICATION LOG EVIDENCE:
    {state.get("log_evidence", "No application logs available")}


    ORIGINAL INCIDENT:
    {state["incident"]}

    INVESTIGATION ANALYSIS:
    {state["analysis"]}

    GITHUB HISTORICAL RESULTS:
    {state["github_results"]}

    Verification rules:
    1. Only mark findings as confirmed if directly supported
       by the provided incident information.
    2. AI-generated root causes are hypotheses, not proof.
    3. Historical GitHub issues are references, not proof
       of the current incident's root cause.
    4. Never invent logs, metrics, traces, or other evidence.
    5. Identify what evidence is still missing.
    6. Set ready_for_review to True when the investigation
       report is prepared for human review.
    7. This does NOT mean the incident is verified.
    8. Use original application logs as direct evidence
       when supporting a finding.
    9. Do not assume that missing metrics or traces
       exist in the provided logs.

    Return the result using the EvidenceVerification structure.
    """

    verification = verification_llm.invoke(prompt)

    print("\nEvidence Verification Result:")
    print(verification.model_dump_json(indent=2))

    # Convert analysis JSON into a Python dictionary
    analysis_data = json.loads(state["analysis"])

    # Create the shared investigation report
    report = InvestigationReport(
        incident=state["incident"],
        severity=analysis_data["severity"],
        problem_summary=analysis_data["problem_summary"],
        possible_root_causes=analysis_data["possible_root_causes"],
        recommended_actions=analysis_data["recommended_actions"],
        github_evidence=[],
        confirmed_findings=verification.confirmed_findings,
        unverified_hypotheses=verification.unverified_hypotheses,
        missing_evidence=verification.missing_evidence,
        verification_status=verification.verification_status,
        ready_for_review=verification.ready_for_review,
        approval_status="Pending"
    )

    print("\n========== FINAL INVESTIGATION REPORT ==========")
    print(report.model_dump_json(indent=2))

    return {
        "verification": verification.model_dump_json(indent=2),
        "investigation_report": report.model_dump_json(indent=2),
        "ready_for_review": verification.ready_for_review,
        "approval_status": "Pending"
    }




# Node 5: Skip investigation
def skip_investigation(state: IncidentState):

    print("\nNode 5: No investigation required.")

    return {
        "analysis": "No significant error keywords detected.",
        "status": "Normal"
    }


# Create workflow
workflow = StateGraph(IncidentState)


# Register nodes
workflow.add_node("receive_incident", receive_incident)
workflow.add_node("analyze_incident", analyze_incident)
workflow.add_node("github_investigation", github_investigation)
workflow.add_node("synthesize_investigation",synthesize_investigation)
workflow.add_node("verify_evidence", verify_evidence)
workflow.add_node("skip_investigation", skip_investigation)


# Connect START to first node
workflow.add_edge(START, "receive_incident")


# Conditional routing
workflow.add_conditional_edges(
    "receive_incident",
    check_incident,
    {
        "investigate": "analyze_incident",
        "skip": "skip_investigation"
    }
)


# Connect nodes to END
workflow.add_edge("analyze_incident", "github_investigation")
workflow.add_edge("github_investigation","synthesize_investigation")
workflow.add_edge("synthesize_investigation", "verify_evidence")
workflow.add_edge("verify_evidence", END)

workflow.add_edge("skip_investigation", END)


# Compile workflow
app = workflow.compile()


# Read actual application error logs
print("\n========== READING APPLICATION LOGS ==========")

error_logs = read_error_logs()

print("Total errors found:", len(error_logs))


# Investigate each detected error
for index, log in enumerate(error_logs, start=1):

    print(f"\n========== INCIDENT {index} ==========")

    incident_description = f"""
    Application error detected.

    Timestamp: {log.get("timestamp")}
    Endpoint: {log.get("endpoint")}
    Message: {log.get("message")}
    Error Type: {log.get("error_type")}
    HTTP Status: {log.get("status_code")}
    File: {log.get("file")}
    Line: {log.get("line")}
    Traceback: {log.get("traceback")}
    """

    initial_state = {
        "incident": incident_description,
        "analysis": "",
        "status": "Pending",
        "github_results": "",
        "verification": "",
        "approval_status": "Pending",
        "investigation_report": "",
        "ready_for_review": False,
        "log_evidence": json.dumps(log, indent=2)
    }

    result = app.invoke(initial_state)

    print("\nFinal Investigation Result:")
    print(result)