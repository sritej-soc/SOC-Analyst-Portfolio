import csv
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
INPUT = BASE / "Data" / "log4shell_correlation_events.csv"
OUTPUT = BASE / "Analysis" / "log4shell_correlated_timeline.csv"
REPORT = BASE / "Reports" / "Log4Shell-Correlation-Investigation.md"

with INPUT.open(newline="", encoding="utf-8") as file:
    events = list(csv.DictReader(file))

events.sort(
    key=lambda row: datetime.fromisoformat(
        row["Timestamp"].replace("Z", "+00:00")
    )
)

by_host = defaultdict(list)
by_source = Counter()

for event in events:
    by_host[event["Host"]].append(event)
    by_source[event["Source"]] += 1

OUTPUT.parent.mkdir(parents=True, exist_ok=True)

with OUTPUT.open("w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=events[0].keys())
    writer.writeheader()
    writer.writerows(events)

lines = [
    "# Log4Shell Multi-Source Correlation Investigation",
    "",
    "## Executive Summary",
    "",
    "This simulated investigation correlates application, network, endpoint, "
    "file and identity events across two fictional hosts.",
    "",
    "**Disposition:** Suspicious activity requiring escalation in this "
    "training scenario. This is not confirmation of a real compromise.",
    "",
    "## Evidence Summary",
    "",
    f"- Total simulated events: {len(events)}",
    f"- Hosts represented: {len(by_host)}",
    f"- Telemetry sources: {len(by_source)}",
    "",
    "### Events by source",
    ""
]

for source, count in sorted(by_source.items()):
    lines.append(f"- {source}: {count}")

lines += [
    "",
    "## Chronological Timeline",
    "",
    "| Timestamp (UTC) | Host | Source | Event | Details |",
    "|---|---|---|---|---|"
]

for event in events:
    lines.append(
        f"| {event['Timestamp']} | {event['Host']} | {event['Source']} "
        f"| {event['Event_Type']} | {event['Event_Detail']} |"
    )

lines += [
    "",
    "## Host-Level Analysis",
    ""
]

for host, host_events in sorted(by_host.items()):
    lines.append(f"### {host}")
    lines.append("")
    lines.append(f"Events observed: {len(host_events)}")
    lines.append("")

    for event in host_events:
        lines.append(
            f"- {event['Timestamp']}: {event['Source']} — "
            f"{event['Event_Detail']}"
        )

    lines.append("")

lines += [
    "## Correlation Findings",
    "",
    "1. A suspicious application request is followed by an unexpected "
    "outbound LDAP connection.",
    "2. The application server subsequently records Java spawning PowerShell.",
    "3. A simulated file creation and execution sequence follows.",
    "4. Privileged authentication and a domain-account creation event "
    "appear later in the timeline.",
    "5. Unexpected outbound HTTPS and Ngrok execution are additional "
    "investigation leads.",
    "6. Sustained CPU activity may warrant investigation for resource abuse.",
    "",
    "The sequence is consistent with a possible exploitation and "
    "post-compromise scenario, but the synthetic records do not establish "
    "causality or prove that each event was malicious.",
    "",
    "## SOC L1 Actions",
    "",
    "- Preserve the original event records and timestamps.",
    "- Confirm the application version and whether Log4j Core is affected.",
    "- Validate the suspicious request in application logs.",
    "- Review process ancestry, command lines and file hashes.",
    "- Investigate outbound connections and their destinations.",
    "- Validate the privileged account activity with the identity team.",
    "- Check whether the new domain account was authorised.",
    "- Escalate the correlated evidence to L2 for incident validation.",
    "",
    "## Evidence Gaps",
    "",
    "- No real packet capture or DNS resolution records.",
    "- No actual process binary or file hash.",
    "- No verified user or administrator confirmation.",
    "- No real endpoint or identity-provider telemetry.",
    "- No evidence proving that the first HTTP request caused later events.",
    "",
    "## Final Assessment",
    "",
    "The training scenario contains multiple related indicators across "
    "application, network, endpoint and identity sources. A SOC L1 analyst "
    "should escalate the case as suspicious activity for deeper validation. "
    "The scenario does not establish a confirmed real-world compromise.",
    "",
    "## Training Disclaimer",
    "",
    "All records are synthetic. This is a correlation exercise, not a "
    "reproduction of the CISA/FBI victim environment."
]

REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")

print(f"Events processed: {len(events)}")
print(f"Hosts: {len(by_host)}")
print(f"Sources: {len(by_source)}")
print(f"Timeline saved: {OUTPUT}")
print(f"Investigation report saved: {REPORT}")
