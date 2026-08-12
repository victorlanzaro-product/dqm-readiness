import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "skills" / "dqm-readiness" / "scripts" / "dqm_gate.py"
SPEC = importlib.util.spec_from_file_location("dqm_gate", MODULE_PATH)
dqm_gate = importlib.util.module_from_spec(SPEC)
assert SPEC.loader
SPEC.loader.exec_module(dqm_gate)


class DqmGateTests(unittest.TestCase):
    def setUp(self):
        example = ROOT / "examples" / "notificacao-vencimento" / "readiness.json"
        self.data = json.loads(example.read_text(encoding="utf-8"))

    def test_valid_example(self):
        self.assertEqual([], dqm_gate.validate(self.data))

    def test_blocking_gate_requires_blocked_verdict(self):
        self.data["gates"][0]["status"] = "BLOQUEIO"
        self.data["gates"][0]["actions"] = [{
            "id": "ACT-999",
            "description": "Resolver",
            "owner": "Produto",
            "expectedEvidence": "Decisão registrada"
        }]
        errors = dqm_gate.validate(self.data)
        self.assertTrue(any("verdict inconsistente" in error for error in errors))

    def test_missing_gate_fails(self):
        self.data["gates"].pop()
        errors = dqm_gate.validate(self.data)
        self.assertTrue(any("gates ausentes" in error for error in errors))

    def test_discovery_cannot_hide_known_blocker(self):
        self.data["verdict"] = "EM_DESCOBERTA"
        self.data["gates"][0]["status"] = "BLOQUEIO"
        self.data["gates"][0]["actions"] = [{
            "id": "ACT-998",
            "description": "Clarificar o problema",
            "owner": "Produto",
            "expectedEvidence": "Problema registrado"
        }]
        errors = dqm_gate.validate(self.data)
        self.assertTrue(any("esperado BLOQUEADO" in error for error in errors))

    def test_qualification_requires_action(self):
        self.data["gates"][-1]["actions"] = []
        errors = dqm_gate.validate(self.data)
        self.assertTrue(any("exige ao menos uma ação" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
