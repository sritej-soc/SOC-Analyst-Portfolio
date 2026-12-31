import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INPUT = ROOT / "Analysis" / "phishing_correlation_events.csv"
OUTPUT = ROOT / "Reports" / "Phishing-Correlation-Analysis.md"

with INPUT.open(newline="", encoding="utf-8") as file:
    events = list(csv.DictReader(file))

lines = [
    "# Phishing Evidence Correlation Analysis",
    "",
    "## Investigation overview",
    "",
    "Incident: PHISH-2026-001",
    "",
    "This analysis demonstrates how evidence from multiple "
    "security sources can be correlated.",
    "",
    "All records are synthetic or illustrative placeholders.",
    "",
    "## Correlated event timeline",
    "",
    "| Timestamp (UTC) | Source | Event | Evidence status |",
    "|---|---|---|---|",
]

for event in sorted(events, key=lambda item: item["Timestamp"]):
    lines.append(
        f'| {event["Timestamp"]} | {event["Source"]} | '
        f'{event["EventType"]} | {event["EvidenceStatus"]} |'
    )

lines += [
    "",
    "## Correlation findings",
    "",
    "1. Email evidence identifies a suspicious sender domain.",
    "2. Header evidence contains simulated authentication failures.",
    "3. URL analysis identifies a suspicious account-verification URL.",
    "4. Attachment metadata identifies a verification-themed ZIP file.",
    "5. Identity telemetry was not supplied.",
    "6. Endpoint telemetry was not supplied.",
    "7. DNS and proxy telemetry were not supplied.",
    "",
    "## Investigation gaps",
    "",
    "- Confirm whether the email was actually delivered.",
    "- Determine whether the recipient clicked the URL.",
    "- Check whether credentials were submitted.",
    "- Review identity sign-in activity.",
    "- Review endpoint process and file activity.",
    "- Review DNS and proxy records for URL access.",
    "- Obtain the original attachment for authorised analysis.",
    "",
    "## Correlation conclusion",
    "",
    "The supplied email evidence contains multiple phishing indicators.",
    "However, no actual user interaction, identity compromise, "
    "endpoint execution, or network access has been established.",
    "",
    "Further investigation is recommended.",
    "",
    "**Classification:** Suspected phishing — synthetic training case.",
]

OUTPUT.write_text("\n".join(lines) + "\n", encoding="utf-8")

print(f"Created: {OUTPUT}")
print(f"Correlated records: {len(events)}")
print("Evidence sources represented:", len(set(e["Source"] for e in events)))
