import json
import unittest
from pathlib import Path

from scripts.ir_triage import classify_incident, render_checklist

PLAYBOOK = Path(__file__).resolve().parents[1] / "playbooks" / "phishing_bec_playbook.json"


class IrTriageTests(unittest.TestCase):
    def test_high_critical_incident_classifies_as_p1(self):
        result = classify_incident("High", "Critical")
        self.assertEqual(result["priority"], "P1")
        self.assertEqual(result["initial_triage_sla_minutes"], 15)

    def test_low_low_incident_classifies_as_p4(self):
        result = classify_incident("Low", "Low")
        self.assertEqual(result["priority"], "P4")
        self.assertEqual(result["initial_triage_sla_minutes"], 1440)

    def test_checklist_renders_playbook_phases(self):
        triage = classify_incident("High", "High")
        playbook = json.loads(PLAYBOOK.read_text(encoding="utf-8"))
        md = render_checklist(triage, playbook)
        self.assertIn("[Containment]", md)
        self.assertIn("P2", md)


if __name__ == "__main__":
    unittest.main()
