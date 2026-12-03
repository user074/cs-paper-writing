#!/usr/bin/env python3
"""paper_lint.py - a lightweight linter for CS conference papers written in LaTeX.

Flags mechanical violations of The Elements of Style (the skill's core) and of
LaTeX hygiene, naming the principle each finding breaks:
throat-clearing, nominalizations, vague quantifiers, machine-sounding phrases,
hedge stacking, missing non-breaking spaces before references, citations used
as nouns, table/figure caption placement, vertical rules, leftover TODOs,
anonymization risks, long paragraphs, undefined acronyms, and inconsistent
names for "our method".

Standard library only (Python 3.8+). It reports; it never edits files.

Usage:
    python3 paper_lint.py main.tex            # follows \\input / \\include
    python3 paper_lint.py paper_dir/          # scans every .tex file recursively
    python3 paper_lint.py main.tex --camera-ready --format json
    python3 paper_lint.py main.tex --min-severity warning
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass

SEVERITIES = {"info": 0, "warning": 1, "error": 2}


# The Elements of Style principle (see references/elements-of-style.md) behind each category.
PRINCIPLE = {
    "throat-clearing": "Omit needless words",
    "nominalization": "Write with nouns and verbs",
    "vague-quantifier": "Use definite, specific, concrete language",
    "generic-prose": "Avoid fancy words / Do not overwrite",
    "self-praise": "Place yourself in the background",
    "hedge-stacking": "Avoid qualifiers",
    "overclaim": "Do not overstate",
    "dangling-this": "Be clear",
    "fancy-word": "Avoid fancy words",
    "opinion": "Do not inject opinion",
    "negative-form": "Put statements in positive form",
    "misused-word": "Words and expressions commonly misused",
    "terminology": "Prefer the standard to the offbeat (one term per concept)",
    "acronym": "Do not take shortcuts at the cost of clarity",
    "long-paragraph": "Make the paragraph the unit of composition",
    "citation": "Matters of form: citations are not nouns",
    "typo": "Revise and rewrite",
    "typography": "Matters of form",
}


@dataclass
class Finding:
    file: str
    line: int
    severity: str
    category: str
    message: str
    excerpt: str = ""
    principle: str = ""


# --------------------------------------------------------------------------- #
# Phrase rules: (regex, severity, category, message). Matched on prose lines
# with math, comments, and command arguments such as \cite{...} removed.
# --------------------------------------------------------------------------- #
PHRASE_RULES = [
    # Throat-clearing
    (r"\bit is worth (noting|mentioning) that\b", "warning", "throat-clearing", "Delete; state the claim directly."),
    (r"\bit should be (noted|mentioned|emphasized) that\b", "warning", "throat-clearing", "Delete; state the claim directly."),
    (r"\bit is important to (note|mention|emphasize) that\b", "warning", "throat-clearing", "Delete; state the claim directly."),
    (r"\bneedless to say\b", "warning", "throat-clearing", "Delete."),
    (r"\bin order to\b", "info", "throat-clearing", "Usually just 'to'."),
    (r"\bthe fact that\b", "info", "throat-clearing", "Rephrase; 'the fact that' is usually filler."),
    (r"\bdue to the fact that\b", "warning", "throat-clearing", "Use 'because'."),
    # Nominalizations
    (r"\b(perform|performs|performed|conduct|conducts|conducted|carry out|carries out|carried out)\s+(an?\s+|the\s+)?(evaluation|analysis|comparison|investigation|examination|assessment)\s+of\b",
     "warning", "nominalization", "Use the verb directly (evaluate, analyze, compare, ...)."),
    (r"\bmake(s)? use of\b", "warning", "nominalization", "Use 'use'."),
    (r"\b(is|are) able to\b", "info", "nominalization", "Consider 'can'."),
    (r"\bha(s|ve) the (ability|capability) to\b", "warning", "nominalization", "Use 'can'."),
    (r"\bgives? rise to\b", "info", "nominalization", "Consider 'causes' or 'creates'."),
    # Vague quantifiers
    (r"\bsignificant(ly)?\b", "info", "vague-quantifier", "Reserve 'significant' for statistical significance; otherwise give the number."),
    (r"\b(much|far|way) (better|faster|worse|higher|lower|larger|smaller)\b", "warning", "vague-quantifier", "Replace with a measured number."),
    (r"\bvery\b", "info", "vague-quantifier", "'very' rarely adds meaning; use a precise word or a number."),
    (r"\b(extremely|hugely|tremendously|dramatically|vastly)\b", "warning", "vague-quantifier", "Replace with a measured number."),
    (r"\ba (lot|lots) of\b", "warning", "vague-quantifier", "Use a number or 'many'."),
    # Machine-sounding / inflated prose
    (r"\bdelv(e|es|ing)\b", "warning", "generic-prose", "Machine-sounding; use 'study', 'examine', or cut."),
    (r"\bleverag(e|es|ed|ing)\b", "info", "generic-prose", "Often inflated; consider 'use'."),
    (r"\b(harness|harnesses|harnessing|unlock|unlocks|unlocking|unleash|unleashes|unleashing|empower|empowers|empowering)\b",
     "warning", "generic-prose", "Inflated verb; use a precise one."),
    (r"\b(groundbreaking|pivotal|paramount|revolutioni[sz]e[sd]?|game-?changing|cutting-edge)\b", "warning", "generic-prose", "Empty intensifier; state the measured property."),
    (r"\b(seamless(ly)?|tapestry|realm|intricate interplay|ever-evolving|rapidly evolving)\b", "warning", "generic-prose", "Machine-sounding; name the concrete object or property."),
    (r"\bin (today's|the era of|the age of|recent years,)\b", "info", "generic-prose", "Grand opener; start with the task or problem instead."),
    (r"\b(showcas(e|es|ed|ing)|underscor(e|es|ed|ing))\b", "info", "generic-prose", "Consider 'show' or 'highlight'."),
    (r"\b(novel and elegant|elegant|simple yet effective)\b", "info", "self-praise", "Let evidence argue; avoid self-praise."),
    # Fancy words, injected opinion, negative form, misused words
    (r"\b(utiliz|utilis)(e|es|ed|ing)\b", "warning", "fancy-word", "Use 'use'. ('utilization' as a metric name is fine.)"),
    (r"\bfacilitat(e|es|ed|ing)\b", "info", "fancy-word", "Consider 'help' or 'enable'."),
    (r"\bmethodolog(y|ies)\b", "info", "fancy-word", "Usually 'method'."),
    (r"\b(obviously|of course|needless to say|clearly,)\b", "warning", "opinion", "Cut; it may not be obvious to the reviewer."),
    (r"\b(interestingly|surprisingly|unfortunately|remarkably),", "info", "opinion", "Show why instead of telling the reader how to feel."),
    (r"\b(does|do|did) not (perform|work) (well|effectively)\b", "warning", "negative-form", "State what happens instead (e.g., 'fails on ...', 'underperforms X by ...')."),
    (r"\bnot (un|in)\w*(able|ible|common|usual|likely|frequent|important|significant)\b", "info", "negative-form", "Double negative; state it positively."),
    (r"\ballows? to \w+", "warning", "misused-word", "'allow to' is ungrammatical; use 'allows us to', 'allows X-ing', or 'enables'."),
    (r"\bis comprised of\b", "warning", "misused-word", "Use 'consists of' (the whole comprises the parts)."),
    (r"\be\.g\.[^.]*\betc\.", "warning", "misused-word", "Do not combine 'e.g.' with 'etc.'."),
    (r"\band/or\b", "info", "misused-word", "Rewrite as 'A, B, or both'."),
    (r"\bthe (former|latter)\b", "info", "misused-word", "Repeat the noun; 'former/latter' forces back-reading."),
    # Hedging / overclaiming
    (r"\b(may|might|could) (potentially|possibly|perhaps)\b", "warning", "hedge-stacking", "Stacked hedges; pick one."),
    (r"\bseem(s)? to (suggest|indicate|imply)\b", "warning", "hedge-stacking", "Stacked hedges; use 'suggests'."),
    (r"\b(we are|are) the first to\b", "info", "overclaim", "Verify the priority claim carefully or soften it."),
    (r"\b(prove|proves|proven)\b", "info", "overclaim", "Use 'prove' only with a formal proof; otherwise 'show' or 'demonstrate'."),
    # Dangling 'This'
    (r"(^|[.!?]\s+)This (is|shows|means|leads|allows|makes|suggests|demonstrates|indicates|implies|enables)\b",
     "info", "dangling-this", "Add a noun after 'This' (e.g., 'This gap shows')."),
    # Typography
    (r"\b\d+(\.\d+)?x\b", "info", "typography", "Use $\\times$ (e.g., 2.3$\\times$) instead of the letter x."),
    (r"\b(\w+) \1\b", "warning", "typo", "Repeated word."),
]

# Anonymization: (regex, message). Errors in submission mode; skipped with --camera-ready.
ANON_RULES = [
    (r"\b(our|my) (previous|prior|earlier|recent) (work|paper|study|studies|papers)\b", "Self-citation in the first person breaks double-blind review; cite in the third person."),
    (r"\bwe (previously|earlier) (showed|proposed|introduced|demonstrated)\b", "First-person self-reference breaks double-blind review."),
    (r"\bin our (previous|prior) \\cite", "First-person self-citation breaks double-blind review."),
    (r"github\.com/(?!anonymous)", "Possibly identifying repository link; use an anonymous host for submission."),
    (r"\\section\*?\{\s*Acknowledg", "Acknowledgments should be removed or hidden in the anonymous submission."),
]

LEFTOVER_RE = re.compile(r"\b(TODO|FIXME|XXX|TBD)\b|\\todo\b|\?\?\?")
NOBREAK_RE = re.compile(r"(\b(Table|Tab\.|Figure|Fig\.|Section|Sec\.|Eq\.|Equation|Appendix|Algorithm|Alg\.|Theorem|Lemma)|[\w.,)]) +\\(ref|eqref|cite|citep|citet)\{")
CITE_AS_NOUN_RE = re.compile(r"(^|[.!?]\s+)\\cite[p]?\{[^}]*\}\s+(show|shows|showed|propose|proposes|proposed|introduce|introduces|introduced|demonstrate|demonstrates|use|uses|find|finds|found)\b")
STRAIGHT_QUOTE_RE = re.compile(r'(^|\s)"(\w)')

OUR_METHOD_RE = re.compile(r"\bour (method|approach|framework|model|technique|system|algorithm|pipeline|architecture)\b", re.I)
ACRONYM_RE = re.compile(r"\b([A-Z][A-Z0-9]{1,6}s?)\b")
ACRONYM_ALLOW = {
    "AI", "API", "CPU", "GPU", "TPU", "RAM", "URL", "HTTP", "PDF", "ID", "IDS", "IO", "OK", "USA", "UK", "EU",
    "II", "III", "IV", "VI", "VII", "VIII", "IX", "XI", "XII", "PM", "AM", "TB", "GB", "MB", "KB", "FLOPS",
    "FLOP", "FLOPs", "LaTeX", "SGD", "ACL", "NAACL", "EMNLP", "ICML", "ICLR", "CVPR", "ICCV", "ECCV", "COLM",
    "AAAI", "IJCAI", "KDD", "SOSP", "OSDI", "NSDI", "SIGCOMM", "MLSys", "ATC", "IEEE", "ACM", "arXiv", "GPT",
    "BERT", "MNIST", "CIFAR", "COCO", "GLUE", "OOD", "TODO", "FIXME", "XXX", "TBD", "NB", "RGB", "CUDA", "JSON",
    "SQL", "OS", "QA", "VS", "PCA",
}
FOLLOWS_RE = re.compile(r"\\(input|include|subfile)\{([^}]+)\}")

# Commands whose arguments are not prose.
NONPROSE_ARG_CMDS = (
    "cite", "citep", "citet", "citealp", "citeauthor", "ref", "eqref", "cref", "Cref", "autoref", "label",
    "includegraphics", "url", "href", "input", "include", "usepackage", "documentclass", "bibliography",
    "bibliographystyle", "begin", "end", "newcommand", "renewcommand", "def", "hypersetup", "definecolor",
    "setlength", "addtolength", "vspace", "hspace", "multicolumn", "cmidrule", "small", "footnotesize",
)
NONPROSE_ARG_RE = re.compile(r"\\(" + "|".join(NONPROSE_ARG_CMDS) + r")\*?(\[[^\]]*\])*(\{[^{}]*\})+")
INLINE_MATH_RE = re.compile(r"(?<!\\)\$[^$]*(?<!\\)\$|\\\(.*?\\\)")
SKIP_ENVS = ("equation", "align", "gather", "multline", "eqnarray", "verbatim", "lstlisting", "minted",
             "algorithmic", "algorithm2e", "tikzpicture", "comment", "displaymath", "math", "split", "array")
SKIP_BEGIN_RE = re.compile(r"\\begin\{(" + "|".join(SKIP_ENVS) + r")\*?\}")
SKIP_END_RE = re.compile(r"\\end\{(" + "|".join(SKIP_ENVS) + r")\*?\}")


def strip_comment(line: str) -> str:
    """Remove a LaTeX comment (unescaped %) from a line."""
    out = []
    i = 0
    while i < len(line):
        c = line[i]
        if c == "\\" and i + 1 < len(line):
            out.append(line[i:i + 2])
            i += 2
            continue
        if c == "%":
            break
        out.append(c)
        i += 1
    return "".join(out)


def to_prose(line: str) -> str:
    """Approximate the prose content of a (comment-free) line."""
    s = INLINE_MATH_RE.sub(" MATH ", line)
    s = NONPROSE_ARG_RE.sub(" ", s)
    s = s.replace("~", " ")
    return s


def collect_files(paths, follow_inputs=True):
    seen, order = set(), []

    def add(path):
        path = os.path.normpath(path)
        if path in seen or not os.path.isfile(path):
            return
        seen.add(path)
        order.append(path)
        if not follow_inputs:
            return
        base = os.path.dirname(path)
        try:
            with open(path, encoding="utf-8", errors="replace") as fh:
                for raw in fh:
                    for m in FOLLOWS_RE.finditer(strip_comment(raw)):
                        target = m.group(2).strip()
                        cand = os.path.join(base, target)
                        if not cand.endswith(".tex"):
                            cand += ".tex"
                        if not os.path.isfile(cand):
                            # LaTeX resolves \input relative to the main file's directory.
                            root = os.path.dirname(order[0])
                            cand2 = os.path.join(root, target if target.endswith(".tex") else target + ".tex")
                            cand = cand2 if os.path.isfile(cand2) else cand
                        add(cand)
        except OSError:
            pass

    for p in paths:
        if os.path.isdir(p):
            for root, _dirs, files in os.walk(p):
                for f in sorted(files):
                    if f.endswith(".tex"):
                        add(os.path.join(root, f))
        else:
            add(p)
    return order


class Linter:
    def __init__(self, camera_ready=False, max_par_words=180):
        self.camera_ready = camera_ready
        self.max_par_words = max_par_words
        self.findings: list[Finding] = []
        self.phrase_rules = [(re.compile(r, re.I), sev, cat, msg) for r, sev, cat, msg in PHRASE_RULES]
        self.anon_rules = [(re.compile(r, re.I), msg) for r, msg in ANON_RULES]
        self.our_method = Counter()
        self.our_method_first = {}
        self.acronym_uses = defaultdict(list)  # acronym -> [(file, line)]
        self.acronym_defined = set()

    def add(self, file, line, severity, category, message, excerpt=""):
        excerpt = excerpt.strip()
        if len(excerpt) > 100:
            excerpt = excerpt[:97] + "..."
        self.findings.append(Finding(file, line, severity, category, message, excerpt, PRINCIPLE.get(category, "")))

    # ------------------------------------------------------------------ #
    def lint_file(self, path):
        try:
            with open(path, encoding="utf-8", errors="replace") as fh:
                raw_lines = fh.read().splitlines()
        except OSError as exc:
            self.add(path, 0, "error", "io", f"Cannot read file: {exc}")
            return

        lines = [strip_comment(l) for l in raw_lines]
        has_document = any("\\begin{document}" in l for l in lines)
        in_body = not has_document
        skip_depth = 0
        in_display = False
        float_env = None  # (kind, start_line, events list)
        paragraph = []  # (line_no, prose)

        phrase_buf = []  # (line_no, prose) for every prose line of the current paragraph

        def flush_phrases():
            """Run phrase rules on the whole paragraph so phrases wrapped across lines are caught."""
            if not phrase_buf:
                return
            text, starts = "", []
            for ln, pr in phrase_buf:
                starts.append((len(text), ln))
                text += pr + " "
            for rx, sev, cat, msg in self.phrase_rules:
                for pm in rx.finditer(text):
                    if cat == "typo" and (pm.group(1).lower() in {"that", "had", "is"} or pm.group(1) == "MATH"):
                        continue  # 'that that' / 'had had' can be legitimate
                    line_no = max(ln for off, ln in starts if off <= pm.start())
                    self.add(path, line_no, sev, cat, msg, re.sub(r"\s+", " ", pm.group(0)))
            phrase_buf.clear()

        def flush_paragraph():
            flush_phrases()
            if not paragraph:
                return
            words = sum(len(re.findall(r"[A-Za-z][A-Za-z'-]*", p)) for _, p in paragraph)
            if words > self.max_par_words:
                self.add(path, paragraph[0][0], "info", "long-paragraph",
                         f"Paragraph has ~{words} words (> {self.max_par_words}); check it carries one message "
                         f"and fits the visual length cap.", paragraph[0][1])
            paragraph.clear()

        for idx, line in enumerate(lines, start=1):
            if "\\begin{document}" in line:
                in_body = True
                continue
            if "\\end{document}" in line:
                flush_paragraph()
                break

            # --- leftovers (checked everywhere, including preamble) ---
            if LEFTOVER_RE.search(line):
                self.add(path, idx, "error", "leftover", "Leftover TODO/FIXME/??? note.", line)

            if not in_body:
                continue

            # --- float tracking: caption placement, label order, table rules ---
            m = re.search(r"\\begin\{(table|figure)\*?\}", line)
            if m:
                float_env = (m.group(1), idx, [])
            if float_env is not None:
                kind, start, events = float_env
                for ev, pat in (("caption", r"\\caption\b"), ("label", r"\\label\{"),
                                ("content", r"\\begin\{tabular|\\begin\{tabularx|\\includegraphics|\\begin\{subfigure|\\input\{")):
                    if re.search(pat, line):
                        events.append((ev, idx))
                tm = re.search(r"\\begin\{tabular\*?\}(\{[^}]*\})?\{([^}]*)\}", line)
                if tm and "|" in tm.group(2):
                    self.add(path, idx, "warning", "table", "Vertical rules in tabular spec; use booktabs without '|'.", line)
                if re.search(r"\\end\{(table|figure)\*?\}", line):
                    self._check_float(path, kind, start, events)
                    float_env = None
            if "\\hline" in line:
                self.add(path, idx, "info", "table", "\\hline found; prefer booktabs \\toprule/\\midrule/\\bottomrule.", line)

            # --- skip math / verbatim environments for prose checks ---
            if SKIP_BEGIN_RE.search(line):
                skip_depth += 1
            if "\\[" in line and "\\]" not in line:
                in_display = True
            if skip_depth > 0 or in_display:
                if SKIP_END_RE.search(line):
                    skip_depth = max(0, skip_depth - 1)
                if in_display and "\\]" in line:
                    in_display = False
                continue

            # --- anonymization ---
            if not self.camera_ready:
                for rx, msg in self.anon_rules:
                    if rx.search(line):
                        self.add(path, idx, "error", "anonymity", msg, line)

            # --- LaTeX reference hygiene (needs raw commands) ---
            for nm in NOBREAK_RE.finditer(line):
                self.add(path, idx, "info", "latex", "Use a non-breaking space (~) before \\ref/\\cite.", nm.group(0))
            if CITE_AS_NOUN_RE.search(line):
                self.add(path, idx, "warning", "citation", "Citation used as a noun; use \\citet{} or 'Author et al.~\\cite{}'.", line)
            if STRAIGHT_QUOTE_RE.search(INLINE_MATH_RE.sub("", line)):
                self.add(path, idx, "info", "typography", "Straight double quote; use ``...'' in LaTeX.", line)

            prose = to_prose(line)
            stripped = prose.strip()

            # Paragraph accounting (blank line or sectioning ends a paragraph)
            is_break = bool(re.match(r"\\(section|subsection|subsubsection|paragraph|chapter|item|begin|end)\b", line.strip()))
            if not stripped or is_break:
                flush_paragraph()
                if not stripped:
                    continue
            if not stripped.startswith("\\"):
                paragraph.append((idx, stripped))

            # --- phrase rules run per paragraph (see flush_phrases) ---
            phrase_buf.append((idx, prose))
            if is_break:
                flush_phrases()  # a heading or \item line is its own unit

            # --- "our method" naming consistency ---
            for om in OUR_METHOD_RE.finditer(prose):
                key = om.group(0).lower()
                self.our_method[key] += 1
                self.our_method_first.setdefault(key, (path, idx))

            # --- acronym usage / definitions ---
            for am in re.finditer(r"\(([A-Z][A-Za-z0-9-]{1,10}?)s?\)", prose):
                self.acronym_defined.add(am.group(1).rstrip("s"))
            if not re.match(r"\s*\\(section|subsection|subsubsection|paragraph|caption)", line):
                for am in ACRONYM_RE.finditer(prose):
                    tok = am.group(1)
                    base = tok[:-1] if tok.endswith("s") and len(tok) > 2 else tok
                    if base in ACRONYM_ALLOW or tok in ACRONYM_ALLOW or base == "MATH" or base.isdigit():
                        continue
                    if not re.search(r"[A-Z]{2}", base):
                        continue
                    self.acronym_uses[base].append((path, idx))

        flush_paragraph()

    def _check_float(self, path, kind, start, events):
        caps = [l for e, l in events if e == "caption"]
        labels = [l for e, l in events if e == "label"]
        content = [l for e, l in events if e == "content"]
        if caps and labels and min(labels) < min(caps):
            self.add(path, min(labels), "warning", "caption", "\\label appears before \\caption; put \\caption first so references resolve correctly.")
        if caps and content:
            if kind == "table" and min(caps) > min(content):
                self.add(path, min(caps), "warning", "caption", "Table caption is below the table; place table captions above.")
            if kind == "figure" and max(caps) < min(content):
                self.add(path, min(caps), "warning", "caption", "Figure caption is above the figure; place figure captions below.")
        if not caps:
            self.add(path, start, "warning", "caption", f"{kind.capitalize()} has no \\caption.")

    # ------------------------------------------------------------------ #
    def finalize(self):
        if len(self.our_method) > 1:
            parts = ", ".join(f"'{k}' x{v}" for k, v in self.our_method.most_common())
            f, l = min(self.our_method_first.values(), key=lambda t: (t[0], t[1]))
            self.add(f, l, "warning", "terminology",
                     f"Several names for your own method: {parts}. Pick one canonical term (ideally the method's name).")
        for acr, uses in sorted(self.acronym_uses.items()):
            if acr in self.acronym_defined:
                continue
            if len(uses) < 2:
                continue
            f, l = uses[0]
            self.add(f, l, "info", "acronym", f"Acronym '{acr}' used {len(uses)}x but never defined as 'Full Name ({acr})'.")


def _short(path):
    rel = os.path.relpath(path)
    return rel if len(rel) < len(path) else path


def format_text(findings, use_color):
    colors = {"error": "\033[31m", "warning": "\033[33m", "info": "\033[36m"}
    reset = "\033[0m" if use_color else ""
    out = []
    for f in findings:
        c = colors[f.severity] if use_color else ""
        loc = f"{_short(f.file)}:{f.line}" if f.line else _short(f.file)
        ex = f'  "{f.excerpt}"' if f.excerpt else ""
        rule = f" ({f.principle})" if f.principle else ""
        out.append(f"{loc}: {c}{f.severity}{reset} [{f.category}] {f.message}{rule}{ex}")
    counts = Counter(f.severity for f in findings)
    cats = Counter(f.category for f in findings)
    out.append("")
    out.append(f"Summary: {counts.get('error', 0)} error(s), {counts.get('warning', 0)} warning(s), {counts.get('info', 0)} info")
    if cats:
        out.append("By category: " + ", ".join(f"{k}={v}" for k, v in cats.most_common()))
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Lint LaTeX papers for common CS-paper writing issues.")
    ap.add_argument("paths", nargs="+", help=".tex files or directories")
    ap.add_argument("--camera-ready", action="store_true", help="skip anonymization checks")
    ap.add_argument("--no-follow", action="store_true", help="do not follow \\input/\\include")
    ap.add_argument("--min-severity", choices=list(SEVERITIES), default="info")
    ap.add_argument("--max-paragraph-words", type=int, default=180)
    ap.add_argument("--format", choices=["text", "json"], default="text")
    ap.add_argument("--strict", action="store_true", help="exit 1 if any warning or error is found")
    args = ap.parse_args(argv)

    files = collect_files(args.paths, follow_inputs=not args.no_follow)
    if not files:
        print("No .tex files found.", file=sys.stderr)
        return 2

    linter = Linter(camera_ready=args.camera_ready, max_par_words=args.max_paragraph_words)
    for f in files:
        linter.lint_file(f)
    linter.finalize()

    threshold = SEVERITIES[args.min_severity]
    findings = sorted((f for f in linter.findings if SEVERITIES[f.severity] >= threshold),
                      key=lambda f: (f.file, f.line, -SEVERITIES[f.severity]))

    if args.format == "json":
        print(json.dumps({"files": files, "findings": [asdict(f) for f in findings]}, indent=2))
    else:
        print(f"Linted {len(files)} file(s): {', '.join(_short(f) for f in files)}\n")
        print(format_text(findings, use_color=sys.stdout.isatty()))

    if args.strict and any(SEVERITIES[f.severity] >= SEVERITIES["warning"] for f in findings):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
