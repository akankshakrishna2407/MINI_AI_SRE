import json
import logging
import traceback
from datetime import datetime, timezone
from pathlib import Path

# Always save logs inside MINI_AI_SRE/logs/, no matter where you run Python from
BASE_DIR = Path(__file__).resolve().parent.parent
LOG_DIR = BASE_DIR / "logs"
LOG_FILE = LOG_DIR / "app.jsonl"


class JsonFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        log_entry = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "level": record.levelname,
            "endpoint": getattr(record, "endpoint", None),
            "message": record.getMessage(),
            "file": None,
            "line": None,
            "traceback": None,
            "status_code": getattr(record, "status_code", None),
            "error_type": getattr(record, "error_type", None),
        }

        if record.exc_info:
            exc_type, _, exc_tb = record.exc_info
            if exc_type is not None:
                log_entry["error_type"] = exc_type.__name__
                if exc_tb is not None:
                    frames = traceback.extract_tb(exc_tb)
                    if frames:
                        last_frame = frames[-1]
                        log_entry["file"] = last_frame.filename
                        log_entry["line"] = last_frame.lineno
                log_entry["traceback"] = self.formatException(record.exc_info)

        return json.dumps(log_entry)


def get_logger(name: str = "mini_ai_sre") -> logging.Logger:
    LOG_DIR.mkdir(exist_ok=True)

    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
        handler.setFormatter(JsonFormatter())
        logger.addHandler(handler)
        logger.propagate = False

    return logger


if __name__ == "__main__":
    logger = get_logger()
    logger.info("Server started", extra={"endpoint": "/health"})

    try:
        5 / 0
    except ZeroDivisionError as err:
        logger.error(
            str(err),
            exc_info=True,
            extra={"endpoint": "/divide/5/0"},
        )