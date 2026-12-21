
from typing import TypedDict
from langgraph.graph import StateGraph, START, END


# Define the shared state
class IncidentState(TypedDict):
    incident: str
    analysis: str
    status: str


# Node 1: Receive incident
def receive_incident(state: IncidentState):
    print("\nNode 1: Receiving incident...")
    print("Incident:", state["incident"])

    return {}


# Conditional function: Decide whether to investigate
def check_incident(state: IncidentState):

    incident = state["incident"].lower()

    error_keywords = ["error", "failed", "exception", "http 500"]

    if any(keyword in incident for keyword in error_keywords):
        return "investigate"

    return "skip"


# Node 2: Analyze incident
def analyze_incident(state: IncidentState):

    print("\nNode 2: Analyzing incident...")

    analysis = (
        "An application error was detected. "
        "Further investigation is required for: "
        + state["incident"]
    )

    return {
        "analysis": analysis,
        "status": "Investigation Required"
    }


# Create workflow
workflow = StateGraph(IncidentState)


# Register nodes
workflow.add_node("receive_incident", receive_incident)
workflow.add_node("analyze_incident", analyze_incident)


# Connect START to first node
workflow.add_edge(START, "receive_incident")


# Add conditional routing
workflow.add_conditional_edges(
    "receive_incident",
    check_incident,
    {
        "investigate": "analyze_incident",
        "skip": END
    }
)


# Connect analysis to END
workflow.add_edge("analyze_incident", END)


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

print("\nFinal Result:", result_1)


# Test Case 2
print("\n========== TEST CASE 2 ==========")

incident_2 = {
    "incident": "Payment API is working normally.",
    "analysis": "",
    "status": "Pending"
}

result_2 = app.invoke(incident_2)

print("\nFinal Result:", result_2)
