"""Test invariant lookup and document anchor checks."""

from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch


SUITE = Path(__file__).with_name("jfa-conformance-suite.py")


class RegistryAnchorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        spec = spec_from_file_location("jfa_conformance", SUITE)
        cls.suite = module_from_spec(spec)
        spec.loader.exec_module(cls.suite)
        cls.document = SUITE.with_name("janus-facing-architecture.md").read_text(
            encoding="utf-8"
        )

    def setUp(self):
        self.by_key = self.suite.key_sections(self.suite.parse_document(self.document))

    def test_normalizes_each_referenced_section_once(self):
        referenced = {entry.section for entry in self.suite.REGISTRY}
        with patch.object(self.suite, "normalize", wraps=self.suite.normalize) as normalize:
            result = self.suite.check_registry_anchors(self.by_key)

        self.assertTrue(result.ok, result.detail)
        self.assertCountEqual(
            [call.args[0] for call in normalize.call_args_list],
            [self.by_key[key]["text"] for key in referenced],
        )

    def test_reports_missing_sections_and_anchors_in_registry_order(self):
        self.assertTrue(self.suite.check_registry_anchors(self.by_key).ok)
        del self.by_key["intro"]
        lines = self.by_key["lines"]
        lines["text"] = lines["text"].replace("trust or faith", "trust or credit")

        result = self.suite.check_registry_anchors(self.by_key)

        self.assertFalse(result.ok)
        self.assertEqual(
            result.detail,
            "INTRO-janus: section 'intro' not found; "
            "INTRO-endogenous: section 'intro' not found; "
            "L9: anchor absent from section 'lines'",
        )


class InvariantLookupTests(unittest.TestCase):
    def run_suite(self, *args):
        return subprocess.run(
            [sys.executable, str(SUITE), *args], capture_output=True, text=True
        )

    def test_delegated_lookup_reports_registry_fields(self):
        result = self.run_suite("--explain", "REC-public-chain")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, "")
        lines = result.stdout.splitlines()
        self.assertIn("Invariant: REC-public-chain", lines)
        self.assertIn("Section: Terms", lines)
        self.assertIn("Enforcement: implementation", lines)
        self.assertRegex(result.stdout, r"(?m)^Anchor: \S")
        self.assertRegex(result.stdout, r"(?m)^Expected evidence: \S")

    def test_accepts_underscore_ids_as_written_in_go_test_names(self):
        canonical = self.run_suite("--explain", "REC-witness-minimum")
        self.assertEqual(canonical.returncode, 0, canonical.stderr)
        for invariant in ("REC_witness_minimum", "REC_witness-minimum"):
            with self.subTest(invariant=invariant):
                result = self.run_suite("--explain", invariant)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout, canonical.stdout)

    def test_list_and_lookup_label_the_same_registry_note(self):
        lookup = self.run_suite("--explain", "REC-public-chain")
        listing = self.run_suite("--list")
        self.assertEqual(lookup.returncode, 0, lookup.stderr)
        self.assertEqual(listing.returncode, 0, listing.stderr)
        note = next(
            line for line in lookup.stdout.splitlines() if line.startswith("Expected evidence: ")
        )
        lines = listing.stdout.splitlines()
        entry = next(i for i, line in enumerate(lines) if line.startswith("REC-public-chain "))
        self.assertEqual(lines[entry + 1].strip(), note)

    def test_lookup_reports_document_and_instrument_categories(self):
        for invariant, section, enforcement in (
            ("INTRO-janus", "Introduction", "document"),
            ("L10", "The Lines That Cannot Be Crossed", "instrument"),
        ):
            with self.subTest(invariant=invariant):
                result = self.run_suite("--explain", invariant)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn(f"Section: {section}", result.stdout.splitlines())
                self.assertIn(f"Enforcement: {enforcement}", result.stdout.splitlines())

    def test_unknown_id_reports_error_without_listing_registry(self):
        for invariant in ("NOT-REGISTERED", "rec-public-chain", "REC-public",
                          "REC_witness_minimum_UnfederatedLabel"):
            with self.subTest(invariant=invariant):
                result = self.run_suite("--explain", invariant)
                self.assertEqual(result.returncode, 1, result.stderr)
                self.assertEqual(result.stdout, "")
                self.assertIn(invariant, result.stderr)
                self.assertIn("--list", result.stderr)

    def test_lookup_skips_document_checks(self):
        with TemporaryDirectory() as directory:
            missing_document = Path(directory) / "missing.md"
            result = self.run_suite("--explain", "L1", "--doc", str(missing_document))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Invariant: L1", result.stdout.splitlines())
        self.assertIn("Section: The Lines That Cannot Be Crossed", result.stdout.splitlines())

    def test_lookup_requires_an_id(self):
        result = self.run_suite("--explain")
        self.assertEqual(result.returncode, 2)
        self.assertIn("--explain: expected one argument", result.stderr)

    def test_lookup_and_list_are_mutually_exclusive(self):
        result = self.run_suite("--list", "--explain", "L1")
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertIn("not allowed with argument --list", result.stderr)


CHECK_LINE = re.compile(r"^\[(PASS|FAIL)\] (\S+) ")
DELEGATED_LINE = re.compile(r"^\[(BOUND|DELEGATED):(\w+)\] +(\S+) ")


class JsonReportTests(unittest.TestCase):
    """--json reports the same checks, outcomes and bindings as the text report."""

    def run_both(self, *args):
        text = subprocess.run([sys.executable, str(SUITE), *args],
                              capture_output=True, text=True)
        machine = subprocess.run([sys.executable, str(SUITE), "--json", *args],
                                 capture_output=True, text=True)
        self.assertEqual(machine.returncode, text.returncode, machine.stderr)
        return text, machine, json.loads(machine.stdout)

    def assert_same_checks(self, text, report):
        expected = [(m.group(2), m.group(1) == "PASS")
                    for m in map(CHECK_LINE.match, text.stdout.splitlines()) if m]
        self.assertEqual([(c["id"], c["passed"]) for c in report["checks"]], expected)

    def assert_same_delegation(self, text, report):
        expected = [(m.group(3), m.group(2), m.group(1) == "BOUND")
                    for m in map(DELEGATED_LINE.match, text.stdout.splitlines()) if m]
        self.assertEqual(
            [(i["id"], i["binding"], i["status"] == "bound") for i in report["delegated"]],
            expected,
        )

    def test_passing_document(self):
        text, machine, report = self.run_both()
        self.assertEqual(machine.returncode, 0)
        self.assertEqual(report["format"], 1)
        self.assertEqual(report["mode"], "document")
        self.assertEqual(report["result"], "pass")
        self.assertEqual([c["id"] for c in report["checks"]],
                         ["D%d" % n for n in range(1, 10)])
        self.assertTrue(all(c["group"] == "document" and c["required"]
                            for c in report["checks"]))
        self.assert_same_checks(text, report)
        self.assert_same_delegation(text, report)
        self.assertTrue(all(i["status"] == "unbound" and i["citations"] == []
                            for i in report["delegated"]))
        self.assertEqual(report["notes"], [])

    def test_failing_document(self):
        document = SUITE.with_name("janus-facing-architecture.md").read_text(encoding="utf-8")
        with TemporaryDirectory() as directory:
            path = Path(directory) / "janus-facing-architecture.md"
            path.write_text(document.replace("AGPL-3.0-only", "AGPL-3.0-or-later"),
                            encoding="utf-8")
            text, machine, report = self.run_both("--doc", str(path))
        self.assertEqual(machine.returncode, 1)
        self.assertEqual(report["result"], "fail")
        self.assertEqual(report["target"], str(path))
        self.assert_same_checks(text, report)
        licensing = next(c for c in report["checks"] if c["id"] == "D5")
        self.assertFalse(licensing["passed"])
        self.assertEqual(licensing["detail"], "AGPL-3.0-only not stated")
        self.assertEqual(licensing["name"], "licensing stated (AGPL-3.0-only; no CC BY-SA)")

    def test_bindings_scan(self):
        with TemporaryDirectory() as directory:
            repo = Path(directory) / "impl"
            (repo / "record").mkdir(parents=True)
            (repo / "record" / "chain_test.go").write_text(
                "package record\n\nimport \"testing\"\n\n"
                "func TestInvariant_REC_public_chain_SharedHead(t *testing.T) {}\n"
                "func TestInvariant_L10_SwitchGate(t *testing.T) {}\n",
                encoding="utf-8",
            )
            text, machine, report = self.run_both("--bindings", str(repo))
        self.assertEqual(machine.returncode, 0, machine.stdout)
        self.assert_same_checks(text, report)
        self.assert_same_delegation(text, report)
        self.assertEqual([c["id"] for c in report["checks"] if c["group"] == "bindings"],
                         ["B1", "B2"])
        bound = next(i for i in report["delegated"] if i["id"] == "REC-public-chain")
        self.assertEqual(bound["status"], "bound")
        self.assertEqual(bound["citations"], [{
            "repo": "impl", "path": "record/chain_test.go",
            "test": "TestInvariant_REC_public_chain_SharedHead",
        }])
        self.assertEqual(report["notes"], [{
            "repo": "impl", "path": "record/chain_test.go",
            "test": "TestInvariant_L10_SwitchGate", "invariant": "L10",
        }])
        self.assertIn("record/chain_test.go TestInvariant_REC_public_chain_SharedHead",
                      text.stdout)

    def test_unregistered_citation_fails_the_scan(self):
        with TemporaryDirectory() as directory:
            repo = Path(directory)
            (repo / "x_test.go").write_text(
                "func TestInvariant_NOPE_Thing(t *testing.T) {}\n", encoding="utf-8")
            text, machine, report = self.run_both("--bindings", str(repo))
        self.assertEqual(machine.returncode, 1)
        self.assert_same_checks(text, report)
        unknown = next(c for c in report["checks"] if c["id"] == "B2")
        self.assertFalse(unknown["passed"])
        self.assertIn("TestInvariant_NOPE_Thing (x_test.go)", unknown["detail"])

    def test_project_warning_does_not_fail_the_run(self):
        with TemporaryDirectory() as directory:
            Path(directory, "OPEN-QUESTIONS.md").write_text(
                "## 1. A question\n\n**Status:** open\n**Inherits:** L1\n", encoding="utf-8")
            text, machine, report = self.run_both("--project", directory)
        self.assertEqual(machine.returncode, 0, machine.stdout)
        self.assertEqual(report["mode"], "project")
        self.assert_same_checks(text, report)
        warning = report["checks"][-1]
        self.assertEqual((warning["id"], warning["passed"], warning["required"]),
                         ("P5", False, False))
        self.assertEqual(report["delegated"], [])

    def test_errors_are_reported_as_json(self):
        with TemporaryDirectory() as directory:
            missing = str(Path(directory) / "missing.md")
            _, machine, report = self.run_both("--doc", missing)
        self.assertEqual(machine.returncode, 1)
        self.assertEqual(report["result"], "error")
        self.assertIn(missing, report["error"])
        self.assertEqual(report["checks"], [])

    def test_registry_views_reject_json(self):
        for args in (["--list"], ["--explain", "L1"]):
            with self.subTest(args=args):
                result = subprocess.run([sys.executable, str(SUITE), "--json", *args],
                                        capture_output=True, text=True)
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, "")
                self.assertIn("--json", result.stderr)


class ParseDocumentTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        spec = spec_from_file_location("jfa_conformance", SUITE)
        cls.suite = module_from_spec(spec)
        spec.loader.exec_module(cls.suite)

    def test_sections_nest_by_heading_level(self):
        sections = self.suite.parse_document(
            "# Title\n\n## A\n\n### A1\n\none\n\n### A2\n\n## B\n"
        )
        self.assertEqual(
            [(s["title"], s["level"], s["parent"]) for s in sections],
            [("Title", 1, None), ("A", 2, 0), ("A1", 3, 1), ("A2", 3, 1), ("B", 2, 0)],
        )
        self.assertEqual(sections[1]["subs"], ["A1", "A2"])
        self.assertIn("one", sections[1]["text"])
        self.assertNotIn("one", sections[4]["text"])

    def test_setext_title_leaves_the_section_it_closes(self):
        sections = self.suite.parse_document("# Title\n\n## A\n\nbody\n\nB\n---\n\nmore\n")
        title, a, b = sections
        self.assertEqual((b["title"], b["level"], b["parent"]), ("B", 2, 0))
        self.assertNotIn("B", a["text"])
        self.assertIn("B\n---\n", title["text"])
        self.assertIn("more", b["text"])


class LicensingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        spec = spec_from_file_location("jfa_conformance", SUITE)
        cls.suite = module_from_spec(spec)
        spec.loader.exec_module(cls.suite)
        cls.document = SUITE.with_name("janus-facing-architecture.md").read_text(
            encoding="utf-8"
        )

    def test_document_states_agpl_only_and_no_cc_by_sa(self):
        result = self.suite.check_licensing(self.document)
        self.assertTrue(result.ok, result.detail)

    def test_reports_a_cc_by_sa_statement(self):
        for statement in ("CC BY-SA 4.0", "Creative Commons Attribution-ShareAlike 4.0"):
            with self.subTest(statement=statement):
                result = self.suite.check_licensing(
                    f"{self.document}\nThe specification is licensed under {statement}.\n"
                )
                self.assertFalse(result.ok)
                self.assertIn("CC BY-SA stated", result.detail)

    def test_reports_a_missing_agpl_only_statement(self):
        document = self.document.replace("AGPL-3.0-only", "AGPL-3.0-or-later")
        result = self.suite.check_licensing(document)
        self.assertFalse(result.ok)
        self.assertEqual(result.detail, "AGPL-3.0-only not stated")


class CommentedOutBindingTests(unittest.TestCase):
    """A test inside a comment does not run, so it must not bind an invariant."""

    @classmethod
    def setUpClass(cls):
        spec = spec_from_file_location("jfa_conformance", SUITE)
        cls.suite = module_from_spec(spec)
        spec.loader.exec_module(cls.suite)

    def scan(self, name, source):
        with TemporaryDirectory() as directory:
            Path(directory, name).write_text(source, encoding="utf-8")
            citations, unknown = self.suite.scan_bindings(directory)
        return [c.test for c in citations], [c.test for c in unknown]

    def test_javascript_line_and_block_comments(self):
        active = "test('TestInvariant_L1_Active', () => {});\n"
        for commented in (
            "// test('TestInvariant_L2_Commented', () => {});\n",
            "  /* it('TestInvariant_L2_Commented', () => {}); */\n",
            "/*\n describe('TestInvariant_L2_Commented', () => {\n });\n*/\n",
            "/**\n * test('TestInvariant_L2_Commented', () => {});\n */\n",
        ):
            for source in (commented + active, active + commented):
                with self.subTest(source=source):
                    self.assertEqual(self.scan("chain.test.js", source),
                                     (["TestInvariant_L1_Active"], []))

    def test_go_block_comments(self):
        source = (
            "package record\n\n"
            "/*\nfunc TestInvariant_L2_Commented(t *testing.T) {}\n*/\n"
            "func TestInvariant_L1_Active(t *testing.T) {}\n"
            "// func TestInvariant_L3_Commented(t *testing.T) {}\n"
        )
        self.assertEqual(self.scan("chain_test.go", source),
                         (["TestInvariant_L1_Active"], []))

    def test_commented_unregistered_id_is_not_reported(self):
        source = "// test('TestInvariant_NOPE_Old', () => {});\ntest('TestInvariant_L1_A', () => {});\n"
        self.assertEqual(self.scan("x.spec.ts", source), (["TestInvariant_L1_A"], []))

    def test_comment_markers_inside_strings_are_not_comments(self):
        js = (
            "const url = 'https://example.org/*';\n"
            "test('TestInvariant_L1_AfterString', () => {});\n"
            "const glob = `src/**/x`; const end = '*/';\n"
            "it(\"TestInvariant_L3_AfterTemplate\", () => {});\n"
        )
        self.assertEqual(self.scan("strings.test.js", js),
                         (["TestInvariant_L1_AfterString",
                           "TestInvariant_L3_AfterTemplate"], []))
        go = (
            "package x\n\nvar raw = `C:\\dir\\` + \"/*\"\nvar r = '\"'\n"
            "func TestInvariant_L1_AfterRaw(t *testing.T) {}\n"
        )
        self.assertEqual(self.scan("strings_test.go", go),
                         (["TestInvariant_L1_AfterRaw"], []))

    def test_go_raw_string_ending_in_backslash_does_not_hide_a_comment(self):
        source = (
            "package x\n\nvar raw = `C:\\dir\\`\n"
            "/*\nfunc TestInvariant_L1_Dead(t *testing.T) {}\n*/\n"
        )
        self.assertEqual(self.scan("raw_test.go", source), ([], []))

    def test_unterminated_quote_ends_at_the_line_break(self):
        source = (
            "const page = <p>Don't</p>;\n"
            "// test('TestInvariant_L1_Dead', () => {});\n"
        )
        self.assertEqual(self.scan("page.test.jsx", source), ([], []))

    def test_cli_reports_commented_test_as_unbound(self):
        with TemporaryDirectory() as directory:
            Path(directory, "witness.test.js").write_text(
                "// test('TestInvariant_REC_public_chain_Old', () => {});\n", encoding="utf-8")
            result = subprocess.run([sys.executable, str(SUITE), "--bindings", directory],
                                    capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn("0 TestInvariant_ tests found", result.stdout)
        self.assertNotIn("[BOUND:implementation] REC-public-chain", result.stdout)
        self.assertRegex(result.stdout, r"(?m)^\[DELEGATED:implementation\] REC-public-chain ")


if __name__ == "__main__":
    unittest.main()
