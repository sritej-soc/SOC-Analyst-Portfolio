import csv
from pathlib import Path
from datetime import datetime

source = Path("Data/windows_endpoint_events.csv")
output = Path("Evidence/endpoint_investigation_timeline.csv")

with source.open(newline="") as f:
    events = list(csv.DictReader(f))

events.sort(
    key=lambda e: datetime.fromisoformat(
        e["Timestamp"].replace("Z", "+00:00")
    )
)

fields = [
    "Timestamp", "Source", "EventID", "Computer", "User",
    "Process", "ParentProcess", "CommandLine",
    "TargetFile", "RegistryTarget", "Destination", "Description"
]

with output.open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()

    for event in events:
        writer.writerow({field: event.get(field, "") for field in fields})

print("Endpoint timeline created:", output)
print("\nCORRELATED EVENT TIMELINE")
print("-" * 100)

for event in events:
    print(
        event["Timestamp"],
        "|", event["Source"],
        "| Event", event["EventID"],
        "| Process:", event["Process"],
        "| Parent:", event["ParentProcess"],
        "|", event["Description"]
    )
