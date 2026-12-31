# Log4Shell Campaign — MITRE ATT&CK Mapping

## Objective

Map behaviours documented in CISA/FBI advisory AA22-320A to MITRE ATT&CK Enterprise techniques and identify the telemetry a SOC can investigate.

## Source

CISA/FBI Joint Cybersecurity Advisory AA22-320A, published 16 November 2022:
https://www.ic3.gov/CSA/2022/221121.pdf

MITRE ATT&CK Enterprise:
https://attack.mitre.org/

## Mapping Method

Each mapping is based on behaviour reported in the advisory. Telemetry listed in the CSV is a suggested investigation source, not a claim that every listed event was collected in the original incident.

## Important Technique Mappings

### Initial Access — T1190
The actors exploited Log4Shell on an unpatched VMware Horizon server.

Investigate:
- Vulnerable application inventory.
- Application and web request logs.
- Unexpected outbound connections from the application server.

### Execution — T1059.001
The actors executed PowerShell commands.

Investigate:
- PowerShell operational logs.
- Process creation events.
- Parent-child process relationships.
- Command-line arguments.

### Defense Evasion — T1562.001
The actors attempted to add a Windows Defender exclusion and later disabled Defender.

Investigate:
- Defender configuration changes.
- Security product alerts.
- Unexpected protection exclusions.

### Lateral Movement — T1021.001
The actors used RDP to access other systems.

Investigate:
- Windows logon events.
- RDP operational logs.
- Source and destination host relationships.
- Unusual account use.

### Command and Control — T1090
The actors used Ngrok to proxy RDP sessions.

Investigate:
- Unexpected tunnelling software.
- Outbound HTTPS connections.
- Process execution associated with proxy software.
- Network destinations and connection timing.

### Impact — T1496.001
The actors installed XMRig cryptocurrency-mining software.

Investigate:
- Unusual CPU consumption.
- Unknown mining processes.
- Unexpected executable files.
- Related network connections.

## Detection Engineering Notes

1. A technique mapping is not itself a detection rule.
2. Detection requires specific telemetry and a testable analytic.
3. Legitimate PowerShell, RDP and tunnelling software use must be considered.
4. Correlate multiple sources before declaring an incident confirmed.
5. Record data-source gaps when required telemetry is unavailable.

## Training Limitations

This is a research-based mapping exercise. No original victim telemetry was accessed, and no live attack was reproduced.
