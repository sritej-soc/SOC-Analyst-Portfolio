
import json
from collections import Counter
from datetime import datetime, timezone

source = "Evidence/simulated_soc_alert.json"
output = "Reports/SOC-Metrics-Report.md"

with open(source) as f:
    alerts = json.load(f)

severity = Counter(a["severity"] for a in alerts)
status = Counter(a["status"] for a in alerts)

total = len(alerts)
confirmed = sum(
    1 for a in alerts
    if a.get("classification") == "True Positive"
)

pending = sum(
    1 for a in alerts
    if a.get("status") in ("New", "In Progress", "Pending L2 Investigation")
)

lines = [
    "# SOC Operational Metrics Report",
    "",
    f"Generated: {datetime.now(timezone.utc).isoformat()}",
    "",
    "## Alert Summary",
    f"- Total generated alerts: {total}",
    f"- Confirmed true positives: {confirmed}",
    f"- Unconfirmed/pending alerts: {pending}",
    "",
    "## Severity Distribution",
]

for key, value in severity.items():
    lines.append(f"- {key}: {value}")

lines += ["", "## Alert Status Distribution"]

for key, value in status.items():
    lines.append(f"- {key}: {value}")

lines += [
    "",
    "## Analyst Observations",
    "- Authentication anomaly identified.",
    "- Incident classification remains unconfirmed.",
    "- Further investigation is required.",
    "",
    "## Reporting Limitations",
    "- Metrics are based on synthetic lab data.",
    "- MTTD and MTTR are not calculated.",
    "- No real client environment was monitored.",
]

with open(output, "w") as f:
    f.write("\n".join(lines))

print("SOC metrics generated.")
print("Total alerts:", total)
print("Confirmed true positives:", confirmed)
print("Pending alerts:", pending)
print("Report:", output)

