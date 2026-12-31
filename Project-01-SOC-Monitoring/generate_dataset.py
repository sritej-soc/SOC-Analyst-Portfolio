import csv
from datetime import datetime, timedelta, timezone

output = "Data/windows_security_events.csv"

events = []
base = datetime(2026, 12, 31, 8, 0, tzinfo=timezone.utc)

def add_event(minutes, event_id, account, computer, ip,
              logon_type, status, activity):
    events.append({
        "TimeGenerated": (base + timedelta(minutes=minutes)).isoformat(),
        "EventID": event_id,
        "Account": account,
        "Computer": computer,
        "IpAddress": ip,
        "LogonType": logon_type,
        "Status": status,
        "Activity": activity
    })

# Eight failed remote login attempts
for minute in range(8):
    add_event(
        minute, 4625, "john.doe", "WIN-CLIENT-01",
        "203.0.113.50", 10, "0xC000006D",
        "Failed remote login - invalid credentials"
    )

# Successful login after repeated failures
add_event(
    8, 4624, "john.doe", "WIN-CLIENT-01",
    "203.0.113.50", 10, "Success",
    "Successful remote interactive login"
)

# Normal employee activity
add_event(
    10, 4624, "alice.smith", "WIN-CLIENT-02",
    "10.0.0.20", 2, "Success",
    "Normal interactive login"
)

# Privileged account activity
add_event(
    12, 4672, "administrator", "WIN-SERVER-01",
    "-", "-", "Success",
    "Special privileges assigned to new logon"
)

# Explicit credentials usage
add_event(
    14, 4648, "john.doe", "WIN-CLIENT-01",
    "203.0.113.50", 10, "Success",
    "Logon attempted using explicit credentials"
)

# Logoff events
add_event(
    20, 4634, "john.doe", "WIN-CLIENT-01",
    "203.0.113.50", 10, "Success",
    "User session logged off"
)

add_event(
    25, 4634, "alice.smith", "WIN-CLIENT-02",
    "10.0.0.20", 2, "Success",
    "User session logged off"
)

fields = [
    "TimeGenerated", "EventID", "Account", "Computer",
    "IpAddress", "LogonType", "Status", "Activity"
]

events.sort(key=lambda x: x["TimeGenerated"])

with open(output, "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(events)

print(f"Created {output}")
print(f"Total security events: {len(events)}")
print("Dataset generation completed.")
