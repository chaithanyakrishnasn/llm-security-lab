import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List


LOG_PATH = Path("logs/results.json")


def log_result(data: Dict[str, Any]) -> None:
    """Append a simulation result to the JSON log file."""
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)

    existing_logs: List[Dict[str, Any]] = []
    if LOG_PATH.exists():
        try:
            existing_logs = json.loads(LOG_PATH.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            existing_logs = []

    log_entry = dict(data)
    log_entry.setdefault("run_id", "unknown-run")
    log_entry.setdefault("difficulty", "unknown")
    log_entry.setdefault("defense_strategy", "unknown")
    log_entry["timestamp"] = datetime.now(timezone.utc).isoformat()
    existing_logs.append(log_entry)

    LOG_PATH.write_text(json.dumps(existing_logs, indent=2), encoding="utf-8")
