---
name: cs-paper-writing
description: Write, revise, and audit papers for top computer science conferences (NeurIPS, ICML, ICLR, CVPR, ACL, COLM, SOSP, OSDI, NSDI, SIGCOMM) with Strunk and White's The Elements of Style as the core of every sentence, on top of proven CS section templates. Use when drafting or rewriting the Abstract, Introduction, Related Work, Method, Experiments, or Conclusion; tightening prose (omit needless words, active voice, concrete language); fixing paragraph flow; designing figures and LaTeX tables; writing theorems; structuring systems papers; checking claim-evidence alignment, anonymization, and venue compliance; linting LaTeX; running adversarial pre-submission reviews; or writing rebuttals.
---

# CS Paper Writing

This skill has three layers, applied in order of precedence:

1. **The soul: *The Elements of Style*.** Every sentence Claude writes or revises must obey it. Full guide: `references/elements-of-style.md`.
2. **The skeleton: CS top-tier writing basics.** Section logic and templates for the story a conference paper must tell. They are adapted from [Master-cai/Research-Paper-Writing-Skills](https://github.com/Master-cai/Research-Paper-Writing-Skills), which organizes Prof. Peng Sida's research-writing notes, and come with a bank of annotated examples.
3. **The toolbox:** figures, theory, systems papers, submission hygiene, rebuttals, and a LaTeX linter.

The skeleton decides *what* each paragraph must say. The soul decides *how* every sentence says it. A paper that follows a template but writes flabby sentences fails. So does a paper with clean sentences and no story.

## Layer 1. The Soul: The Elements of Style

> "Vigorous writing is concise. A sentence should contain no unnecessary words, a paragraph no unnecessary sentences, for the same reason that a drawing should have no unnecessary lines and a machine no unnecessary parts." (William Strunk Jr.)

Apply these principles to every sentence you write or revise. Each has a CS-specific explanation and examples in `references/elements-of-style.md`.

**Composition**

1. **Choose a suitable design and hold to it.** Outline the story and the sections before writing prose, and keep parallel structures parallel.
2. **Make the paragraph the unit of composition.** One topic per paragraph. Open with a topic sentence that states the claim, and end in agreement with it.
3. **Use the active voice.** "We evaluate..." not "An evaluation was conducted...". Use the passive only when the actor does not matter or to preserve Old → New flow.
4. **Put statements in positive form.** "fails on inputs longer than 4K tokens", not "does not perform well on long inputs".
5. **Use definite, specific, concrete language.** Give numbers, named datasets, and named mechanisms, not "significantly better".
6. **Omit needless words.** Cut throat-clearing ("it is worth noting that"), nominalizations ("perform an analysis of"), and padding ("in order to").
7. **Avoid a succession of loose sentences.** Subordinate the lesser idea instead of chaining "and... which... and".
8. **Express coordinate ideas in similar form.** Contribution bullets, list items, and subsection arcs must be grammatically parallel.
9. **Keep related words together.** Keep the subject near its verb and each modifier next to its target.
10. **In summaries, keep to one tense.** Present tense for paper contents and general truths, and one consistent tense for completed experiments.
11. **Place the emphatic words at the end.** The number or the insight goes in the stress position.

**Approach to style.** Place yourself in the background. Write with nouns and verbs. Revise and rewrite. Do not overwrite. Do not overstate. Avoid qualifiers (*very*, *quite*). Avoid fancy words (*utilize*, *leverage*). Be clear. Do not inject opinion (*obviously*). Use figures of speech sparingly. Do not take shortcuts at the cost of clarity. Prefer the standard to the offbeat.

**CS corollaries**

- **Precision over variety:** Use one term per concept from Abstract to Conclusion. In technical writing, a new word signals a new concept.
- **Calibrated claims:** Every major claim must be accurate and backed by evidence in the paper. If it is unsupported, weaken or remove it.
- **Never fabricate:** Do not invent results, numbers, citations, baselines, or reviewer quotes. Insert a visible placeholder (`[X.X]`, `\cite{TODO}`) and tell the user what is needed.

## Layer 2. The Skeleton: CS Top-Tier Writing Basics

Conference reviewers skim under deadline. The skeleton makes the paper's argument survive a skim:

1. **One story per paper.** Build the paper around a single memorable insight, following task → root technical challenge → insight → method → evidence.
2. **Plan backward, write forward.** First decide the challenge, the contribution, and why it works. Then write the Introduction from task to contributions.
3. **Make the technical challenge explicit.** State the limitation *and* its technical reason. Never frame the paper as patches on a naive baseline.
4. **Use the Module Triad in Method.** Give every module its motivation, its design (structures, then forward process), and its technical advantage.
5. **Derive experiments from claims.** Every contribution gets a validation experiment, and every module gets an ablation.
6. **Treat visuals as content.** The teaser figure, pipeline figure, and booktabs tables need self-contained captions.
7. **Review adversarially.** Read the draft as a skeptical reviewer across five dimensions and fix every high-risk issue.

Section templates and sentence skeletons are in the reference files below. Annotated examples from real papers are in `references/examples/` (start at `references/examples/index.md`). They keep their original wording, which often breaks Layer 1. Reuse their logic, never their wording, and read `references/examples/layer1-edits.md` for edited versions. For systems, NLP, or theory papers, also see `references/examples/cross-domain.md`.

## Workflow

1. **Clarify the story.** Identify the venue, task, root technical challenge, core insight, and main evidence before editing sentences. Ask briefly if these cannot be inferred from the draft.
2. **Load only what you need.** Use the routing table below. Always apply Layer 1. Load `references/elements-of-style.md` for any substantial drafting or polishing.
3. **Outline before prose.** Write a mini-outline of three to seven bullets, one claim per paragraph (*choose a suitable design*).
4. **Draft or revise from the skeleton.** Use the matching section template and example.
5. **Run the soul over every sentence.** Apply the Sentence-Level Audit in `references/elements-of-style.md`. Preserve the author's technical content and voice: change the wording, not the results.
6. **Verify.** Reverse outline the section (the first sentence of each paragraph). Then output a `Claim | Evidence | Status (supported / needs evidence)` map for the major claims.
7. **Lint when possible.** If the `.tex` files are accessible and code can run, run `python3 scripts/paper_lint.py <main.tex>` and fold in the relevant findings.
8. **Review adversarially before submission.** Load `references/reviewer-audit.md`, and `references/submission-checklist.md` for submission readiness.

## Reference Routing

| User request | Load |
|---|---|
| Any drafting or polishing; "tighten", "make concise", grammar, word choice | `references/elements-of-style.md` (Layer 1) |
| Paragraph flow, "does this flow?", reverse outline, terminology consistency | `references/style-and-flow.md` |
| Abstract, Introduction, contribution bullets, title | `references/abstract-and-intro.md` + `references/examples/` |
| Related Work or Method | `references/method-and-related-work.md` + `references/examples/method/` |
| Experiments, ablations, LaTeX tables, Conclusion, Limitations | `references/experiments-and-conclusion.md` |
| Teaser figure, pipeline diagram, plots, captions | `references/figures-and-visuals.md` |
| Theorems, proofs, notation, equations, complexity | `references/theory-and-math.md` |
| Systems, networking, or MLSys papers | `references/systems-papers.md` |
| Claim-evidence audit, mock review, "would this get rejected?" | `references/reviewer-audit.md` |
| Anonymization, page limits, LaTeX hygiene, bibliography, camera-ready, arXiv | `references/submission-checklist.md` |
| Rebuttal, author response | `references/rebuttal.md` |

A booktabs table template is in `assets/table-template.tex`.

## Output Contract

For rewrites and drafts, return:

1. A compact outline of the section (three to seven bullets) when its structure changed.
2. The revised text or LaTeX, ready to paste, with labels, citation keys, and macros intact.
3. A short list of the main edits, each naming the rule applied. For example: "Omit needless words: cut *it is worth noting that*" or "Template B: added the one-sentence insight".
4. A `Claim | Evidence | Status` map for the major claims in the revised text.

For audits and reviews, lead with the highest-risk issues, cite the exact location, and give a concrete fix for each.

## Linter

`scripts/paper_lint.py` is a Python 3 script with no dependencies. It flags mechanical violations of the soul and of LaTeX hygiene: needless words, nominalizations, vague qualifiers, fancy and machine-sounding words, overstatement and hedge stacking, missing `~` before `\ref`/`\cite`, citations used as nouns, caption placement, vertical rules and `\hline` in tables, leftover TODOs, anonymization risks, long paragraphs, undefined acronyms, and several names for "our method".

```bash
python3 scripts/paper_lint.py main.tex                  # follows \input/\include
python3 scripts/paper_lint.py paper_dir/ --min-severity warning
python3 scripts/paper_lint.py main.tex --camera-ready   # skip anonymization checks
python3 scripts/paper_lint.py main.tex --format json
```

Findings are prompts for judgment, not mandatory fixes. Many `info` items are fine in context.

## Gotchas

- **Templates are not prose.** Sentence skeletons and examples give the *logic*. Never paste their wording. Run every sentence through Layer 1. `references/examples/layer1-edits.md` shows how.
- **Concrete does not mean invented.** When a rule pushes toward a number or threshold the draft does not report, write a placeholder (`[N]`) and ask. Never strengthen "performs poorly" into "fails" without evidence.
- **Avoid incremental-patch framing.** Frame the paper around the root challenge and why prior paradigms fail, never as a naive baseline plus fixes.
- **Do not hide simple methods behind buzzwords.** *Be clear* and *prefer the standard to the offbeat*: explain the concrete mechanism.
- **Respect venue hygiene.** Never change official margins, fonts, or spacing. Cite your own prior work in the third person. Rules change every year, so check the current call for papers.
- **Do not add machine-sounding prose.** When polishing, remove words like "delve", "leverage", "seamless", and "pivotal". Never introduce them.
