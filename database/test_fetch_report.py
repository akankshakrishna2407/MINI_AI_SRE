from db import fetch_investigation_reports

reports = fetch_investigation_reports(
    "INC-001",
    "2026-12-25",
    "2026-12-28"
)

print("\nMatching Investigation Reports:")

if reports:
    for report in reports:
        print("\nReport ID:", report[0])
        print("Incident:", report[1])
        print("Severity:", report[2])
        print("Summary:", report[3])
        print("Created At:", report[13])
else:
    print("No matching reports found.")