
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
            reviewer_feedback TEXT DEFAULT '',
            created_at TEXT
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

def add_created_at_column():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("PRAGMA table_info(investigation_reports)")
    columns = [column[1] for column in cursor.fetchall()]

    if "created_at" not in columns:
        cursor.execute("""
            ALTER TABLE investigation_reports
            ADD COLUMN created_at TEXT
        """)

        connection.commit()
        print("created_at column added successfully!")

    else:
        print("created_at column already exists!")

    connection.close()
def fetch_investigation_reports(incident, start_date, end_date):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM investigation_reports
        WHERE incident = ?
        AND created_at >= ?
        AND created_at <= ?
        ORDER BY created_at DESC
    """, (
        incident,
        f"{start_date} 00:00:00",
        f"{end_date} 23:59:59"
    ))

    reports = cursor.fetchall()

    connection.close()

    return reports

from datetime import datetime


def save_approval(report_id, decision, reviewer_feedback):

    connection = get_connection()
    cursor = connection.cursor()

    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    try:
        # Check whether the report is ready for review
        cursor.execute("""
            SELECT ready_for_review
            FROM investigation_reports
            WHERE report_id = ?
        """, (report_id,))

        result = cursor.fetchone()

        if result is None:
            raise ValueError("Investigation report not found.")

        if result[0] != 1:
            raise ValueError("Report is not ready for human approval.")

        # Update the main investigation report
        cursor.execute("""
            UPDATE investigation_reports
            SET approval_status = ?,
                reviewer_feedback = ?
            WHERE report_id = ?
        """, (decision, reviewer_feedback, report_id))

        # Store the approval decision
        cursor.execute("""
            INSERT INTO approval_records
            (report_id, decision, reviewer_feedback, decided_at)
            VALUES (?, ?, ?, ?)
        """, (report_id, decision, reviewer_feedback, current_time))

        # Store the activity in investigation history
        cursor.execute("""
            INSERT INTO investigation_history
            (report_id, activity, status, updated_at)
            VALUES (?, ?, ?, ?)
        """, (
            report_id,
            f"Investigation {decision.lower()} by reviewer",
            decision,
            current_time
        ))

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()

 
def fetch_investigation_history(report_id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT activity, status, updated_at
        FROM investigation_history
        WHERE report_id = ?
        ORDER BY updated_at DESC
    """, (report_id,))

    history = cursor.fetchall()

    connection.close()

    return history
       

if __name__ == "__main__":

    create_investigation_reports_table()
    create_github_evidence_table()
    create_approval_records_table()
    create_investigation_history_table()
    add_created_at_column()