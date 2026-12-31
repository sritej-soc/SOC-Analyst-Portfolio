# Client Security Monitoring Health Check

Environment: Synthetic SOC Lab

Generated: 2026-12-31T16:09:13.492729+00:00

| Source | Type | Last Event (min) | Expected (min) | Status |
|---|---|---:|---:|---|
| Windows-Endpoint-01 | Windows Security | 2 | 5 | HEALTHY |
| Active-Directory-01 | Windows Security | 3 | 5 | HEALTHY |
| Firewall-01 | Network | 45 | 5 | WARNING |
| Entra-ID | Identity | 4 | 15 | HEALTHY |

## Analyst Findings

- Investigate Firewall-01: last event received 45 minutes ago.

## Limitation

Synthetic health-check simulation only. No real SIEM connectors or agents were tested.
