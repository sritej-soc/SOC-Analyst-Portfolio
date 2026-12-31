import csv
from pathlib import Path

root = Path(".")
required = [
    "Data/windows_endpoint_events.csv",
    "Scripts/generate_endpoint_dataset.py",
    "Scripts/investigate_powershell.py",
    "Scripts/investigate_persistence.py",
    "Scripts/build_endpoint_timeline.py",
    "Detection-Rules/Encoded-PowerShell.kql",
    "Detection-Rules/Suspicious-Temp-File.kql",
    "Detection-Rules/Registry-Run-Key-Modification.kql",
    "Detection-Rules/PowerShell-Network-Activity.kql",
    "Documentation/MITRE-ATTACK-Mapping.md",
    "Reports/Endpoint-Incident-Report.md",
    "Reports/L2-Endpoint-Escalation.md",
]

print("PROJECT 02 QUALITY CHECK")
print("=" * 55)

missing = []
for item in required:
    exists = (root / item).is_file()
    print(("PASS" if exists else "MISSING"), item)
    if not exists:
        missing.append(item)

dataset = root / "Data/windows_endpoint_events.csv"

if dataset.exists():
    with dataset.open(newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    print("\nDataset records:", len(rows))
    print("Event IDs:", sorted(set(r["EventID"] for r in rows)))

    print("\nProcess creation records:")
    for r in rows:
        if r["EventID"] == "1":
            print(
                r["Timestamp"],
                "| Process:", r["Process"],
                "| Parent:", r["ParentProcess"],
                "| PID:", r["ProcessID"],
                "| Parent PID:", r["ParentProcessID"]
            )

print("\n" + "=" * 55)
if missing:
    print("RESULT: INCOMPLETE — resolve missing files.")
else:
    print("RESULT: Required files are present.")
print("Review process relationships and report accuracy before publication.")
