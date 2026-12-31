import csv
from pathlib import Path

source = Path("Data/windows_endpoint_events.csv")

with source.open(newline="") as f:
    events = list(csv.DictReader(f))

print("=" * 65)
print("FILE CREATION AND REGISTRY PERSISTENCE INVESTIGATION")
print("=" * 65)

for event in events:
    if event["EventID"] == "11":
        print("\n[FILE CREATION]")
        print("Timestamp:", event["Timestamp"])
        print("Host:", event["Computer"])
        print("User:", event["User"])
        print("Process:", event["Process"])
        print("File:", event["TargetFile"])
        print("Description:", event["Description"])

    elif event["EventID"] == "13":
        print("\n[REGISTRY VALUE MODIFICATION]")
        print("Timestamp:", event["Timestamp"])
        print("Host:", event["Computer"])
        print("User:", event["User"])
        print("Process:", event["Process"])
        print("Registry target:", event["RegistryTarget"])
        print("Description:", event["Description"])

print("\n" + "=" * 65)
print("INVESTIGATION QUESTIONS")
print("=" * 65)
print("1. Was a file created in a user-writable location?")
print("2. Was a Run registry key modified?")
print("3. Which process was associated with the activity?")
print("4. Do the timestamps align with suspicious PowerShell activity?")
