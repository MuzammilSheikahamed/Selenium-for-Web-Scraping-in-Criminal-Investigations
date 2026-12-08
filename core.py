"""Offline, synthetic email-record processing for the portfolio demo."""
from concurrent.futures import ThreadPoolExecutor

# Fictional records only. These are not real accounts or live service responses.
SAMPLES = {
    "demo1@example.invalid": {"Sample A": "Present", "Sample B": "Absent"},
    "demo2@example.invalid": {"Sample A": "Absent", "Sample B": "Present"},
    "demo3@example.invalid": {"Sample A": "Unknown", "Sample B": "Present"},
}
SOURCES = ("Sample A", "Sample B")


def clean_records(records):
    cleaned = dict.fromkeys(item.strip().lower() for item in records if item.strip())
    return [item for item in cleaned if item in SAMPLES]


def process_record(record):
    """Look up a synthetic fixture, never contact a real service."""
    return [
        {"Record": record, "Source": source, "Status": SAMPLES.get(record, {}).get(source, "Unknown")}
        for source in SOURCES
    ]


def process_records(records):
    cleaned = clean_records(records)
    with ThreadPoolExecutor(max_workers=2) as executor:
        return [row for batch in executor.map(process_record, cleaned) for row in batch]
