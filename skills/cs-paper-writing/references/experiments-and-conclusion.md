# Experiments, Tables, and Conclusion Guide

> **Layer 2: CS top-tier writing basics.** Adapted from
> [Master-cai/Research-Paper-Writing-Skills](https://github.com/Master-cai/Research-Paper-Writing-Skills)
> (MIT), which organizes Prof. Peng Sida's research-writing notes. Apply `elements-of-style.md` to every
> sentence you write from this guide.

Use this reference when planning, writing, or polishing Experiments, LaTeX tables and figures, or the Conclusion.

## Part 1: Experiments

### Three Core Questions Every Evaluation Must Answer

1. **Is the method better than strong baselines?** Compare against recent SOTA and strongest public baselines on standard benchmarks using fair, identical protocols (same splits, preprocessing, and compute or evaluation settings). Report variance (mean and standard deviation across seeds) where applicable.
2. **Which modules drive the gains?** Tie an ablation study to every claimed contribution and key design choice. Test remove, replace, and disable variants, and report deltas relative to the full model.
3. **How well does the method generalize?** Include stress tests, harder or out-of-distribution settings, or scaling analyses, and report failure modes honestly to define realistic boundaries.

### Plan Experiments from Claims and Modules

Derive every experiment from something the paper claims:

- **From claims:** List each claimed contribution, then design a validation experiment for each one.
- **From the pipeline figure:** List each technical module and key parameter, then design an ablation for each one.

If a claim or module has no matching experiment, either add the experiment or remove the claim.

### Recommended Section Flow

1. **Experimental Setup:** Datasets, metrics, strong baselines, and implementation details (hyperparameters, hardware, seeds).
2. **Main Comparisons:** Structure around explicit Research Questions (RQs) or claimed contributions, using parallel rhythm (Question -> Setup -> Result -> Takeaway).
3. **Ablation Studies:** One core ablation table covering every major contribution, focused mini-ablations for module-level design choices, component-interaction ablations when modules are coupled, and matching qualitative results for each important ablation.
4. **Analysis and Stress Tests:** Efficiency/latency trade-offs, sensitivity analyses, or qualitative failure cases.

## Part 2: Publication-Grade LaTeX Tables and Figures

Treat tables and figures as core technical communication, not decoration. A ready-to-adapt main-results and ablation table is in `assets/table-template.tex`; for plots and diagrams, see `figures-and-visuals.md`.

### Hard Table Rules

- Place `\caption{...}` **above** tables (and **below** figures), with `\caption{...}` before `\label{...}`.
- Use `booktabs` (`\toprule`, `\midrule`, `\bottomrule`) and avoid vertical lines (`|`), double rules, or dense `\hline` stacks.
- Use minimal horizontal rules to separate logical groups, not every row.
- Highlight best and second-best results subtly (for example, bold and underline, or restrained cell shading via `colortbl`/`xcolor`). Never color too many cells.

### Readability Rules

- **One table, one message:** Do not cram unrelated experiments into one table.
- **Explicit metric directions and units:** Label headers with arrows (`Accuracy ↑`, `Latency (ms) ↓`, `LPIPS ↓`) and units.
- **Consistent alignment and precision:** Left-align text columns, keep numeric columns consistently aligned (optionally with `siunitx`), and use identical decimal places within each metric column.
- **Clean grouping:** Use `\multicolumn` with `\cmidrule` for multi-dataset or multi-setting headers rather than vertical bars.
- **Self-contained captions:** State the experimental setting, notation, and a one-sentence takeaway so a skimming reviewer understands the result without hunting through the text.
- **Two-column layout tip:** Prefer placing single-column figures or tables in the right column when layout permits so readers enter the page from top-left text smoothly.

## Part 3: Conclusion and Limitations

### Conclusion Structure

1. Restate the solved problem and core technical idea concisely.
2. Summarize the strongest empirical or theoretical evidence.
3. State the broader practical impact or takeaway insight.
4. Present a dedicated, honest Limitations paragraph.
5. End with a concrete future direction tied to those limitations.

### Framing Limitations Properly

Distinguish between two types of limitations:

- **Scope limitations (preferred to highlight):** Boundaries of the task setting where the method remains competitive against SOTA (for example, data regime limits, controlled assumptions, or specific deployment constraints).
- **Technical defects:** Cases where the method underperforms strong baselines or introduces unacceptable trade-offs. Fix these before submission if possible rather than leaving them as excuses in the Conclusion.

### Template Skeleton

1. This paper addresses [problem] by proposing [method].
2. The key idea is [core insight], which enables [main benefit].
3. Experiments across [datasets/settings] demonstrate [main quantitative gains].
4. A current limitation is [scope boundary], and extending the approach to [future setting] is an important direction for future work.
