import csv
from pathlib import Path

source = Path("Data/windows_endpoint_events.csv")

with source.open(newline="") as f:
    events = list(csv.DictReader(f))

print("=" * 65)
print("WINDOWS ENDPOINT - POWERSHELL INVESTIGATION")
print("=" * 65)

for event in events:
    if event["Process"].lower() == "powershell.exe" or event["EventID"] == "4104":
        print(f"\nTimestamp: {event['Timestamp']}")
        print(f"Source: {event['Source']}")
        print(f"Event ID: {event['EventID']}")
        print(f"User: {event['User']}")
        print(f"Process: {event['Process']}")
        print(f"Parent: {event['ParentProcess']}")
        print(f"Command: {event['CommandLine']}")
        print(f"Description: {event['Description']}")

        if "EncodedCommand" in event["CommandLine"]:
            print("ASSESSMENT: Encoded-command indicator - investigate further")
        elif event["EventID"] == "4104":
            print("ASSESSMENT: PowerShell script-block evidence")
