
import json
from datetime import datetime, timezone

path = "Evidence/simulated_soc_alert.json"

with open(path) as f:
    alerts = json.load(f)

for alert in alerts:
    alert["status"] = "In Progress"
    alert["assigned_to"] = "SOC L1 Analyst"
    alert["acknowledged_at"] = datetime.now(
        timezone.utc
    ).isoformat()

with open(path, "w") as f:
    json.dump(alerts, f, indent=4)

print("Alert acknowledged.")
print("Status: In Progress")
print("Assigned to: SOC L1 Analyst")

