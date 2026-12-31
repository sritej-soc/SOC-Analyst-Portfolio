# Log4Shell Detection Engineering Reference

## 1. Purpose

This document describes the five KQL hunting queries developed for the Log4Shell threat intelligence case study.

The queries demonstrate how threat intelligence can be translated into endpoint and network hunting opportunities using Microsoft Defender XDR Advanced Hunting.

These are investigation-oriented hunting queries, not fully validated production detection rules.

## 2. Query 01 — Java Suspicious Child Processes

File: `Queries/01-Java-Suspicious-Child-Processes.kql`

- Table: `DeviceProcessEvents`
- Behaviour: Java applications spawning command interpreters or scripting tools.
- Relevant ATT&CK techniques:
  - T1059.001 — PowerShell
  - T1059.003 — Windows Command Shell
- Detection approach: Identify suspicious child processes whose initiating process is Java.
- Analyst investigation:
  1. Review the parent and child process relationship.
  2. Examine the complete command line.
  3. Identify the account and affected device.
  4. Check whether the application normally launches the child process.
  5. Correlate with file and network events.
- Limitation: Legitimate Java applications may launch helper processes. The query does not establish exploitation by itself.

## 3. Query 02 — Java Unusual Outbound Connections

File: `Queries/02-Java-Unusual-Outbound-Connections.kql`

- Table: `DeviceNetworkEvents`
- Behaviour: Java applications initiating outbound connections to selected LDAP/RMI-related ports.
- Investigation context: Potential post-exploitation activity associated with vulnerable Java applications.
- Detection approach: Identify network connections initiated by Java processes to selected destination ports.
- Analyst investigation:
  1. Review destination IP, port and URL.
  2. Identify the Java application and process command line.
  3. Determine whether the connection is expected.
  4. Correlate with DNS, application and endpoint telemetry.
  5. Investigate suspicious process creation following the connection.
- Limitation: Port-based hunting is not proof of JNDI exploitation. The selected ports are investigation leads and are not exhaustive.

## 4. Query 03 — Suspicious Miner Files

File: `Queries/03-Suspicious-Miner-Files.kql`

- Table: `DeviceFileEvents`
- Behaviour: Files with names associated with cryptocurrency mining.
- ATT&CK: T1496.001 — Compute Hijacking.
- Detection approach: Search file names for terms associated with known mining software.
- Analyst investigation:
  1. Review the file path and creation activity.
  2. Examine SHA1 and SHA256 hashes.
  3. Identify the process responsible for file creation.
  4. Review file reputation using approved intelligence sources.
  5. Correlate with CPU utilisation and network activity where available.
- Limitation: Filename matching can produce false positives and miss renamed or disguised files. A matching filename does not confirm malware.

## 5. Query 04 — Ngrok Proxy Execution

File: `Queries/04-Ngrok-Proxy-Execution.kql`

- Table: `DeviceProcessEvents`
- Behaviour: Ngrok process execution or command-line references.
- ATT&CK: T1090 — Proxy.
- Detection approach: Identify process execution associated with Ngrok.
- Analyst investigation:
  1. Review the executable path and command line.
  2. Identify the user and parent process.
  3. Check whether Ngrok is approved in the environment.
  4. Correlate with outbound network connections.
  5. Investigate possible unauthorised tunnelling.
- Limitation: Ngrok can be legitimate software. Its presence alone does not establish malicious proxy activity.

## 6. Query 05 — RDP Remote Logons

File: `Queries/05-RDP-Remote-Logons.kql`

- Table: `DeviceLogonEvents`
- Behaviour: Remote interactive logons.
- ATT&CK: T1021.001 — Remote Desktop Protocol.
- Detection approach: Identify remote interactive authentication activity.
- Analyst investigation:
  1. Identify the source IP and destination device.
  2. Review the account and authentication result.
  3. Check whether the account is authorised to use RDP.
  4. Examine the timing and preceding authentication activity.
  5. Correlate with process execution and other lateral movement indicators.
- Limitation: RDP is a normal administration method in many environments. An interactive logon alone does not establish lateral movement.

## 7. Cross-Source Correlation

Individual hunting results should be correlated rather than investigated in isolation.

An illustrative investigation sequence could include:

1. A suspicious request reaches an application.
2. The Java application initiates an unusual outbound connection.
3. Java launches an unexpected child process.
4. A suspicious file appears on the endpoint.
5. An unauthorised remote access or account activity follows.

This sequence represents an investigation hypothesis, not proof that every event occurred in a real attack.

## 8. False-Positive Management

Before escalating an alert, an L1 analyst should consider:

- Whether the process is expected for the application.
- Whether the destination is an approved service.
- Whether the executable is authorised.
- Whether the user and account activity are consistent with normal operations.
- Whether multiple independent evidence sources support suspicious activity.

Document the evidence, uncertainty and investigation outcome.

## 9. Data Requirements

These queries require Microsoft Defender for Endpoint telemetry to populate the relevant Advanced Hunting tables.

A query returning no rows does not prove that the behaviour did not occur.

Check:

- Whether the device is onboarded.
- Whether relevant telemetry is enabled.
- Whether the time range is appropriate.
- Whether the table and columns are available in the tenant.
- Whether retention covers the investigation period.
- Whether the query uses the correct schema for the tenant.

## 10. Validation Status

These queries are authored portfolio examples.

They have not been executed against a live Microsoft Defender XDR tenant or Microsoft Sentinel workspace. Their execution results, detection performance and false-positive rates are therefore unverified.

The queries demonstrate detection-engineering concepts and hunting logic, not production-ready detection deployment.

## 11. References

- Microsoft Defender XDR Advanced Hunting:
  https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-overview
- Microsoft Defender XDR Advanced Hunting schema:
  https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables
- MITRE ATT&CK:
  https://attack.mitre.org/
