import json
from db import get_connection


def insert_sample_reports():

    connection = get_connection()
    cursor = connection.cursor()

    sample_reports = [
        (
            "INC-001",
            "High",
            "Application server response failure",
            ["High server load", "Memory exhaustion"],
            ["Restart application service", "Monitor memory usage"],
            ["Server response time increased"],
            ["Memory exhaustion"],
            ["Memory usage metrics"],
            "Partially Verified",
            1,
            "Pending",
            "",
            "2026-12-25 10:30:00"
        ),
        (
            "INC-002",
            "Critical",
            "Database connection failure",
            ["Database connection pool exhausted"],
            ["Check database connections"],
            ["Database connection errors detected"],
            ["Connection pool exhaustion"],
            ["Database logs"],
            "Verified",
            1,
            "Pending",
            "",
            "2026-12-27 12:00:00"
        ),
        (
            "INC-001",
            "Medium",
            "Intermittent application timeout",
            ["Network latency"],
            ["Investigate network latency"],
            ["Intermittent timeout detected"],
            ["Network congestion"],
            ["Network monitoring logs"],
            "Partially Verified",
            1,
            "Pending",
            "",
            "2026-12-29 15:45:00"
        )
    ]

    for report in sample_reports:

        cursor.execute("""
            SELECT report_id
            FROM investigation_reports
            WHERE incident = ? AND created_at = ?
        """, (report[0], report[12]))

        existing_report = cursor.fetchone()

        if existing_report:
            print(f"Sample report already exists: {report[0]}")
            continue

        cursor.execute("""
            INSERT INTO investigation_reports (
                incident,
                severity,
                problem_summary,
                possible_root_causes,
                recommended_actions,
                confirmed_findings,
                unverified_hypotheses,
                missing_evidence,
                verification_status,
                ready_for_review,
                approval_status,
                reviewer_feedback,
                created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            report[0],
            report[1],
            report[2],
            json.dumps(report[3]),
            json.dumps(report[4]),
            json.dumps(report[5]),
            json.dumps(report[6]),
            json.dumps(report[7]),
            report[8],
            report[9],
            report[10],
            report[11],
            report[12]
        ))

        print(f"Inserted sample report: {report[0]}")

    connection.commit()
    connection.close()

    print("\nSample data insertion completed!")


if __name__ == "__main__":
    insert_sample_reports()