
import csv
from datetime import datetime, timezone

source = "Data/log_source_status.csv"
output = "Reports/Client-Health-Check.md"

results = []

with open(source, newline="", encoding="utf-8-sig") as f:
    reader = csv.DictReader(f)

    # Remove accidental spaces from column headings
    reader.fieldnames = [
        name.strip() for name in reader.fieldnames
    ]

    required = {
        "SourceName",
        "SourceType",
        "LastEventMinutesAgo",
        "ExpectedIntervalMinutes"
    }

    missing = required - set(reader.fieldnames)

    if missing:
        raise ValueError(
            f"Missing CSV columns: {missing}. "
            f"Found: {reader.fieldnames}"
        )

    for row in reader:
        row = {key.strip(): value.strip()
               for key, value in row.items() if key}

        age = int(row["LastEventMinutesAgo"])
        expected = int(row["ExpectedIntervalMinutes"])

        status = "HEALTHY" if age <= expected else "WARNING"

        results.append({
            "name": row["SourceName"],
            "type": row["SourceType"],
            "age": age,
            "expected": expected,
            "status": status
        })

with open(output, "w", encoding="utf-8") as f:
    f.write("# Client Security Monitoring Health Check\n\n")
    f.write("Environment: Synthetic SOC Lab\n\n")
    f.write(
        f"Generated: {datetime.now(timezone.utc).isoformat()}\n\n"
    )
    f.write("| Source | Type | Last Event (min) | Expected (min) | Status |\n")
    f.write("|---|---|---:|---:|---|\n")

    for item in results:
        f.write(
            f"| {item['name']} | {item['type']} | "
            f"{item['age']} | {item['expected']} | "
            f"{item['status']} |\n"
        )

    f.write("\n## Analyst Findings\n\n")

    warnings = [r for r in results if r["status"] == "WARNING"]

    for item in warnings:
        f.write(
            f"- Investigate {item['name']}: last event "
            f"received {item['age']} minutes ago.\n"
        )

    if not warnings:
        f.write("- No ingestion gaps detected in this simulation.\n")

    f.write(
        "\n## Limitation\n\n"
        "Synthetic health-check simulation only. "
        "No real SIEM connectors or agents were tested.\n"
    )

print("Health check completed.")

for item in results:
    print(f"{item['name']}: {item['status']}")

print("Report:", output)

