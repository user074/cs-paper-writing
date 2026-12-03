"""Tests for skills/cs-paper-writing/scripts/paper_lint.py. Run: python3 -m unittest discover tests"""
import json
import os
import re
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL = os.path.join(ROOT, "skills", "cs-paper-writing")
LINT = os.path.join(SKILL, "scripts", "paper_lint.py")
FIX = os.path.join(ROOT, "tests", "fixtures")


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def run(*args):
    proc = subprocess.run([sys.executable, LINT, *args, "--format", "json"], capture_output=True, text=True)
    return proc.returncode, json.loads(proc.stdout)


class TestPaperLint(unittest.TestCase):
    def test_flawed_paper_flags_expected_categories(self):
        _, out = run(os.path.join(FIX, "flawed.tex"))
        cats = {f["category"] for f in out["findings"]}
        for expected in ["throat-clearing", "generic-prose", "vague-quantifier", "nominalization",
                         "anonymity", "leftover", "caption", "table", "citation", "typo",
                         "hedge-stacking", "terminology", "latex", "fancy-word", "opinion",
                         "negative-form", "misused-word"]:
            self.assertIn(expected, cats)
        self.assertEqual(len(out["files"]), 2, "should follow \\input")

    def test_comments_and_math_are_ignored(self):
        _, out = run(os.path.join(FIX, "flawed.tex"))
        lines = {(os.path.basename(f["file"]), f["line"]) for f in out["findings"] if f["category"] == "leftover"}
        self.assertNotIn(("flawed.tex", 5), lines, "TODO inside a % comment must be ignored")
        eq = [f for f in out["findings"] if f["line"] == 21]
        self.assertEqual(eq, [], "text inside equation environments must be ignored")

    def test_phrases_wrapped_across_lines(self):
        _, out = run(os.path.join(FIX, "wrapped.tex"))
        got = {(f["category"], f["line"]) for f in out["findings"]}
        self.assertIn(("throat-clearing", 4), got)
        self.assertIn(("nominalization", 5), got)
        self.assertIn(("typo", 9), got)

    def test_camera_ready_skips_anonymity(self):
        _, out = run(os.path.join(FIX, "flawed.tex"), "--camera-ready")
        self.assertFalse(any(f["category"] == "anonymity" for f in out["findings"]))

    def test_clean_paper_has_no_warnings(self):
        code, out = run(os.path.join(FIX, "clean.tex"), "--min-severity", "warning", "--strict")
        self.assertEqual(out["findings"], [])
        self.assertEqual(code, 0)

    def test_strict_exit_code(self):
        code, _ = run(os.path.join(FIX, "flawed.tex"), "--strict")
        self.assertEqual(code, 1)


class TestSkillPackage(unittest.TestCase):
    def test_frontmatter(self):
        text = read(os.path.join(SKILL, "SKILL.md"))
        m = re.match(r"^---\nname: ([a-z0-9-]+)\ndescription: (.+?)\n---\n", text, re.S)
        self.assertIsNotNone(m, "SKILL.md must start with name/description frontmatter")
        self.assertEqual(m.group(1), "cs-paper-writing")
        self.assertLessEqual(len(m.group(2)), 1024)

    def test_referenced_files_exist(self):
        """Every backticked path in SKILL.md and the references resolves to a real file."""
        docs = [os.path.join(SKILL, "SKILL.md")]
        for root, _dirs, files in os.walk(os.path.join(SKILL, "references")):
            docs += [os.path.join(root, f) for f in files if f.endswith(".md")]
        pat = re.compile(r"`((?:references/|assets/|scripts/|examples/)?[\w./-]+\.(?:md|tex|py))`")
        for doc in docs:
            for rel in set(pat.findall(read(doc))):
                if "/" not in rel and not os.path.exists(os.path.join(os.path.dirname(doc), rel)):
                    # bare names refer to sibling reference files
                    rel = "references/" + rel
                candidates = [os.path.join(SKILL, rel), os.path.join(SKILL, os.path.basename(rel)), os.path.join(SKILL, "references", rel),
                              os.path.join(os.path.dirname(doc), rel)]
                self.assertTrue(any(os.path.isfile(c) for c in candidates), f"{doc}: missing {rel}")

    def test_elements_of_style_is_core(self):
        text = read(os.path.join(SKILL, "SKILL.md"))
        self.assertIn("references/elements-of-style.md", text)
        self.assertIn("Elements of Style", text.split("\n---\n", 1)[0], "description should mention it")


if __name__ == "__main__":
    unittest.main()
