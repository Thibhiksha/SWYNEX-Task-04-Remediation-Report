
import csv
from pathlib import Path

# Project folder
BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "input" / "practice-data.csv"
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_FILE = OUTPUT_DIR / "remediation_review_queue.csv"

REQUIRED_FIELDS = [
    "event_id",
    "asset",
    "service",
    "severity",
    "event_type",
    "decision"
]

VALID_SEVERITIES = ["low", "medium", "high"]
VALID_DECISIONS = ["allow", "deny", "review"]


def analyze_events():

    OUTPUT_DIR.mkdir(exist_ok=True)

    # Check input file
    if not INPUT_FILE.exists():
        raise FileNotFoundError("Practice data file is missing.")

    print("FILE BEING READ:", INPUT_FILE)

    # Read CSV
    with open(INPUT_FILE, "r", newline="", encoding="utf-8-sig") as file:

        reader = csv.DictReader(line for line in file if line.strip())

        if reader.fieldnames is None:
            raise ValueError("Input file has no header.")

        # Clean column names
        reader.fieldnames = [
            name.strip().lower().replace("\ufeff", "")
            for name in reader.fieldnames
        ]

        print("ACTUAL COLUMNS:", reader.fieldnames)
        print("EXPECTED COLUMNS:", REQUIRED_FIELDS)

        # Validate columns
        if reader.fieldnames != REQUIRED_FIELDS:
            raise ValueError("Input columns do not match the required schema.")

        records = list(reader)

    # Check empty file
    if not records:
        raise ValueError("Input file contains no records.")

    review_queue = []

    # Analyze records
    for record in records:

        severity = record["severity"].strip().lower()
        decision = record["decision"].strip().lower()

        if severity not in VALID_SEVERITIES:
            raise ValueError("Invalid severity value.")

        if decision not in VALID_DECISIONS:
            raise ValueError("Invalid decision value.")

        priority = None
        review_reason = ""

        # Priority 1: High severity events that were allowed
        if severity == "high" and decision == "allow":
            priority = "Priority 1"
            review_reason = "High severity event was allowed. Immediate investigation recommended."

        # Priority 2: Other high severity events
        elif severity == "high":
            priority = "Priority 2"
            review_reason = "High severity event requires investigation."

        # Priority 2: Medium severity events requiring review
        elif severity == "medium" and decision == "review":
            priority = "Priority 2"
            review_reason = "Medium severity event requires manual review."

        # Priority 3: Medium severity events allowed
        elif severity == "medium" and decision == "allow":
            priority = "Priority 3"
            review_reason = "Medium severity event should be monitored."

        if priority:
            record["priority"] = priority
            record["review_reason"] = review_reason
            review_queue.append(record)

    # Write output CSV
    output_fields = REQUIRED_FIELDS + ["priority", "review_reason"]

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(file, fieldnames=output_fields)
        writer.writeheader()
        writer.writerows(review_queue)

    print("\nAnalysis completed successfully.")
    print("Total input records:", len(records))
    print("Review candidates:", len(review_queue))
    print("Output saved to:", OUTPUT_FILE)


if __name__ == "__main__":
    analyze_events()
