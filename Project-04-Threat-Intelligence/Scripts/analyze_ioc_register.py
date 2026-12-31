import csv
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parent.parent
INPUT = ROOT / "IOC" / "log4shell_ioc_register.csv"
OUTPUT = ROOT / "Reports" / "IOC-Assessment-Report.md"

with INPUT.open(newline="", encoding="utf-8") as file:
    records = list(csv.DictReader(file))

if not records:
    raise SystemExit("IOC register is empty.")

types = Counter(row["Indicator_Type"] for row in records)
confidences = Counter(row["Confidence"] for row in records)

lines = [
    "# Log4Shell IOC and Behavioural Indicator Assessment",
    "",
    f"Total registered indicators: {len(records)}",
    "",
    "## Indicator Summary",
    "",
    "| Indicator ID | Type | Description | Confidence | Assessment |",
    "|---|---|---|---|---|",
]

for row in records:
    lines.append(
        f"| {row['Indicator_ID']} | {row['Indicator_Type']} "
        f"| {row['Description']} | {row['Confidence']} "
        f"| {row['Assessment']} |"
    )

lines += [
    "",
    "## Indicator Categories",
    "",
]

for category, count in sorted(types.items()):
    lines.append(f"- {category}: {count}")

lines += [
    "",
    "## Confidence Summary",
    "",
]

for level, count in sorted(confidences.items()):
    lines.append(f"- {level}: {count}")

lines += [
    "",
    "## Analyst Guidance",
    "",
    "- Validate every indicator against its original source.",
    "- Correlate network and endpoint evidence.",
    "- Check timestamps and affected asset identity.",
    "- Do not block an indicator solely because it appears in this register.",
    "- Reassess confidence when new evidence becomes available.",
    "",
    "## Limitations",
    "",
    "This register contains behavioural hunting leads and an asset "
    "vulnerability indicator. It does not contain confirmed malicious "
    "IP addresses, domains, URLs or file hashes.",
    "",
    "No live organisational telemetry was examined.",
]

OUTPUT.write_text("\n".join(lines) + "\n", encoding="utf-8")

print("IOC assessment completed.")
print("Total indicators:", len(records))
print("Categories:", dict(types))
print("Report:", OUTPUT)
