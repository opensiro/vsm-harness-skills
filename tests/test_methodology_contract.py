from pathlib import Path
import importlib.util
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "assess-vsm-harness"


class MethodologyContractTests(unittest.TestCase):
    def text(self, relative: str) -> str:
        return (ROOT / relative).read_text(encoding="utf-8")

    def test_version_surfaces_match_methodology_version(self):
        version = (SKILL / "VERSION").read_text(encoding="utf-8").strip()
        self.assertEqual(version, "0.3.10")
        for relative in (
            "skills/assess-vsm-harness/SKILL.md",
            "skills/assess-vsm-harness/references/autonomy-states.md",
            "skills/assess-vsm-harness/references/assessment-format.md",
            "SYNTHESIS.md",
        ):
            self.assertIn(f"**Methodology version:** {version}", self.text(relative), relative)
        self.assertIn(f"Methodology: {version}", self.text("VERSIONING.md"))
        self.assertIn(f"## {version} —", self.text("skills/assess-vsm-harness/CHANGELOG.md"))

    def test_negative_state_calibration_clarifies_without_changing_threshold(self):
        states = self.text("skills/assess-vsm-harness/references/autonomy-states.md")
        skill = self.text("skills/assess-vsm-harness/SKILL.md")
        fmt = self.text("skills/assess-vsm-harness/references/assessment-format.md")
        guide = self.text("skills/assess-vsm-harness/references/negative-state-calibration.md")
        self.assertIn("bounded", states)
        self.assertIn("Hypothetical", states)
        self.assertIn("negative-state adjudication", skill)
        self.assertIn("No additional mandatory artifact field", fmt)
        self.assertIn("plausible first-party paths checked", guide)
        self.assertIn("same-ref", guide)
        for name in ("ndx.md", "maki.md", "sharpcoder.md", "plank.md", "ghostycode.md", "pi-rs.md"):
            self.assertIn(name, guide)

    def test_negative_state_calibration_retains_three_part_absence_scope(self):
        fmt = self.text("skills/assess-vsm-harness/references/assessment-format.md")
        for part in ("### Absence scope", "- Surfaces inspected:", "- Plausible first-party paths checked:", "- Why no material first-party path remains:"):
            self.assertIn(part, fmt)
        guide = self.text("skills/assess-vsm-harness/references/negative-state-calibration.md")
        self.assertIn("Profile 0.2.4", guide)

    def test_parent_mode_publication_boundary_is_explicit(self):
        text = self.text("skills/assess-vsm-harness/references/autonomy-states.md")
        self.assertIn("**S3, S4, or S5 only.**", text)
        self.assertIn("**S1:** `P` is not published.", text)
        self.assertIn("**S2:** `P` is not published.", text)
        self.assertIn("**S3:** `P`, `A(P)`, and `C(P)` are permitted", text)
        self.assertIn("**S3*:** parent-mode notation is not published in the `0.3.x` line", text)
        self.assertIn("**S4:** `P`, `A(P)`, and `C(P)` are permitted", text)
        self.assertIn("**S5:** parent governance is the canonical `P` case", text)
        self.assertIn("This boundary is methodological, not ontological.", text)

    def test_parent_modes_are_not_described_as_a_maturity_ladder(self):
        text = self.text("skills/assess-vsm-harness/references/autonomy-states.md")
        self.assertIn("not maturity levels", text)
        self.assertIn("multi-mode capability notation", text)
        self.assertNotIn("— < C < P < A", text)

    def test_assessment_format_only_documents_parent_modes_for_s3_s4_s5(self):
        text = self.text("skills/assess-vsm-harness/references/assessment-format.md")
        self.assertIn("valid only for S3, S4, and S5", text)
        self.assertIn("S1 and S2 do not publish `P`", text)
        self.assertIn("S3* does not publish the parent modifier in `0.3.x`", text)
        self.assertIn("S5 is the canonical parent-governed case", text)
        for function in ("S3", "S4", "S5"):
            self.assertIn(f"For `{function}=P`", text)
            self.assertIn(f"`{function}=A(P)`", text)
            self.assertIn(f"`{function}=C(P)`", text)

    def test_synthesis_keeps_parent_mode_unweighted(self):
        text = self.text("SYNTHESIS.md")
        self.assertIn("A(P)   → base A, parent yes", text)
        self.assertIn("C(P)   → base C, parent yes", text)
        self.assertIn("parent-mode presence", text)
        self.assertIn("never converted to fractional weights", text)

    def test_skill_explicitly_rejects_parent_publication_for_s1_s2_s3star(self):
        text = self.text("skills/assess-vsm-harness/SKILL.md")
        self.assertIn(
            "Methodology `0.3.x` does not apply `(P)` or standalone `P` to S1, S2, or S3*.",
            text,
        )
        self.assertIn("**S1:** no `P` publication state.", text)
        self.assertIn("**S2:** no `P` publication state.", text)
        self.assertIn("**S3*:** no parent-mode modifier in the `0.3.x` line.", text)
        self.assertIn("**S3:** parent mode is an explicit supervisory/current-control exception.", text)
        self.assertIn("**S4:** parent mode is an explicit adaptation exception.", text)
        self.assertIn("**S5:** parent governance is the canonical `P` case", text)

    def test_033_reproducibility_surfaces_are_explicit(self):
        skill = self.text("skills/assess-vsm-harness/SKILL.md")
        fmt = self.text("skills/assess-vsm-harness/references/assessment-format.md")
        self.assertIn("bundled Profile for this methodology is **v0.2.4**", skill)
        self.assertIn("### Absence scope", fmt)
        self.assertIn("Plausible first-party paths checked", fmt)
        self.assertIn("| Mode | Decisive owner | Trigger | Closure | Evidence |", fmt)
        self.assertIn("check_assessment_contract.py", skill)


    def test_035_boundary_reachability_contract_is_explicit(self):
        skill = self.text("skills/assess-vsm-harness/SKILL.md")
        fmt = self.text("skills/assess-vsm-harness/references/assessment-format.md")
        checker_path = ROOT / "scripts" / "check_assessment_contract.py"
        spec = importlib.util.spec_from_file_location("assessment_contract_checker_035", checker_path)
        self.assertIsNotNone(spec)
        checker = importlib.util.module_from_spec(spec)
        assert spec.loader is not None
        spec.loader.exec_module(checker)
        self.assertIn("Repository co-location is not enough", skill)
        self.assertIn("Credited operating / distribution surfaces", fmt)
        self.assertIn("Adjacent first-party surfaces excluded from ownership", fmt)
        self.assertIn("Boundary reachability", fmt)
        self.assertIn("0.3.5", checker.SUPPORTED)
        self.assertIn("0.3.6", checker.SUPPORTED)
        self.assertIn("0.3.6", checker.BOUNDARY_METHODS)
        self.assertIn("0.3.7", checker.SUPPORTED)
        self.assertIn("0.3.7", checker.BOUNDARY_METHODS)
        self.assertIn("0.3.8", checker.SUPPORTED)
        self.assertIn("0.3.8", checker.BOUNDARY_METHODS)
        self.assertIn("0.3.9", checker.SUPPORTED)
        self.assertIn("0.3.9", checker.BOUNDARY_METHODS)
        self.assertIn("0.3.10", checker.SUPPORTED)
        self.assertIn("0.3.10", checker.BOUNDARY_METHODS)
        self.assertEqual(len(checker.BOUNDARY_035), 2)

    def test_039_s1_calibration_distinguishes_configuration_from_construction(self):
        states = self.text("skills/assess-vsm-harness/references/autonomy-states.md")
        skill = self.text("skills/assess-vsm-harness/SKILL.md")
        changelog = self.text("skills/assess-vsm-harness/CHANGELOG.md")
        self.assertIn("## S1: autonomous runtime vs. developer composition", states)
        self.assertIn("S1 ownership calibration:", skill)
        self.assertIn("Do not downgrade `S1=A` to `C` solely", skill)
        self.assertIn("Merely instantiating or configuring an already implemented autonomous agent", states)
        self.assertIn("exact missing autonomous owner", states)
        self.assertIn("Generic graph/tool/LLM APIs alone", states)
        self.assertIn("source-proven", states)
        self.assertIn("Profile `0.2.4`", changelog)
        self.assertIn("not** a mandatory mass reassessment", changelog)

    def test_039_s1_examples_are_non_gold_and_cover_three_cases(self):
        states = self.text("skills/assess-vsm-harness/references/autonomy-states.md")
        scenarios = states.split("### Non-gold S1 contrast scenarios", 1)[1].split("## S2 constructor threshold", 1)[0]
        self.assertIn("evidence questions, not preapproved state labels", scenarios)
        for phrase in ("Autonomous agent nested in an authored workflow",
                       "Constructor-only path",
                       "Unresolved, broken, or adjacent agent runtime"):
            self.assertIn(phrase, scenarios)
        self.assertIn("existing `?`, bounded absence, or exclusion", scenarios)
        self.assertIn("not automatically qualify for `C` or `A`", scenarios)

    def test_034_oracle_parses_s3star_separately(self):
        checker_path = ROOT / "scripts" / "check_assessment_contract.py"
        spec = importlib.util.spec_from_file_location("assessment_contract_checker", checker_path)
        self.assertIsNotNone(spec)
        checker = importlib.util.module_from_spec(spec)
        assert spec.loader is not None
        spec.loader.exec_module(checker)
        text = "\n".join((
            "## S1 — Operations",
            "## S2 — Coordination",
            "## S3 — Inside-and-now control",
            "## S3* — Complementary audit",
            "## S4 — Outside-and-then intelligence",
            "## S5 — Policy and identity",
        ))
        self.assertEqual(
            set(checker.sections(text)),
            {"s1", "s2", "s3", "s3_star", "s4", "s5"},
        )

    def test_release_tracking_is_persistent_and_changelog_driven(self):
        workflow = self.text(".github/workflows/publish-methodology.yml")
        publisher = self.text("scripts/publish_methodology_release.py")
        versioning = self.text("VERSIONING.md")
        for version in ("0.2.0", "0.3.0", "0.3.1"):
            self.assertIn(version, workflow)
        self.assertIn("skills/assess-vsm-harness/VERSION", workflow)
        self.assertIn("workflow_dispatch:", workflow)
        self.assertIn("CHANGELOG", publisher)
        self.assertIn("## Release tracking", versioning)


if __name__ == "__main__":
    unittest.main()
