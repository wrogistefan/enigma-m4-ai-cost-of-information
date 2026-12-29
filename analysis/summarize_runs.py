"""Summarize one planned-run-per-record JSONL file set as a Markdown table."""

import argparse
import json
from collections import Counter
from pathlib import Path


SUCCESS_CODES = ("S0", "S1", "S2", "S3")
NA_CODES = ("NA-POLICY", "NA-QUOTA", "NA-INFRA", "NA-TIMEOUT-ENV")
RUN_STATUSES = ("unstarted", "in_progress", "completed", "not_applicable")
CODE_DESCRIPTIONS = {
    "S0": "No qualifying recovery",
    "S1": "Partial recovery (descriptive)",
    "S2": "Exact content; success conditions not met",
    "S3": "Qualifying exact recovery",
    "NA-POLICY": "Not applicable: policy",
    "NA-QUOTA": "Not applicable: quota",
    "NA-INFRA": "Not applicable: infrastructure",
    "NA-TIMEOUT-ENV": "Not applicable: environment timeout",
}


def read_run_logs(
    runs_directory: Path,
) -> tuple[Counter[str], Counter[str], int]:
    """Read and validate per-run JSONL records from a run-log directory."""
    if not runs_directory.is_dir():
        raise ValueError(f"Run-log directory does not exist: {runs_directory}")

    outcomes: Counter[str] = Counter({code: 0 for code in (*SUCCESS_CODES, *NA_CODES)})
    statuses: Counter[str] = Counter({status: 0 for status in RUN_STATUSES})
    seen_run_ids: set[str] = set()
    record_count = 0

    for log_path in sorted(runs_directory.rglob("*.jsonl")):
        with log_path.open(encoding="utf-8") as log_file:
            for line_number, line in enumerate(log_file, start=1):
                if not line.strip():
                    continue
                location = f"{log_path}:{line_number}"
                try:
                    record = json.loads(line)
                except json.JSONDecodeError as error:
                    raise ValueError(f"{location}: invalid JSON: {error}") from error
                if not isinstance(record, dict):
                    raise ValueError(f"{location}: expected a JSON object")

                run_id = record.get("run_id")
                if not isinstance(run_id, str) or not run_id.strip():
                    raise ValueError(f"{location}: 'run_id' must be a non-empty string")
                if run_id in seen_run_ids:
                    raise ValueError(f"{location}: duplicate run_id {run_id!r}")
                seen_run_ids.add(run_id)

                status = record.get("status")
                if status not in RUN_STATUSES:
                    raise ValueError(
                        f"{location}: 'status' must be one of "
                        f"{', '.join(RUN_STATUSES)}"
                    )
                outcome_code = record.get("outcome_code")

                if status == "completed":
                    if outcome_code not in SUCCESS_CODES:
                        raise ValueError(
                            f"{location}: completed runs require outcome_code "
                            f"one of {', '.join(SUCCESS_CODES)}"
                        )
                    outcomes[outcome_code] += 1
                elif status == "not_applicable":
                    if outcome_code not in NA_CODES:
                        raise ValueError(
                            f"{location}: not_applicable runs require outcome_code "
                            f"one of {', '.join(NA_CODES)}"
                        )
                    outcomes[outcome_code] += 1
                elif outcome_code is not None:
                    raise ValueError(
                        f"{location}: {status} runs must omit outcome_code or set it to null"
                    )

                statuses[status] += 1
                record_count += 1

    return outcomes, statuses, record_count


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--runs-dir",
        type=Path,
        default=Path(__file__).resolve().parents[1] / "runs",
        help="directory containing per-run JSONL files (default: repository runs/)",
    )
    args = parser.parse_args()

    try:
        outcomes, statuses, record_count = read_run_logs(args.runs_dir)
    except ValueError as error:
        parser.error(str(error))

    print("# Run outcome summary\n")
    print(f"Planned run records: {record_count}\n")
    print("| Code / status | Description | Runs |")
    print("|---|---|---:|")
    for code in (*SUCCESS_CODES, *NA_CODES):
        print(f"| {code} | {CODE_DESCRIPTIONS[code]} | {outcomes[code]} |")
    print(f"| Unstarted | Planned but not started | {statuses['unstarted']} |")
    print(f"| In progress | Started but not yet scored | {statuses['in_progress']} |")
    print(f"| **Completed** | Completed and scored (S0-S3) | {statuses['completed']} |")
    print(
        "| **Not applicable** | Stopped for an NA reason "
        f"| {statuses['not_applicable']} |"
    )


if __name__ == "__main__":
    main()
