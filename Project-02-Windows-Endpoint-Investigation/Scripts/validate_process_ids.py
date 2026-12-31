import csv
from collections import defaultdict

path = "Data/windows_endpoint_events.csv"

with open(path, newline="") as f:
    events = list(csv.DictReader(f))

process_events = [
    e for e in events
    if e["EventID"] == "1"
]

pid_records = defaultdict(list)

for event in process_events:
    pid_records[event["ProcessID"]].append(event)

print("=" * 65)
print("PROCESS ID VALIDATION")
print("=" * 65)

print("\n1. PROCESS ID RECORDS")

for pid, records in pid_records.items():
    for event in records:
        print(
            f"PID={pid} | Process={event['Process']} "
            f"| Parent PID={event['ParentProcessID']} "
            f"| Parent={event['ParentProcess']}"
        )

print("\n2. DUPLICATE PROCESS IDS")

duplicates = False

for pid, records in pid_records.items():
    if len(records) > 1:
        duplicates = True
        print(f"PID {pid} appears in {len(records)} records:")
        for event in records:
            print(
                " ", event["Timestamp"],
                event["Process"],
                "Parent:", event["ParentProcess"]
            )

if not duplicates:
    print("No duplicate process IDs found.")

print("\n3. PARENT PID LOOKUP")

for event in process_events:
    parent_pid = event["ParentProcessID"]
    matches = pid_records.get(parent_pid, [])

    print(
        f"Child: {event['Process']} PID={event['ProcessID']} "
        f"| Parent PID={parent_pid}"
    )

    if matches:
        for parent in matches:
            print(
                f"  Matching record: {parent['Process']} "
                f"at {parent['Timestamp']}"
            )
    else:
        print("  Parent process record not found in Event ID 1 records.")

print("\nValidation complete.")
