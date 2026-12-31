# Log4Shell IOC and Behavioural Indicator Assessment

Total registered indicators: 6

## Indicator Summary

| Indicator ID | Type | Description | Confidence | Assessment |
|---|---|---|---|---|
| LOG4-001 | Behavioural | Investigate unusual LDAP connections from Log4j-dependent applications | High | Detection Lead |
| LOG4-002 | Behavioural | Investigate unexpected RMI-related connections from vulnerable application servers | High | Detection Lead |
| LOG4-003 | Behavioural | Review application logs for suspicious JNDI lookup interactions | High | Detection Lead |
| LOG4-004 | Behavioural | Review unexplained configuration changes on potentially affected systems | Medium | Detection Lead |
| LOG4-005 | Behavioural | Investigate unusual child processes and post-exploitation activity | Medium | Hunting Lead |
| LOG4-006 | Asset Indicator | Identify affected component versions in software inventory | High | Vulnerability Indicator |

## Indicator Categories

- Asset Indicator: 1
- Behavioural: 5

## Confidence Summary

- High: 4
- Medium: 2

## Analyst Guidance

- Validate every indicator against its original source.
- Correlate network and endpoint evidence.
- Check timestamps and affected asset identity.
- Do not block an indicator solely because it appears in this register.
- Reassess confidence when new evidence becomes available.

## Limitations

This register contains behavioural hunting leads and an asset vulnerability indicator. It does not contain confirmed malicious IP addresses, domains, URLs or file hashes.

No live organisational telemetry was examined.
