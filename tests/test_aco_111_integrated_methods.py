"""Structural coverage for ACO 1.1.1's two assimilated method libraries."""

import re
import unittest
from pathlib import Path
from scripts.aco.skills import skill_registry_check, skill_search, skill_resolve
from scripts.aco.privacy import privacy_scan


ROOT = Path(__file__).resolve().parents[1]


class AssimilatedMethodTests(unittest.TestCase):
    def test_all_34_methods_registered_and_selectable(self):
        self.assertEqual(skill_registry_check()["status"], "valid")
        from scripts.aco.skills import load_skill_registry
        cards = [row for row in load_skill_registry()["skills"] if row.get("pack") == "aco-111"]
        self.assertEqual(len(cards), 34)
        for row in cards:
            with self.subTest(skill=row["skill_id"]):
                result = skill_resolve(row["skill_id"])
                self.assertTrue(result["selectable"])
                self.assertTrue((ROOT / result["body"]["method_ref"]).exists())
                self.assertTrue((ROOT / result["body"]["source_ref"]).exists())
                self.assertEqual(result["body"]["verification"]["behavioral_benchmark"], "not_yet_validated")

    def test_use_case_routing(self):
        samples = {
            "scientific debugging reproduce hypothesis experiment": "engineering.cc_debugging",
            "legacy characterization tests refactor": "engineering.welc_legacy_code",
            "interface variants component design options": "interface.variant",
            "color system contrast semantic tokens": "interface.better_colors",
            "type scale line height font typography": "interface.better_typography",
        }
        for prompt, expected in samples.items():
            with self.subTest(prompt=prompt):
                results = skill_search(prompt, limit=5)["results"]
                self.assertTrue(results)
                self.assertEqual(results[0]["skill_id"], expected)

    def test_narrow_public_source_privacy_gate(self):
        result = privacy_scan()
        self.assertEqual(result["status"], "passed")
        self.assertEqual(len(result["reviewed_public_upstream_findings"]), 15)

    def test_all_engineering_methods_have_native_procedures(self):
        self._check("aco-code-foundations", "ACO-ENGINEERING-METHODS.md", 19)

    def test_all_interface_methods_have_native_procedures(self):
        self._check("aco-interface-skills", "ACO-INTERFACE-METHODS.md", 15)

    def _check(self, skill, doc, expected):
        base = ROOT / "skills" / skill
        original_skills = sorted((base / "upstream" / "skills").glob("*/SKILL.md"))
        self.assertEqual(len(original_skills), expected)
        native = base / "references" / doc
        self.assertTrue(native.is_file())
        native_text = native.read_text()
        self.assertIn(doc, (base / "SKILL.md").read_text())
        names = [p.parent.name for p in original_skills]
        for name in names:
            with self.subTest(source=name):
                self.assertIn(f"(`{name}`)", native_text)
                self.assertTrue((base / "upstream" / "skills" / name / "SKILL.md").is_file())
        method_lines = re.findall(r"^\d+\. \*\*[^\n]+", native_text, re.M)
        self.assertEqual(len(method_lines), expected)


if __name__ == "__main__":
    unittest.main()
