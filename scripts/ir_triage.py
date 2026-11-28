#!/usr/bin/env python3
"""Incident severity classifier and NIST SP 800-61 playbook checklist generator."""

import argparse
import json
from pathlib import Path
from typing import Any, Dict

LEVEL_SCORE = {"Low": 1, "Medium": 2, "High": 3, "Critical": 4}
PRIORITY_MAP = {
    (4, 4): ("P1", 15),
    (4, 3): ("P1", 15),
    (3, 4): ("P1", 15),
    (3, 3): ("P2", 30),
    (4, 2): ("P2", 30),
    (2, 4): ("P2", 30),
    (3, 2): ("P2", 30),
    (2, 3): ("P2", 30),
}


def classify_incident(impact: str, urgency: str) -> Dict[str, Any]:
    """Classify incident priority (P1-P4) and initial response SLA in minutes."""
    if impact not in LEVEL_SCORE or urgency not in LEVEL_SCORE:
        raise ValueError("Impact and urgency must be Low, Medium, High, or Critical.")

    key = (LEVEL_SCORE[impact], LEVEL_SCORE[urgency])
    if key in PRIORITY_MAP:
        priority, sla_minutes = PRIORITY_MAP[key]
    elif max(key) >= 2 and sum(key) >= 4:
        priority, sla_minutes = "P3", 240
    else:
        priority, sla_minutes = "P4", 1440

    return {
        "impact": impact,
        "urgency": urgency,
        "priority": priority,
        "initial_triage_sla_minutes": sla_minutes,
    }


def render_checklist(triage: Dict[str, Any], playbook: Dict[str, Any]) -> str:
    """Render triage decision and playbook steps as Markdown."""
    lines = [
        f"# IR Triage Sheet — {playbook.get('title', 'Incident Playbook')}",
        "",
        f"- **Priority:** {triage['priority']}",
        f"- **Impact / Urgency:** {triage['impact']} / {triage['urgency']}",
        f"- **Initial Triage SLA:** {triage['initial_triage_sla_minutes']} minutes",
        "",
        "## Execution Checklist",
        "",
    ]
    for step in playbook.get("steps", []):
        lines.append(f"- [ ] **[{step['phase']}]** {step['action']} _(Owner: {step['owner']})_")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Classify incident severity and generate IR checklist.")
    parser.add_argument("--impact", required=True, choices=tuple(LEVEL_SCORE.keys()))
    parser.add_argument("--urgency", required=True, choices=tuple(LEVEL_SCORE.keys()))
    parser.add_argument("--playbook", required=True, help="Path to JSON playbook.")
    args = parser.parse_args()

    triage = classify_incident(args.impact, args.urgency)
    playbook = json.loads(Path(args.playbook).read_text(encoding="utf-8"))
    print(render_checklist(triage, playbook))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
