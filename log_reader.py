import json
from pathlib import Path
LOG_FILE = Path(__file__).parent / "logs" / "app.jsonl"
def read_error_logs(file_path=LOG_FILE):
    error_logs = []
    if not file_path.exists():
        print("Log file not found:", file_path)
        return error_logs
    with open(file_path, "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            if not line.strip():
                continue
            try:
                log = json.loads(line)
                level = log.get("level", "").upper()
                status_code = log.get("status_code")
                if level == "ERROR" or (
                    isinstance(status_code, int) and status_code >= 500
                ):
                    error_logs.append(log)
            except json.JSONDecodeError as error:
                raise ValueError(
                    f"Invalid JSON at line {line_number}: {error}"
                )
    return error_logs
if __name__ == "__main__":

    errors = read_error_logs()
    print("\nTotal errors found:", len(errors))
    for error in errors:
        print("\nEndpoint:", error.get("endpoint"))
        print("Message:", error.get("message"))
        print("Error Type:", error.get("error_type"))
        print("File:", error.get("file"))
        print("Line:", error.get("line"))
