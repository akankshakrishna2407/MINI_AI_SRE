
from db import get_connection

connection = get_connection()
cursor = connection.cursor()

cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
    AND name NOT LIKE 'sqlite_%'
""")

tables = cursor.fetchall()

print("\nTables available in Mini AI-SRE database:\n")

for table in tables:
    print("✔", table[0])
print("\nForeign key relationships:\n")

for table_name in [
    "github_evidence",
    "approval_records",
    "investigation_history"
]:
    cursor.execute(
        f"PRAGMA foreign_key_list({table_name})"
    )

    print(f"{table_name}:")
    for relationship in cursor.fetchall():
        print(relationship)
connection.close()
