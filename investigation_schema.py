
from pydantic import BaseModel
from typing import List, Literal


class GitHubEvidence(BaseModel):
    issue_number: int
    title: str
    url: str
    state: str


class InvestigationReport(BaseModel):
    incident: str

    severity: Literal[
        "Low", "Medium", "High", "Critical"
    ]

    problem_summary: str

    possible_root_causes: List[str]

    recommended_actions: List[str]

    github_evidence: List[GitHubEvidence]

    confirmed_findings: List[str]

    unverified_hypotheses: List[str]

    missing_evidence: List[str]

    verification_status: Literal[
        "Verified",
        "Partially Verified",
        "Insufficient Evidence"
    ]

    ready_for_review: bool

    approval_status: Literal[
        "Pending",
        "Approved",
        "Rejected"
    ] = "Pending"

    reviewer_feedback: str = ""
