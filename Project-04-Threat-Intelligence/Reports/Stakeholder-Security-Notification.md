# Internal Security Notification
## Log4Shell — CVE-2021-44228

**Notification ID:** SOC-TI-2026-001
**Classification:** Internal
**Subject:** Security Review Required — Apache Log4j Vulnerability
**Audience:** Application, Infrastructure, IT Security and Vulnerability Management Teams

## 1. Notification

Security Operations has prepared a vulnerability assessment concerning Apache Log4j Core and CVE-2021-44228.

This vulnerability has a CVSS v3.1 score of 10.0 (Critical) and has been documented as actively exploited.

Teams responsible for Java applications and infrastructure should identify whether affected Log4j Core versions are present in their environments.

## 2. Requested Actions

Application teams:
- Review application dependencies.
- Identify direct and bundled Log4j Core components.
- Confirm installed versions.
- Coordinate approved remediation.
- Provide post-update evidence.

Infrastructure teams:
- Review internet-facing Java application servers.
- Confirm asset ownership and business criticality.
- Coordinate approved maintenance and patching.
- Validate application availability after changes.

Security teams:
- Monitor relevant application, network, endpoint and identity telemetry.
- Investigate suspicious exploitation activity.
- Escalate suspected compromise through the incident management process.

## 3. Project Asset Assessment

The portfolio's fictional inventory identifies:
- Two internet-facing assets with potentially affected versions.
- One internal asset with a potentially affected version.
- One development asset requiring review for other vulnerabilities.
- Two assets requiring software inventory validation.

These are simulated assets, not confirmed production findings.

## 4. Requested Response

Asset owners should provide:
1. Confirmation of component presence.
2. Installed version.
3. Remediation plan or documented exception.
4. Responsible technical owner.
5. Verification evidence after remediation.

## 5. Communication Limitation

This is a portfolio training notification. It has not been sent to any real organisation or stakeholder.
