# Cybersecurity Incident Handling Playbook & Triage CLI

An actionable **Incident Response (IR) Playbook**, JSON runbook schema, and Python **severity & SLA triage CLI** aligned with **NIST SP 800-61**, supporting structured detection, containment, eradication, recovery, and post-incident review workflows.

---

## NIST SP 800-61 Response Lifecycle

```mermaid
flowchart LR
    P[1. Preparation] --> D[2. Detection & Triage]
    D --> C[3. Containment]
    C --> E[4. Eradication & Recovery]
    E --> L[5. Post-Incident Lessons Learned]
    L -. Feedback Loop .-> P
```

## Contents

| Path | Description |
| :--- | :--- |
| [docs/incident-handling-playbook.md](docs/incident-handling-playbook.md) | Complete sanitized SOP covering IR team roles, triage severity matrix (`P1–P4`), containment steps, and stakeholder communication |
| [playbooks/phishing_bec_playbook.json](playbooks/phishing_bec_playbook.json) | Machine-readable runbook steps and SLA windows for credential phishing / Business Email Compromise (BEC) incidents |
| [scripts/ir_triage.py](scripts/ir_triage.py) | Zero-dependency Python 3 CLI classifying incident severity (`P1–P4`), computing response SLAs, and generating Markdown runbook checklists |
| [tests/test_ir_triage.py](tests/test_ir_triage.py) | Unit tests verifying severity scoring and checklist generation |

---

## Quick Start

Classify an incident and generate its checklist:

```bash
python3 scripts/ir_triage.py --impact High --urgency Critical --playbook playbooks/phishing_bec_playbook.json
```

Run tests:

```bash
python3 -m unittest discover -s tests -p "test_*.py"
```
