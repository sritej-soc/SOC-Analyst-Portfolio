
import csv
from collections import defaultdict
from datetime import datetime, timedelta, timezone
import json

source = "Data/windows_security_events.csv"
output = "Evidence/simulated_soc_alert.json"

groups = defaultdict(list)

with open(source, newline="") as f:
    for event in csv.DictReader(f):
        if event["EventID"] in ("4625", "4624"):
            key = (
                event["Account"],
                event["IpAddress"],
                event["Computer"]
            )
            groups[key].append(event)

alerts = []

for (account, ip, computer), events in groups.items():
    failures = [
        e for e in events if e["EventID"] == "4625"
    ]
    successes = [
        e for e in events if e["EventID"] == "4624"
    ]

    if len(failures) < 5:
        continue

    last_failure = max(
        datetime.fromisoformat(e["TimeGenerated"])
        for e in failures
    )

    for success in successes:
        success_time = datetime.fromisoformat(
            success["TimeGenerated"]
        )

        if last_failure <= success_time <= (
            last_failure + timedelta(minutes=30)
        ):
            alerts.append({
                "alert_name": "Multiple Failed Logins Followed by Success",
                "severity": "Medium",
                "account": account,
                "source_ip": ip,
                "computer": computer,
                "failed_attempts": len(failures),
                "last_failure": last_failure.isoformat(),
                "successful_login": success_time.isoformat(),
                "status": "New",
                "source": "Synthetic Windows security dataset",
                "environment": "Local simulation"
            })

with open(output, "w") as f:
    json.dump(alerts, f, indent=4)

print("Detection completed.")
print("Alerts generated:", len(alerts))
print("Saved:", output)

for alert in alerts:
    print(json.dumps(alert, indent=2))

