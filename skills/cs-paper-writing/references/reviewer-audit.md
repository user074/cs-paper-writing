# Pre-Submission Reviewer Audit Guide

> **Layer 2: CS top-tier writing basics.** Adapted from
> [Master-cai/Research-Paper-Writing-Skills](https://github.com/Master-cai/Research-Paper-Writing-Skills)
> (MIT), which organizes Prof. Peng Sida's research-writing notes. Apply `elements-of-style.md` to every
> sentence you write from this guide.

Use this reference to audit claim-evidence alignment or run an adversarial pre-submission review from a skeptical top-conference reviewer's perspective.

## Hard Rule: Claim-Evidence Alignment

Every major claim, especially in the Abstract and Introduction, must be:

1. Technically accurate, and
2. Explicitly supported by experimental or theoretical evidence in the paper.

When auditing a draft, produce a compact table mapping every major claim:

`Claim: ... | Evidence: (Table/Figure/Section/Proof) | Status: supported / needs evidence`

If any claim is marked `needs evidence`, either add the missing experiment or proof, or weaken or remove the claim.

## What Gets Papers Accepted, and Rejected

Acceptance usually requires three things: a sufficient contribution (a new task, pipeline, module, design finding, experimental finding, or insight), better results than prior methods under fair comparison, and enough comparisons and ablations.

| Rejection dimension | Typical failure signals |
|---|---|
| 1. Insufficient contribution | The targeted failure case is too common or trivial; the technique is well explored and the gain is predictable. |
| 2. Unclear writing | Missing technical details make the work irreproducible; a module lacks clear motivation. |
| 3. Weak empirical effect | The improvement is marginal; absolute performance is still not strong enough for the venue. |
| 4. Incomplete evaluation | Missing ablations, baselines, or metrics; datasets too simple to prove the method works. |
| 5. Problematic method design | Unrealistic setting; technical flaws; needs per-scenario tuning; new limitations outweigh the benefits. |

## Five-Dimension Adversarial Review Checklist

Answer every question below using explicit evidence from the draft. Mark each item `pass`, `needs revision`, or `needs new experiment`.

### 1. Contribution

- What genuinely new knowledge or insight does this paper give the community?
- Are we solving a meaningful failure case rather than a trivial or already-solved one?
- Is the technical idea non-obvious beyond standard practice?
- Is the empirical or theoretical gain surprising or insightful rather than a predictable incremental bump?
- Is there at least one clear novelty type (task, pipeline, module, design finding, or theoretical insight)?

### 2. Writing Clarity

- Can a knowledgeable reader reproduce the method from the paper alone?
- Does every key module have explicit motivation tied to a stated challenge?
- Are terminology and mathematical notation 100% consistent across all sections, figures, and tables?
- Does every paragraph carry one clear message stated in its first sentence with Old -> New flow?
- Does the prose pass the Sentence-Level Audit in `elements-of-style.md` (no needless words, no overstatement, concrete claims)?
- Are figures and tables self-contained and readable on a quick skim?

### 3. Experimental Strength

- Are improvements over strong baselines meaningful rather than marginal noise?
- Is absolute performance competitive for the target conference venue?
- Are gains consistent across multiple datasets, settings, or metrics (with variance reported)?
- Are both strengths and failure cases reported honestly?

### 4. Evaluation Completeness

- Is there an ablation study for every key design choice and claimed contribution?
- Are all strong, recent baselines included under fair, identical evaluation protocols?
- Are the evaluation metrics standard and sufficient for this task?
- Are the datasets or scenarios challenging enough to validate real effectiveness?
- Are comparison and ablation protocols clearly documented?

### 5. Method Design Soundness

- Is the experimental setting realistic for practical use?
- Does the method contain hidden technical flaws or unreasonable assumptions?
- Is the method robust without heavy per-case hyperparameter tuning?
- Do the benefits clearly outweigh added complexity, compute overhead, and new limitations?
- Could a skeptical reviewer argue that the net value over simpler baselines is negative?

## Adversarial Revision Loop

1. Read the draft as a skeptical reviewer looking for reasons to reject.
2. Score all five dimensions with explicit citations to the draft (`pass`, `needs revision`, `needs new experiment`).
3. Prioritize fixing unsupported claims, missing ablations, weak motivation, and unclear method details.
4. Revise the draft and re-audit until no high-risk rejection triggers remain.
