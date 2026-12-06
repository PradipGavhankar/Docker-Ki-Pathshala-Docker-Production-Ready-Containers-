import csv
import json
import os
import tempfile
from collections import Counter
from pathlib import Path


INPUT_DIR = Path(os.environ.get("INPUT_DIR", "/input"))
OUTPUT_FILE = Path(os.environ.get("OUTPUT_FILE", "/output/report.json"))
REQUIRED_COLUMNS = {"id", "status"}


def main():
    files = sorted(INPUT_DIR.glob("*.csv"))
    if not files:
        raise SystemExit(f"No CSV input files found in {INPUT_DIR}")

    total_rows = 0
    status_counts = Counter()
    for path in files:
        with path.open(newline="", encoding="utf-8") as source:
            reader = csv.DictReader(source)
            if not reader.fieldnames or not REQUIRED_COLUMNS.issubset(reader.fieldnames):
                raise SystemExit(f"{path.name} must contain id and status columns")
            for row in reader:
                if not row["id"].strip() or not row["status"].strip():
                    raise SystemExit(f"{path.name} contains an empty id or status")
                total_rows += 1
                status_counts[row["status"]] += 1

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    report = {
        "files_processed": len(files),
        "rows_processed": total_rows,
        "rows_by_status": dict(sorted(status_counts.items())),
    }
    write_atomically(report)
    print(json.dumps({"event": "batch-complete", **report}, sort_keys=True), flush=True)


def write_atomically(report):
    with tempfile.NamedTemporaryFile(
        mode="w",
        encoding="utf-8",
        dir=OUTPUT_FILE.parent,
        prefix=".report-",
        delete=False,
    ) as temporary:
        temporary_path = Path(temporary.name)
        json.dump(report, temporary, sort_keys=True)
        temporary.write("\n")
        temporary.flush()
        os.fsync(temporary.fileno())
    temporary_path.replace(OUTPUT_FILE)


if __name__ == "__main__":
    main()
