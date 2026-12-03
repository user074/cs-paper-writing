# Theory, Notation, and Math Writing Guide

Use this reference when the paper contains theorems, lemmas, propositions, formal problem definitions, complexity analysis, or dense notation, or when the user asks to clean up equations.

## 1. Notation Discipline

- **Define before use.** Introduce every symbol in prose, with its type or domain, before its first equation: "Let $x \in \mathbb{R}^d$ denote the input embedding and $W \in \mathbb{R}^{d \times k}$ the projection."
- **One symbol, one meaning.** Never reuse a symbol for two objects, even in different sections. Check index letters ($i$, $j$, $t$, $k$) for collisions too.
- **Follow conventions.** Lowercase italic for scalars ($x$), bold lowercase for vectors ($\mathbf{x}$), bold uppercase for matrices ($\mathbf{W}$), calligraphic for sets and spaces ($\mathcal{X}$), blackboard bold for number sets and expectation ($\mathbb{R}$, $\mathbb{E}$). State the convention once in the Preliminaries.
- **Use macros.** Define `\newcommand{\loss}{\mathcal{L}}` etc. so notation changes are one-line edits and stay consistent.
- **Use operators properly.** `\operatorname{softmax}`, `\arg\max`, `\log`, `\exp`; never italic multi-letter names like $softmax$.
- **Provide a notation table** in the appendix for papers with more than about 15 symbols.

## 2. Equations

- **Equations are part of sentences.** Punctuate them, and do not start a sentence with a symbol.
- **Number only referenced equations.** Use `equation` for referenced ones and `equation*` / `\[ \]` otherwise; refer as "Eq. (3)" or `\eqref{}`.
- **Explain every term immediately after.** "where $\tau$ is the temperature and $\mathcal{N}(i)$ the neighbors of node $i$."
- **Give intuition first.** One sentence of what the equation achieves before the equation, one sentence of why after.
- **Split long equations** with `align` or `multline`; align at relation symbols.
- **Avoid displayed math for trivial definitions** that fit inline.

## 3. Theorems and Lemmas

### Statement Rules

- **State all assumptions explicitly**, either inside the statement or as numbered Assumptions (`Assumption 1 (Lipschitz smoothness)`) referenced by the theorem.
- **Make the statement self-contained.** A reader should understand the theorem without reading the proof.
- **Give the theorem a name** when it is the main result: `\begin{theorem}[Convergence of routing]`.
- **Quantify precisely.** Specify "for all", "there exists", constants, and dependence on problem parameters (with $O(\cdot)$ hiding only true constants).

### Interpretation Paragraph

Immediately after each main theorem, add a short paragraph answering:

1. **What does it say in plain words?**
2. **Why does it matter for the method?** Tie it to a design choice or an empirical observation.
3. **How tight or strong is it?** Compare with known bounds or lower bounds; state when it is vacuous.
4. **Are the assumptions realistic?** Name a setting where they hold and, honestly, where they fail.

### Proofs

- **Main text: proof sketch.** Give the key idea and the non-obvious step in 3-8 lines; defer the full proof to the appendix with an explicit pointer ("Full proof in Appendix B.2").
- **Appendix: full proof.** Restate the theorem before its proof. Break long proofs into lemmas. Justify every inequality step with the property used.
- **Do not overclaim.** If the result holds only for a simplified model (linear, infinite width, convex surrogate), say so in the statement or immediately after.

## 4. Formal Problem Definitions

- Use a `definition` environment for the task, objective, or setting when novelty lies in the formulation.
- State inputs, outputs, objective, constraints, and evaluation criterion.
- Contrast with the closest standard formulation in one sentence.

## 5. Complexity and Cost Analysis

- Report time and memory complexity in terms of named problem parameters (sequence length $n$, hidden size $d$, number of experts $E$).
- Compare against the main baselines in a small table.
- Back asymptotic claims with measured wall-clock or memory numbers; reviewers distrust asymptotics alone.

## 6. Theory-Experiment Link

- For each theoretical result, point to an experiment that tests its prediction (or an observation it explains).
- If theory and experiments disagree, report it and discuss why (assumption violation, finite-sample effects).

An annotated (fictional) theorem with its interpretation paragraph is in `examples/cross-domain.md`.

## Theory Checklist

- [ ] Every symbol is defined before use and used with one meaning only.
- [ ] Every theorem lists its assumptions and is understandable without its proof.
- [ ] Every main theorem has a plain-language interpretation and a tightness remark.
- [ ] Proof sketches appear in the main text; full proofs are in the appendix with pointers.
- [ ] Claims in Abstract and Introduction match the actual scope of the theorems.
- [ ] Equations are punctuated and only referenced equations are numbered.
