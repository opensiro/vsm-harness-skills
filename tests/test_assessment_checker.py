"""Synthetic fixtures exercise structure only. No corpus labels are test oracles."""
import io
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from scripts import check_assessment_contract as checker


def fixture(**overrides):
    states = dict(s1="A", s2="C", s3="A(P)", s3_star="A", s4="—", s5="?")
    states.update(overrides)
    lines = ["---", "assessment_procedure_version: 0.3.8", "status: included"]
    lines.extend(f"autonomy_{k}: {v}" for k, v in states.items())
    lines.extend(["---", "# Example", "## Review boundary"])
    lines.extend(f"- {label}: shipped" for label in checker.BOUNDARY_035)
    lines.extend(["## Repository architecture", "CLI", "## Operational model", "Run jobs"])
    for key, title in checker.FUNCTIONS:
        state = states[key]
        lines.extend([f"## {title} — example", f"- State: {state}"])
        lines.extend(f"- {label}: example" for label in checker.COMMON if label != "State")
        if state == "—":
            lines.append(f"### Absence scope — {title}")
            lines.extend(f"- {label}: inspected" for label in checker.ABSENCE)
        elif state in checker.POSITIVE:
            lines.append("- Boundary reachability: reachable")
            lines.extend(f"- {label}: witness" for label in checker.EXTRA.get(key, ()))
        if state in checker.COMPOSITE:
            lines.extend([
                "| Mode | Decisive owner | Trigger | Closure | Evidence |",
                "| --- | :--- | --- | ---: | --- |",
                f"| Base (`{state[0]}`) | actor | event | effect | source |",
                r"| Parent (`P`) | owner | event | x \| y | proof |",
            ])
    lines.extend(["## Recursion", "Workspace", "## Variety and escalation", "Handoff",
                  "## Evidence gaps", "No records"])
    return "\n".join(lines) + "\n"


class CompletionTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / "example.md"
        self.text = fixture()

    def inspect(self, text):
        self.path.write_text(text, encoding="utf-8")
        return checker.inspect_file(self.path)

    def rejected(self, text, reason):
        errors, _, skipped = self.inspect(text)
        self.assertIsNone(skipped)
        self.assertIn(reason, "\n".join(errors))

    def test_controls(self):
        for text in (self.text, fixture(s3="C(P)", s4="P", s5="A(P)"),
                     self.text.replace("Evidence: example", "Evidence:\n  - [source](https://example.org)"),
                     self.text.replace("0.3.8", "0.3.3").replace("- Boundary reachability: reachable", ""),
                     self.text.replace("\n", "\r\n")):
            with self.subTest(text=text[:50]):
                self.assertEqual(self.inspect(text), ([], [], None))
                self.assertEqual(checker.check(self.path), [])

    def test_blank_or_placeholder_field_does_not_borrow_next_line(self):
        for value in ("", " \t ", "`...`", "…", "TODO", "TBD", "<!-- pending -->", "\n  - Basis: copied"):
            with self.subTest(value=value):
                self.rejected(self.text.replace("Evidence: example", f"Evidence:{value}", 1),
                              "S1 missing/non-substantive 'Evidence:'")

    def test_other_required_values(self):
        for label, old in [("Plausible first-party paths checked", "inspected"),
                           ("Distinct S1 units", "witness"),
                           ("Boundary reachability", "reachable"),
                           ("Credited operating / distribution surfaces", "shipped")]:
            with self.subTest(label=label):
                self.rejected(self.text.replace(f"{label}: {old}", f"{label}:", 1), f"'{label}:'")

    def test_absence_evidence_must_be_in_scope(self):
        self.rejected(self.text.replace("### Absence scope — S4", "### Absence scope\n### Other"),
                      "'Surfaces inspected:'")

    def test_separate_function_and_audit_sections(self):
        self.assertEqual(set(checker.sections(self.text)),
                         {"s1", "s2", "s3", "s3_star", "s4", "s5"})
        for title in ("S3", "S3*", "Review boundary"):
            with self.subTest(title=title):
                self.rejected(self.text + f"## {title}\n", f"duplicate ## {title} section")

    def test_unrelated_section_cannot_supply_missing_field(self):
        text = self.text.replace("## S5 — example", "## S5 — example\n## Outside")
        self.rejected(text, "S5 missing/non-substantive 'Function:'")

    def test_fenced_example_is_ignored(self):
        self.assertEqual(self.inspect(self.text + "```md\n## S3* — example\n```\n"), ([], [], None))
        self.rejected(self.text.replace("- Evidence: example", "```\n- Evidence: example\n```", 1),
                      "'Evidence:'")

    def test_matrix_cells_and_rows(self):
        for old, new, error in [
            ("actor | event", "   | event", "Base (`A`) Decisive owner"),
            ("owner | event", "owner | ...", "Parent (`P`) Trigger"),
            (r"x \| y", " ", "Parent (`P`) Closure"),
            ("proof |", "TODO |", "Parent (`P`) Evidence"),
            ("proof |", "proof | more |", "five-cell Parent"),
            ("| Parent", "\n| Parent", "five-cell Parent"),
            ("| Base (`A`)", "| Base (`C`)", "five-cell Base"),
            ("| --- | :---", "| --- | invalid", "matrix separator"),
            ("proof |", "proof |\n| Parent (`P`) | a | b | c | d |", "extra mode matrix row"),
        ]:
            with self.subTest(old=old, new=new):
                self.rejected(self.text.replace(old, new, 1), error)

    def test_parent_mode_publication_boundary(self):
        for key in ("s1", "s2", "s3_star"):
            for state in ("P", "A(P)", "C(P)"):
                with self.subTest(key=key, state=state):
                    self.rejected(fixture(**{key: state}), "cannot publish")

    def test_exclusion_requires_body_preserves_historical_positive_warning(self):
        header = "---\nassessment_procedure_version: 0.3.8\nstatus: excluded-no-agentic-vsm\n"
        for body in ("", "# Name\n## Reason\n", "<!-- pending -->", "TODO"):
            self.rejected(header + "---\n" + body, "missing exclusion body")
        self.assertEqual(self.inspect(header + "---\nNo operational agent."), ([], [], None))
        errors, warnings, _ = self.inspect(header + "autonomy_s1: C\n---\nOnly a constructor.")
        self.assertFalse(errors)
        self.assertIn("positive states on excluded", warnings[0])

    def test_descriptive_headings_are_advisory(self):
        text = self.text.replace("## Operational model\n", "").replace("No records", "")
        errors, warnings, _ = self.inspect(text)
        self.assertEqual(errors, [])
        self.assertEqual(len(warnings), 2)
        self.assertIn("Operational model", warnings[0])
        self.assertIn("Evidence gaps", warnings[1])

    def test_multiple_states_never_silently_pick_first(self):
        for state in ("A", "C", "P", "?"):
            with self.subTest(state=state):
                text = self.text.replace("- State: A\n", f"- State: A\n- State: {state}\n", 1)
                self.rejected(text, "S1 repeats 'State:'")

    def test_repeated_descriptive_field_warns_within_one_function(self):
        text = self.text.replace("- Evidence: example", "- Evidence: example\n- Evidence: source", 1)
        errors, notes, skip = self.inspect(text)
        self.assertEqual((errors, skip), ([], None))
        self.assertEqual(len(notes), 1)
        self.assertIn("S1 repeats 'Evidence:'", notes[0])

    def test_excluded_state_checked_only_if_supplied(self):
        header = "---\nassessment_procedure_version: 0.3.8\nstatus: excluded-no-agentic-vsm\n"
        self.rejected(header + "autonomy_s4: X\n---\nNo agent.", "unsupported state")
        self.rejected(header + "autonomy_s4: —\n---\nNo agent.\n## S4\n- State: A\n",
                      "State differs from frontmatter")
        self.assertEqual(self.inspect(header + "---\nNo agent."), ([], [], None))

    def test_origin_pair_may_differ_from_current_version_or_be_unknown(self):
        profile = "generated_profile_version: 0.2.3\n"
        procedure = "generated_assessment_procedure_version: 0.3.5\n"
        for incomplete in (profile, procedure, profile + "generated_assessment_procedure_version: \n"):
            self.rejected(self.text.replace("status:", incomplete + "status:"), "incomplete generation")
        self.assertEqual(self.inspect(self.text.replace("status:", profile + procedure + "status:")),
                         ([], [], None))
        self.assertEqual(self.inspect(self.text), ([], [], None))

    def test_suspicious_commit_links_warn_including_negative_evidence(self):
        for length in (59, 97):
            with self.subTest(length=length):
                url = f"https://github.com/org/repo/blob/{'a' * length}/src/main.py#L5"
                text = self.text.replace("## S4 — example", f"## S4 — example\n[proof]({url})")
                errors, notes, skip = self.inspect(text)
                self.assertEqual((errors, skip), ([], None))
                self.assertEqual(len(notes), 1)
                self.assertIn(f"{length}-digit", notes[0])
                self.assertIn(url, notes[0])

    def test_other_commits_branches_and_fenced_data_are_not_malformed_pins(self):
        links = [f"[past](https://github.com/org/repo/tree/{ref})"
                 for ref in ("b" * 40, "c" * 64, "abc1234", "main", "release-1", "f" * 42 + "-test")]
        links.append("~~~md\nhttps://github.com/org/repo/blob/" + "a" * 59 + "/a.py\n~~~\n")
        self.assertEqual(self.inspect(self.text + "\n".join(links)), ([], [], None))

    def test_malformed_header_or_proposed_status(self):
        self.rejected(self.text.replace("\n---\n", "\n", 1), "frontmatter")
        self.rejected(self.text.replace("status: included", "status: included\nstatus: included"),
                      "frontmatter")
        self.rejected(self.text.replace("status: included", "status: proposed"), "canonical status")

    def test_0310_supported_and_exact_version_checked(self):
        self.path.write_text(self.text.replace("0.3.8", "0.3.10"), encoding="utf-8")
        self.assertEqual(checker.inspect_file(self.path, expected="0.3.10"), ([], [], None))
        self.assertIn("expected Methodology 0.3.9", "\n".join(checker.inspect_file(self.path, expected="0.3.9")[0]))
        self.assertEqual(checker.inspect_file(self.path)[2], None)

    def test_cli_counts_distinguish_skips_and_exact_version_mismatch(self):
        old = self.path.with_name("old.md")
        old.write_text(self.text.replace("0.3.8", "0.3.1"), encoding="utf-8")
        self.path.write_text(self.text, encoding="utf-8")
        for args, code, summary in [
            ([old], 0, "passed=0 failed=0 skipped=1"),
            ([self.path, old], 0, "passed=1 failed=0 skipped=1"),
            (["--expect-methodology", "0.3.8", self.path], 0, "passed=1 failed=0 skipped=0"),
            (["--expect-methodology", "0.3.9", self.path, old], 1, "passed=0 failed=2 skipped=0"),
        ]:
            with self.subTest(args=args), redirect_stdout(io.StringIO()) as out, redirect_stderr(io.StringIO()):
                self.assertEqual(checker.main(list(map(str, args))), code)
                self.assertIn(summary, out.getvalue())


if __name__ == "__main__":
    unittest.main()
