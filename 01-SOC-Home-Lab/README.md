# Project 01 — SOC Home Lab & Security Monitoring

## Overview

A hands-on SOC home lab documenting Windows and Linux security monitoring, log collection, authentication investigation, account management, privilege analysis, and endpoint activity.

**Current status: 12 investigation reports documented.**

## Objectives

- Understand Windows and Linux security logs.
- Investigate authentication and account-management events.
- Analyze privilege and group-membership changes.
- Examine endpoint process and PowerShell activity.
- Review Sysmon process, network, and DNS telemetry.
- Collect and preserve investigation evidence.
- Produce evidence-based findings and recommendations.

## Lab Environment

- Windows 10 ARM64 virtual machine
- Ubuntu Linux virtual machine
- macOS host
- Windows Event Viewer
- Windows Security Logs
- Sysmon
- PowerShell
- Linux authentication logs and system journal

## Investigation Index

| ID | Investigation |
|---|---|
| INV-001 | Windows Failed Login |
| INV-002 | Windows Successful Login |
| INV-003 | Windows User Account Creation |
| INV-004 | Local Security Group Membership Change |
| INV-005 | Administrators Group Membership Change |
| INV-006 | Windows User Account Disabled |
| INV-007 | Windows User Account Enabled |
| INV-008 | Sysmon Telemetry Verification |
| INV-009 | Ubuntu SSH Authentication |
| INV-010 | Linux Account and Privilege |
| INV-011 | Linux Privilege Activity |
| INV-012 | Windows Endpoint Activity |

## Investigation Workflow

1. Generate or identify a controlled security event.
2. Collect relevant event logs.
3. Identify timestamps, accounts, event IDs, and processes.
4. Correlate related evidence where available.
5. Assess suspicious activity and potential impact.
6. Document findings, verdict, severity, recommendations, and limitations.

## Repository Structure

- `reports/` — individual investigation reports.
- `logs/` — selected log evidence and extracts.
- `screenshots/` — screenshots documenting investigation findings.

## Tools Used

- Windows Event Viewer
- Windows Security Logs
- Sysmon
- PowerShell
- Ubuntu Linux
- Linux journal and authentication logs
- Git and GitHub

## Important Limitations

- Activities were performed in controlled lab environments.
- Lab-generated events are not evidence of real-world attacks.
- Some findings have limited telemetry and cannot establish malicious intent.
- Configured monitoring capabilities are distinguished from telemetry actually verified.
- Conclusions are limited to the evidence collected.

## Skills Demonstrated

- Windows Event Log analysis
- Linux authentication and journal analysis
- Account and privilege investigation
- Sysmon telemetry review
- Process creation analysis
- Endpoint investigation
- Evidence collection and documentation
- Git and GitHub version control

## Status

12 investigation reports documented. Evidence review and portfolio development are ongoing.
