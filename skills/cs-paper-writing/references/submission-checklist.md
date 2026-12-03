# Submission, LaTeX Hygiene, and Camera-Ready Checklist

Use this reference before submitting, when checking venue compliance or anonymization, when cleaning LaTeX source, or when preparing a camera-ready or arXiv version.

Venue rules change every year. Always ask for, or tell the user to check, the current Call for Papers (CFP), author kit, and style file. Never state page limits, deadlines, or policy details from memory as fact.

## 1. Venue Compliance

- [ ] Uses the official, current-year style file without modifications to margins, fonts, line spacing, or `\vspace` hacks around section headings and captions.
- [ ] Main text fits the page limit (check whether references, appendix, ethics statement, and checklists count).
- [ ] Required sections are present (for example, Limitations at ACL-family venues; Broader Impact, Ethics, or Reproducibility statements where required; venue-specific paper checklists such as the NeurIPS checklist).
- [ ] Supplementary material follows the format rules (in the same PDF vs. separate file, size limits, allowed file types).
- [ ] Policy statements on LLM usage, dual submission, and concurrent work are complied with.

## 2. Double-Blind Anonymization

- [ ] No author names, affiliations, emails, or acknowledgments in the submission (use the venue's anonymous mode, for example `\usepackage{neurips_20XX}` without `[final]`, or `\iclrfinalcopy` commented out).
- [ ] Self-citations are in the third person: "Smith et al. (2024) showed ..." not "In our previous work [12] ...".
- [ ] No identifying links: repositories use anonymous hosting (for example, anonymous.4open.science) or are omitted; no personal websites, lab names, or cluster names.
- [ ] No identifying details in figures, screenshots, file paths, dataset names, or code comments in supplementary material.
- [ ] PDF metadata does not contain author names (check with `pdfinfo paper.pdf`; set `\hypersetup{pdfauthor={}}`).
- [ ] Supplementary code and data are scrubbed (git history, usernames in paths, license headers).

## 3. LaTeX Hygiene

### References and Citations

- Use non-breaking spaces before references and citations: `Table~\ref{tab:main}`, `prior work~\cite{smith2024}`.
- Use `\cref{}` / `\Cref{}` (cleveref) or consistent manual prefixes ("Table", "Figure", "Section", "Eq.") everywhere.
- Use `\citet{}` when the citation is a sentence element ("Smith et al. (2024) show ...") and `\citep{}` for parenthetical citations (natbib venues). Never use a bracket number as a noun ("[12] shows" -> "Smith et al. [12] show").
- Use consistent label prefixes: `fig:`, `tab:`, `sec:`, `eq:`, `alg:`, `app:`.

### Bibliography

- [ ] Cite the published version, not arXiv, when one exists (venue, year, pages).
- [ ] Consistent venue names (all full names or all standard abbreviations).
- [ ] Protect capitalization in titles with braces: `{BERT}`, `{T}ransformer`, `{ImageNet}`.
- [ ] No duplicate entries for the same paper under different keys.
- [ ] No missing fields (year, venue) and no "?" citations in the PDF.

### Typography

- Use `--` for ranges (1--5) and `---` for em-dashes; `$-$` for minus signs in text numbers.
- Use `\eg`, `\ie`, `\etal` macros (or write "e.g.,", "i.e.,", "et al.") consistently, with correct spacing after periods (`e.g.\ ` or `e.g.,`).
- Use `\times` for multiplication ("2.3$\times$"), not the letter x.
- Use `siunitx` (`\SI{3.2}{\milli\second}`) or consistent manual units with a thin space.
- Use `\emph{}` for emphasis, not `\textit{}`; use emphasis sparingly.
- Use ``` ``quotes'' ``` (LaTeX opening/closing quotes), not straight `"quotes"`.
- Keep number formatting consistent (thousands separators, decimal places within a column).

### Build Health

- [ ] Compiles without errors; review warnings for undefined references, multiply defined labels, and overfull hboxes that run into the margin.
- [ ] No leftover `TODO`, `XXX`, `\todo{}`, `??`, colored review comments, or commented-out drafts that leak into the PDF.
- [ ] All fonts are embedded (`pdffonts paper.pdf`; no Type 3 fonts from matplotlib; set `pdf.fonttype: 42`).
- [ ] PDF opens on a clean machine and is under the size limit.

## 4. Content Sanity Pass (Final 48 Hours)

- [ ] Title, abstract, and contribution bullets make the same claims with the same numbers.
- [ ] Every number in the Abstract and Introduction appears in a table or figure.
- [ ] Every table and figure is referenced in the text.
- [ ] Every contribution bullet has a matching experiment or theorem.
- [ ] Terminology is identical across text, figures, and tables (run the term-consistency check in `style-and-flow.md`).
- [ ] Limitations section exists and is honest.
- [ ] Reproducibility details (hyperparameters, compute, seeds, data splits) are in the paper or appendix.

## 5. Title

- Make it specific and searchable: name the task and the key idea or result.
- Common patterns: "`<SystemName>`: `<What it does>` via `<Key idea>`" or a declarative finding ("`<X>` Is All You Need" style titles are overused; prefer informative ones).
- Avoid vague words ("Towards", "Novel", "Efficient" alone) unless they carry real meaning.
- Check that the method name is not already taken by a well-known prior work.

## 6. Camera-Ready and arXiv

- [ ] Switch to the final/camera-ready option; add authors, affiliations, and acknowledgments (funding, compute grants).
- [ ] Address every revision promised in the rebuttal.
- [ ] De-anonymize self-citations and links; add the real code repository.
- [ ] Use any extra page the venue grants for the content reviewers asked for.
- [ ] For arXiv: remove comments from the source (`arxiv_latex_cleaner`), include `.bbl`, check that figures render, and add the venue name in the comments field once accepted.
- [ ] Confirm copyright or license forms are submitted.

## Useful Commands

```bash
pdfinfo paper.pdf                      # check page count and metadata
pdffonts paper.pdf                     # check for Type 3 / non-embedded fonts
grep -nE 'TODO|XXX|\\todo|FIXME' *.tex # leftover notes
python3 scripts/paper_lint.py main.tex # this skill's linter (see SKILL.md)
```
