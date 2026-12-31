# Log4Shell Vulnerability Remediation Plan

## Objective

Identify vulnerable assets, prioritise remediation, coordinate responsible teams and verify that the vulnerability has been addressed.

## Phase 1 — Asset Discovery

- Inventory all servers, applications and software dependencies.
- Identify direct and transitive Log4j dependencies.
- Confirm whether log4j-core is present.
- Record installed versions and Java runtime compatibility.
- Identify internet-facing services.
- Record business criticality and asset owners.

## Phase 2 — Risk Prioritisation

Prioritise using:
- CVE severity.
- Confirmed affected component and version.
- Internet exposure.
- Business criticality.
- Evidence of attempted or successful exploitation.
- Availability of a supported fix.

Internet-facing vulnerable production systems receive urgent attention.

## Phase 3 — Remediation

1. Assign an owner for every affected asset.
2. Obtain the approved vendor remediation guidance.
3. Test the update in a suitable non-production environment.
4. Confirm application and Java compatibility.
5. Back up or establish a recovery plan.
6. Deploy the approved update.
7. Record the change and implementation evidence.

## Phase 4 — Verification

- Re-scan the application and dependencies.
- Confirm the installed Log4j Core version.
- Check that vulnerable versions are no longer present.
- Check for vulnerable nested or bundled dependencies.
- Confirm application functionality.
- Review security monitoring for suspicious activity.
- Record the verification result.

## Phase 5 — Closure

A vulnerability record can be closed only after:
- The remediation has been completed.
- The installed version has been independently verified.
- Relevant assets have been checked.
- Required evidence has been attached.
- The responsible owner or authorised team has approved closure.

If an asset cannot be patched, document the exception, compensating controls, risk acceptance authority and review date.

## SOC Responsibilities

SOC L1:
- Identify and document vulnerability-related alerts.
- Correlate exploitation indicators.
- Notify the responsible team.
- Track status and evidence.
- Escalate suspected compromise.

Vulnerability Management / Infrastructure / Application Teams:
- Validate affected software.
- Plan and apply remediation.
- Confirm compatibility.
- Provide change and verification evidence.

SOC L2 / Incident Response:
- Investigate suspected exploitation.
- Assess compromise and scope.
- Recommend containment and recovery.
- Coordinate incident-related response.

## Training Disclaimer

This plan is a simulated operational exercise. No real systems were scanned, patched or verified.
