# Figures and Visuals Guide

Use this reference when designing the teaser figure, the method or pipeline diagram, result plots, or qualitative comparisons, or when reviewing figure captions. For tables, see `experiments-and-conclusion.md`.

## 1. Every Figure Has One Job

Before making a figure, write its one-sentence takeaway. If you cannot, the figure is not ready. If the takeaway needs two sentences, split the figure.

| Figure type | Its job | Where it lives |
|---|---|---|
| Teaser (Figure 1) | Show the problem, the failure of prior work, and your result in one glance | Top of page 1 or 2 |
| Pipeline / architecture | Let the reader follow data from input to output through every named module | Start of the Method section |
| Main result plot | Show the headline comparison (accuracy vs. cost, scaling curve, Pareto frontier) | Main Comparisons |
| Ablation / analysis plot | Isolate one design choice or trend | Ablations, Analysis |
| Qualitative comparison | Show *where* and *why* methods differ, including failure cases | Main results or Analysis |

## 2. The Teaser Figure

Reviewers often read the title, abstract, and Figure 1 before deciding how charitably to read the rest.

- **Show the contrast, not the architecture.** A side-by-side of prior method output vs. ours, or a plot where your point sits clearly off the prior trade-off curve, beats a busy block diagram.
- **Make the nugget visible.** The single insight of the paper should be readable from the figure plus caption alone.
- **Use a headline number.** Annotate the key gain directly on the plot (for example, "2.3x faster at equal accuracy").
- **Reference it early.** Point to Figure 1 in the first or second paragraph of the Introduction.

## 3. Pipeline and Architecture Diagrams

- **Match names verbatim.** Every module name and symbol in the diagram must match the Method text and equations exactly (the Three-Representation Rule).
- **Flow in one direction.** Left-to-right or top-to-bottom; avoid crossing arrows. Number stages if the flow is non-obvious.
- **Separate training and inference.** Use dashed arrows, a shaded region, or a legend to mark training-only paths (losses, teacher models, stop-gradients).
- **Highlight what is new.** Use one accent color for your contribution and neutral grays for standard components so reviewers see the novelty instantly.
- **Show tensor shapes or data types sparingly.** Include them only where they explain a design choice.

## 4. Plots

### Hard Rules

- **Export as vector (PDF) for line and bar plots.** Use raster (PNG, at least 300 dpi) only for images, heatmaps with many cells, or point clouds.
- **Font size at print scale.** Axis labels and tick labels should be no smaller than the caption font (about 7-9 pt after scaling). Set the figure size in inches to its final column width (single column is about 3.25 in in two-column venues) instead of shrinking a large figure.
- **Label every axis with units and direction.** "Latency (ms) ↓", "Throughput (req/s) ↑", "Training tokens (B)".
- **Use log scales deliberately.** State log scale in the axis label or caption.
- **Show variance.** Use error bars or shaded bands (state whether they are std, standard error, or 95% CI, and over how many seeds).
- **Start bar charts at zero.** Truncated y-axes on bar charts exaggerate differences; use a line or dot plot if the range is narrow.

### Color and Encoding

- **Be colorblind-safe.** Use palettes such as Okabe-Ito, ColorBrewer, or `seaborn` "colorblind". Never rely on red vs. green alone.
- **Survive grayscale.** Pair color with marker shape or line style (solid / dashed / dotted).
- **Keep encodings consistent across figures.** If "Ours" is the dark blue solid line with circles in Figure 3, it must be the same in every figure.
- **Make "Ours" stand out.** Use the most saturated color and a thicker line for your method; mute baselines.
- **Prefer direct labels over legends.** Label lines at their endpoints when there are 5 or fewer series.

### Matplotlib Starter

```python
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.size": 8, "axes.labelsize": 8, "legend.fontsize": 7,
    "xtick.labelsize": 7, "ytick.labelsize": 7,
    "font.family": "serif",          # match the paper body font
    "pdf.fonttype": 42,              # embed TrueType fonts (some venues reject Type 3)
    "ps.fonttype": 42,
    "axes.spines.top": False, "axes.spines.right": False,
})
fig, ax = plt.subplots(figsize=(3.25, 2.2))   # single-column width in inches
# ... plot ...
fig.tight_layout()
fig.savefig("fig_main.pdf", bbox_inches="tight")
```

## 5. Qualitative Comparisons

- **Pick representative cases, then add a failure case.** Cherry-picking only best cases erodes trust; one honest failure example strengthens it.
- **Align and crop consistently.** Same crop, same order of methods in every row, ground truth at a fixed position.
- **Point to the difference.** Use zoomed insets or boxes to direct the eye to the region that matters.
- **State selection protocol.** Say whether examples were random, chosen by a rule, or hand-picked.

## 6. Captions

A skimming reviewer reads captions instead of body text. A good caption has three parts:

1. **What is shown:** setting, dataset, and notation ("Accuracy vs. inference FLOPs on ImageNet-1k.").
2. **How to read it:** encodings that are not obvious ("Shaded bands show std over 5 seeds; dashed lines are training-only paths.").
3. **The takeaway:** one sentence with the claim ("Our method dominates the Pareto frontier at every compute budget.").

- Figure captions go **below** the figure; table captions go **above** the table.
- Put `\caption{...}` before `\label{...}` so references resolve correctly.
- Start the caption with a bold short title if the venue style allows (`\textbf{Scaling behavior.} ...`).

## 7. Figure Placement in LaTeX

- Use `[t]` placement for most floats; avoid `[h!]` chains that break page flow.
- Place each figure close to (and after) its first reference in the text.
- Use `figure*` for full-width figures in two-column formats; they always float to the top of a later page.
- Use `\subcaption` (or `subfigure` from `subcaption`) for multi-panel figures, and label panels (a), (b), (c) so the text can reference them.
- Never shrink fonts or margins to fit; cut or move content to the appendix instead.

## Figure Checklist

- [ ] Does every figure have a one-sentence takeaway stated in its caption?
- [ ] Is every figure referenced in the text before (or near) where it appears?
- [ ] Are all fonts readable when printed at actual size?
- [ ] Are colors colorblind-safe and consistent across figures?
- [ ] Are variance bars present and defined?
- [ ] Do module names and symbols match the Method text exactly?
- [ ] Are fonts embedded in exported PDFs (no Type 3 fonts)?
