"""Print counts by outcome code from JSONL run logs."""

import json
from collections import Counter
from pathlib import Path


def main() -> None:
    runs_directory = Path(__file__).resolve().parents[1] / "runs"
    counts: Counter[str] = Counter()

    for log_path in sorted(runs_directory.rglob("*.jsonl")):
        with log_path.open(encoding="utf-8") as log_file:
            for line_number, line in enumerate(log_file, start=1):
                if not line.strip():
                    continue
                try:
                    record = json.loads(line)
                except json.JSONDecodeError as error:
                    raise ValueError(
                        f"{log_path}:{line_number}: invalid JSON: {error}"
                    ) from error
                if not isinstance(record, dict) or not isinstance(
                    record.get("outcome_code"), str
                ):
                    raise ValueError(
                        f"{log_path}:{line_number}: expected an object with "
                        "a string 'outcome_code' field"
                    )
                counts[record["outcome_code"]] += 1

    if not counts:
        print("No run outcomes found.")
        return
    for outcome_code, count in sorted(counts.items()):
        print(f"{outcome_code}: {count}")


if __name__ == "__main__":
    main()
