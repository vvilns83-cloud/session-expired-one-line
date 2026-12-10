"""Write one funny, painful session-expired line to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Your session has expired. Please log in again — "
    "we saved this notice, just not your work."
)

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(LINE + "\n", encoding="utf-8")
