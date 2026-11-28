# Enterprise Cybersecurity Incident Handling Playbook

**Standard Alignment:** NIST SP 800-61 (Computer Security Incident Handling Guide) & NDPA 2023 Breach Readiness

---

## 1. Purpose & Scope

This playbook defines standardized operational procedures for preparing for, detecting, containing, eradicating, and recovering from cybersecurity incidents across corporate endpoints, cloud email/identity tenants, and internal infrastructure.

## 2. Incident Severity Classification

| Priority | Classification Criteria | Initial Triage SLA | Executive Escalation |
| :---: | :--- | :---: | :--- |
| **P1 (Critical)** | Active multi-account compromise, ransomware, or regulated PII exfiltration | 15 minutes | Immediate (CISO / Head of IT / Legal / DPO) |
| **P2 (High)** | Single privileged account takeover or verified malware infection | 30 minutes | Within 2 hours |
| **P3 (Medium)** | Targeted phishing delivery blocked or policy violation on non-critical host | 4 hours | Daily IR summary |
| **P4 (Low)** | Opportunistic scan or noisy false positive | 24 hours | Weekly metrics roll-up |

## 3. Core Response Phases

1. **Preparation:** Maintain asset inventory, centralized SIEM/audit logs, isolated IR communication channels, offline immutable backups, and pre-drafted stakeholder templates.
2. **Detection & Analysis:** Correlate email gateway alerts, anomalous geo-logins, and EDR telemetry; preserve volatile logs and suspicious artifacts before remediation overwrites evidence.
3. **Containment:** Revoke active refresh tokens/sessions, disable compromised accounts, quarantine infected endpoints, and block malicious sender domains/IPs at the gateway.
4. **Eradication & Recovery:** Remove persistence mechanisms (malicious inbox forwarding rules, OAuth app grants, scheduled tasks), enforce MFA resets, patch root-cause gaps, and restore verified clean state.
5. **Post-Incident Activity:** Conduct blameless root-cause review, evaluate NDPA 72-hour regulatory notification applicability with Legal/DPO, and update detection rules.
