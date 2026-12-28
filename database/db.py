
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "database" / "mini_ai_sre.db"


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


# TABLE 1: Investigation Reports
def create_investigation_reports_table():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS investigation_reports (
            report_id INTEGER PRIMARY KEY AUTOINCREMENT,
            incident TEXT NOT NULL,
            severity TEXT NOT NULL,
            problem_summary TEXT,
            possible_root_causes TEXT,
            recommended_actions TEXT,
            confirmed_findings TEXT,
            unverified_hypotheses TEXT,
            missing_evidence TEXT,
            verification_status TEXT,
            ready_for_review INTEGER,
            approval_status TEXT DEFAULT 'Pending',
            reviewer_feedback TEXT DEFAULT ''
        )
    """)

    connection.commit()
    connection.close()

    print("Investigation reports table created successfully!")


# TABLE 2: GitHub Evidence
def create_github_evidence_table():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS github_evidence (
            evidence_id INTEGER PRIMARY KEY AUTOINCREMENT,
            report_id INTEGER NOT NULL,
            issue_number INTEGER NOT NULL,
            title TEXT,
            url TEXT,
            state TEXT,

            FOREIGN KEY (report_id)
            REFERENCES investigation_reports(report_id)
            ON DELETE CASCADE
        )
    """)

    connection.commit()
    connection.close()

    print("GitHub evidence table created successfully!")


# TABLE 3: Approval Records
def create_approval_records_table():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS approval_records (
            approval_id INTEGER PRIMARY KEY AUTOINCREMENT,
            report_id INTEGER NOT NULL,
            decision TEXT NOT NULL,
            reviewer_feedback TEXT DEFAULT '',
            decided_at TEXT,

            FOREIGN KEY (report_id)
            REFERENCES investigation_reports(report_id)
            ON DELETE CASCADE
        )
    """)

    connection.commit()
    connection.close()

    print("Approval records table created successfully!")

# TABLE 4: Investigation History
def create_investigation_history_table():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS investigation_history (
            history_id INTEGER PRIMARY KEY AUTOINCREMENT,
            report_id INTEGER NOT NULL,
            activity TEXT NOT NULL,
            status TEXT,
            updated_at TEXT,

            FOREIGN KEY (report_id)
            REFERENCES investigation_reports(report_id)
            ON DELETE CASCADE
        )
    """)

    connection.commit()
    connection.close()

    print("Investigation history table created successfully!")



if __name__ == "__main__":

    create_investigation_reports_table()
    create_github_evidence_table()
    create_approval_records_table()
    create_investigation_history_table()