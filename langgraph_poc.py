
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langchain_groq import ChatGroq
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Groq LLM
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)


# Define shared state
class IncidentState(TypedDict):
    incident: str
    analysis: str
    status: str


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

    Analyze the following production incident:

    Incident: {state["incident"]}

    Provide your response in the following format:

    1. Problem Summary
    2. Possible Root Cause
    3. Severity (Low, Medium, High, Critical)
    4. Recommended Troubleshooting Steps
    5. Suggested Resolution

    Give practical and technically accurate suggestions.
    Do not claim that you have verified a root cause.
    Clearly distinguish possible causes from confirmed facts.
    """

    response = llm.invoke(prompt)

    analysis = response.content

    print("\nGroq Analysis:")
    print(analysis)

    return {
        "analysis": analysis,
        "status": "Investigation Required"
    }


# Node 3: Skip investigation
def skip_investigation(state: IncidentState):

    print("\nNode 3: No investigation required.")

    return {
        "analysis": "No significant error keywords detected.",
        "status": "Normal"
    }


# Create workflow
workflow = StateGraph(IncidentState)


# Register nodes
workflow.add_node("receive_incident", receive_incident)
workflow.add_node("analyze_incident", analyze_incident)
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
workflow.add_edge("analyze_incident", END)
workflow.add_edge("skip_investigation", END)


# Compile workflow
app = workflow.compile()


# Test Case 1
print("\n========== TEST CASE 1 ==========")

incident_1 = {
    "incident": "Payment API returned HTTP 500 error.",
    "analysis": "",
    "status": "Pending"
}

result_1 = app.invoke(incident_1)

print("\nFinal Result:")
print(result_1)


# Test Case 2
print("\n========== TEST CASE 2 ==========")

incident_2 = {
    "incident": "Payment API is working normally.",
    "analysis": "",
    "status": "Pending"
}

result_2 = app.invoke(incident_2)

print("\nFinal Result:")
print(result_2)
