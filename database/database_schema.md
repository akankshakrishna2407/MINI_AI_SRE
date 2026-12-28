
# Mini AI-SRE – Database Schema Design

## 1. Objective

The purpose of this database is to store AI-generated investigation reports, GitHub evidence, human approval decisions, and investigation history.

The database will use SQLite.

The database design follows the team's agreed Pydantic models:
- InvestigationReport
- GitHubEvidence

These models will remain unchanged.

## 2. Database Tables

### Table 1: investigation_reports

Stores the main AI-generated investigation report.

| Column | Data Type | Description |
|---|---|---|
| report_id | INTEGER PRIMARY KEY | Unique report ID |
| incident | TEXT | Incident description or identifier as provided by the model |
| severity | TEXT | Low, Medium, High, Critical |
| problem_summary | TEXT | Summary of the incident |
| possible_root_causes | TEXT | List stored as JSON |
| recommended_actions | TEXT | List stored as JSON |
| confirmed_findings | TEXT | List stored as JSON |
| unverified_hypotheses | TEXT | List stored as JSON |
| missing_evidence | TEXT | List stored as JSON |
| verification_status | TEXT | Verified, Partially Verified, Insufficient Evidence |
| ready_for_review | BOOLEAN | Whether the report is ready for review |
| approval_status | TEXT | Pending, Approved, Rejected |
| reviewer_feedback | TEXT | Feedback from the reviewer |

### Table 2: github_evidence

Stores GitHub evidence associated with an investigation report.

| Column | Data Type | Description |
|---|---|---|
| evidence_id | INTEGER PRIMARY KEY | Unique evidence ID |
| report_id | INTEGER | Related investigation report |
| issue_number | INTEGER | GitHub issue number |
| title | TEXT | Issue title |
| url | TEXT | GitHub issue URL |
| state | TEXT | Issue state |

### Table 3: approval_records

Stores human review and approval decisions.

| Column | Data Type | Description |
|---|---|---|
| approval_id | INTEGER PRIMARY KEY | Unique approval ID |
| report_id | INTEGER | Related investigation report |
| decision | TEXT | Approved or Rejected |
| reviewer_feedback | TEXT | Reviewer's comments |
| decided_at | TEXT | Date and time of decision |

### Table 4: investigation_history

Stores the timeline of investigation activities.

| Column | Data Type | Description |
|---|---|---|
| history_id | INTEGER PRIMARY KEY | Unique history ID |
| report_id | INTEGER | Related investigation report |
| activity | TEXT | Description of the activity |
| status | TEXT | Activity status |
| updated_at | TEXT | Date and time of activity |

## 3. Relationships

- One investigation report can have multiple GitHub evidence records.
- One investigation report can have multiple approval records.
- One investigation report can have multiple history records.
- Related records use report_id as a foreign key.

## 4. Data Storage Decisions

- Lists from the Pydantic model will be stored as JSON text in SQLite.
- Boolean values will be stored as INTEGER (0 or 1).
- Dates and timestamps will be stored as TEXT.
- Foreign keys will connect related records.

