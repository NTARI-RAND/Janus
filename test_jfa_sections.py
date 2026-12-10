"""Regression tests for document structure in the JFA conformance CLI."""

from pathlib import Path
import re
from shutil import copyfile
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


ROOT = Path(__file__).resolve().parent
DOCUMENT = (ROOT / "janus-facing-architecture.md").read_text(encoding="utf-8")
LINES_HEADING = "### The Lines That Cannot Be Crossed\n"
REFERENCES_HEADING = "\n## References\n"


def inside_the_standard(text):
    """Return the document with text added at the end of The Standard."""
    return DOCUMENT.replace(REFERENCES_HEADING, f"\n{text}{REFERENCES_HEADING}", 1)


class RequiredSectionTests(unittest.TestCase):
    def run_suite(self, document):
        with TemporaryDirectory() as directory:
            fixture = Path(directory) / "instrument.md"
            fixture.write_text(document, encoding="utf-8")
            copyfile(ROOT / "OPEN-QUESTIONS.md", fixture.with_name("OPEN-QUESTIONS.md"))
            return subprocess.run(
                [sys.executable, str(ROOT / "jfa-conformance-suite.py"),
                 "--doc", str(fixture)],
                capture_output=True, text=True, timeout=5,
            )

    def test_duplicate_required_headings_fail_conformance(self):
        for document, expected_title in (
            (f"{DOCUMENT}\n## Introduction\n", "introduction"),
            (f"{DOCUMENT}\n## **REFERENCES**\n", "references"),
            (inside_the_standard("### Terms\n"), "terms"),
        ):
            with self.subTest(expected_title=expected_title):
                result = self.run_suite(document)
                self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
                self.assertRegex(
                    result.stdout,
                    rf"(?m)^\[FAIL\] D1 .*duplicate required sections: {expected_title}$",
                )

    def test_supplementary_headings_are_allowed(self):
        document = inside_the_standard("### Why This Matters\n\n#### Terms\n")
        result = self.run_suite(f"{document}\n## Why This Matters\n\n### Introduction\n")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("[PASS] D1 ", result.stdout)

    def test_duplicate_headings_in_indented_and_setext_forms_fail(self):
        for document, expected in (
            (inside_the_standard("   ### Record Layer\n"), "record layer"),
            (f"{DOCUMENT}\n\n**REFERENCES**\n----------\n", "references"),
            (f"{DOCUMENT}\n\nThe\nStandard\n---\n", "the standard"),
        ):
            with self.subTest(expected=expected):
                result = self.run_suite(document)
                self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
                self.assertRegex(
                    result.stdout,
                    rf"(?m)^\[FAIL\] D1 .*duplicate required sections: {expected}$",
                )

    def test_required_sections_can_use_indented_or_setext_headings(self):
        document = DOCUMENT.replace("## Introduction\n", "  ## Introduction\n", 1)
        document = document.replace("\n## The Standard\n", "\nThe Standard\n----\n", 1)
        document = document.replace("### Record Layer\n", "   ### Record Layer\n", 1)
        result = self.run_suite(document)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_required_sections_must_sit_directly_inside_their_parent(self):
        for document, diagnostic in (
            (DOCUMENT.replace(LINES_HEADING, "## The Lines That Cannot Be Crossed\n", 1),
             "missing sections: the lines that cannot be crossed"),
            (DOCUMENT.replace("### Terms\n", "#### Terms\n", 1),
             "missing sections: terms$"),
        ):
            with self.subTest(diagnostic=diagnostic):
                result = self.run_suite(document)
                self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
                self.assertRegex(result.stdout, rf"(?m)^\[FAIL\] D1 .*{diagnostic}")

    def test_fenced_examples_do_not_count_as_sections_or_tiers(self):
        for opener, shorter, closer in (
            ("````markdown", "```", "````"),
            ("~~~markdown", "~~", "~~~"),
        ):
            with self.subTest(opener=opener):
                example = (
                    f"\n{opener}\n## References\n### Record Layer\n#### Example Tier\n"
                    f"{shorter}\nIntroduction\n---\n{closer}\n"
                )
                document = DOCUMENT.replace("### Record Layer\n",
                                            "### Record Layer\n" + example, 1)
                result = self.run_suite(document)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assertIn("[PASS] D1 ", result.stdout)
                self.assertIn("[PASS] D2 ", result.stdout)

    def test_numbered_examples_do_not_count_as_binding_lines(self):
        for opener, shorter, closer in (
            ("````markdown", "```", "````"),
            ("~~~~markdown", "~~~", "~~~~"),
        ):
            with self.subTest(opener=opener):
                example = (
                    f"\n{opener}\n1. Example only\n{shorter}\n"
                    f"2. Still an example\n{closer}\n"
                )
                document = DOCUMENT.replace(LINES_HEADING, LINES_HEADING + example, 1)
                result = self.run_suite(document)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assertIn("[PASS] D3 ", result.stdout)

    def test_fenced_number_cannot_replace_the_twelfth_binding_line(self):
        for fence in ("```", "~~~"):
            with self.subTest(fence=fence):
                example = f"{fence}text\n12. Example only\n{fence}"
                document, count = re.subn(r"(?m)^12\. .+$", lambda _: example,
                                          DOCUMENT, count=1)
                self.assertEqual(count, 1)
                result = self.run_suite(document)
                self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
                self.assertRegex(result.stdout, r"(?m)^\[FAIL\] D3 ")

    def test_missing_and_reordered_required_headings_still_fail(self):
        without_intro = DOCUMENT.replace("## Introduction\n", "## Supplement\n", 1)
        for document, diagnostic in (
            (without_intro, "missing sections: introduction"),
            (without_intro + "\n## Introduction\n", "sections out of order:"),
            (DOCUMENT.replace("### Terms\n", "### Glossary\n", 1), "missing sections: terms"),
        ):
            with self.subTest(diagnostic=diagnostic):
                result = self.run_suite(document)
                self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
                self.assertRegex(result.stdout, rf"(?m)^\[FAIL\] D1 .*{diagnostic}")


if __name__ == "__main__":
    unittest.main()
