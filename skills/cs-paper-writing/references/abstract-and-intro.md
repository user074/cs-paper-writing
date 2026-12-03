# Abstract and Introduction Guide

> **Layer 2: CS top-tier writing basics.** The section logic and templates here are adapted from
> [Master-cai/Research-Paper-Writing-Skills](https://github.com/Master-cai/Research-Paper-Writing-Skills)
> (MIT), which organizes Prof. Peng Sida's research-writing notes. The templates decide *what* each
> sentence says. `elements-of-style.md` decides *how* it says it, so apply it to every sentence you draft
> from these skeletons.

Use this reference when drafting or revising the Abstract or Introduction. Write the Introduction first and the Abstract last, after the story and results are locked. Revise both many times.

## Part 1: Abstract

### Pre-Writing Questions

Answer these four before drafting. Questions 1 and 4 matter most.

1. What technical problem do we solve, and why is there no well-established solution?
2. What is our technical contribution?
3. Why does our method work, in essence?
4. What technical advantage and new insight do we provide?

### Three Abstract Templates

**Template A: Challenge → Contribution.** Use this when the contribution itself is the story.

1. Task.
2. The technical challenge of prior methods, specifically the one we solve.
3. One or two sentences introducing the technical contribution. Name it with a readable, self-contained term and skip step-by-step details.
4. Benefits of the contribution.
5. A quantitative summary of the experiments.

**Template B: Challenge → Insight → Contribution.** This is the recommended default.

1. Task.
2. The technical challenge of prior methods.
3. One clear sentence stating the core insight for solving the challenge.
4. One or two sentences introducing the contribution that implements the insight.
5. Benefits of the novelty.
6. A quantitative summary of the experiments.

**Template C: Multiple Contributions.** Use this when two or three contributions each carry their own advantage.

1. Task.
2. Optionally, a one-sentence contrast with prior methods.
3. Contribution 1, paired with its technical advantage, in one sentence.
4. Contribution 2, paired with its technical advantage, in one sentence.
5. Contribution 3, paired with its technical advantage, in one sentence.
6. A quantitative summary of the experiments.

### Sentence Skeletons (Template B)

```
[Task sentence: what output from what input, or why the task matters].
[Prior methods] achieve [X], but [fail at Y] because [root technical reason].
Our key idea is to [insight].
To this end, we propose [Name], a [readable technical term] that [what it does].
[Benefit: why the insight resolves the challenge].
Experiments on [benchmarks] show that [Name] [main quantitative result].
```

### Abstract Checklist

- Can a reader identify the task, the challenge, the insight or contribution, and the headline result in one pass?
- Is every claim backed by evidence in the paper, with the same numbers?
- Are technical terms self-contained, so the reader never feels a jump? Naming the contribution readably is the hardest and most important skill here.
- Does each sentence carry one message (*omit needless words*; *definite, specific, concrete*)?

**Examples:** `examples/abstract/template-a.md`, `examples/abstract/template-b.md`, `examples/abstract/template-c.md`. A fully edited Template B abstract and sentence-by-sentence edits are in `examples/layer1-edits.md`. Systems and NLP abstracts are in `examples/cross-domain.md`.

## Part 2: Introduction

### Logic: Plan Backward, Write Forward

**Plan backward.** Answer these before writing:

1. What technical problem do we solve, and why is there no well-established solution?
2. What do we contribute: a new task, metric, technical problem, or technique?
3. Why does the contribution solve the challenge, and what new insight does it bring?
4. How can prior methods lead the reader naturally to our challenge and our insight?

**Write forward** in five parts:

1. Task and applications, with the target metrics.
2. Prior methods, leading to the exact root technical challenge (limitation + technical reason).
3. Our pipeline, and why it works (the insight).
4. A summary of the experiments.
5. Contributions, as explicit and verifiable bullets.

```latex
\section{Introduction}
% Task and application
% Technical challenge of previous methods (limitation + technical reason)
% Our pipeline for solving the challenge, and why it works
% Experiments
% Contributions
```

### Part A: Opening with Task and Application (Pick One)

- **Version 1, niche task:** Define the task, then give its applications.
  `[Task] aims to recover/estimate [output] from [input]. It has applications in [A], [B], and [C].`
- **Version 2, familiar task:** Skip the definition and open with why the application matters, plus the target requirement (accuracy, efficiency, robustness).
  `[Task] underpins [A], [B], and [C], all of which require [requirement].`
- **Version 3, new setting within a general task:** Start with the general task's value, then narrow to this paper's setting, inputs, outputs, and boundaries. Recommended when the setting is new.
  `[General task] has applications in .... This paper focuses on the setting of recovering [output] from [input].`
- **Version 4, open with the challenge:** For familiar tasks, state the importance, summarize how prior methods work, and expose the failure case and its technical reason, all in paragraph 1. The reader knows what you solve immediately.
  `[Importance]. Given [input], prior methods typically .... Although effective in many cases, they fail at [Y] because [reason].`

**Examples:** `examples/introduction/version-1-task-then-application.md`, `examples/introduction/version-2-application-first.md`, `examples/introduction/version-3-general-to-specific-setting.md`, `examples/introduction/version-4-open-with-challenge.md`

### Part B: The Technical Challenge (Most Important; Pick One)

Discuss prior work only as it relates to the exact challenge you solve. State both the observable **limitation** and its **technical reason**. The goal is to make the reader curious how the challenge can be solved.

- **Version 1, existing task (standard chain):** General challenge → traditional methods and their limitation → recent methods (group 1), their limitation, and the reason → recent methods (group 2) and the remaining limitation, which is your target.
  `This problem is challenging because .... Traditional methods .... However, they .... Recently, ... methods .... However, they ... because ....`
- **Version 2, existing task with a classical root:** Mainstream methods and their limitation → a classical line with a related intuition, and why it fell short → modern methods and the unresolved reason → bridge to your method. Use this when your insight has historical support.
  `A typical approach to this problem is [insight], which has long been explored .... However, these methods still ... because ....`
- **Version 3, novel task (no direct baselines):** State the goal, say it is challenging for N reasons, and decompose them, giving the limitation and the technical cause for each.
  `Our goal is .... This problem is challenging for three reasons. First, .... Second, .... Finally, ....`

**Examples:** `examples/introduction/technical-challenge-version-1-existing-task.md`, `examples/introduction/technical-challenge-version-2-existing-task-insight-backed-by-traditional.md`, `examples/introduction/technical-challenge-version-3-novel-task.md`, `examples/introduction/novel-task-challenge-decomposition.md`

### Part C: Introducing Your Pipeline (Pick One)

Before writing, answer four questions: What challenge does the pipeline solve? What is the contribution? Why does it work, in essence? What advantages does it have over prior methods? For a novel task, skip the last one.

- **Version 1, one contribution with several advantages:**
  `We propose [Name], a [framework/representation] for [task]. The basic idea is illustrated in Figure 1. Our innovation is [one sentence]. Specifically, [how it works]. In contrast to previous methods, [advantage 1]. Another advantage is that [advantage 2].`
- **Version 2, two coupled contributions:** Present contribution 1 and its advantage, then the challenge that remains (`However, ...`), then contribution 2 as the direct response.
- **Version 3, a new module on an existing pipeline:**
  `Inspired by [prior pipeline], .... Our innovation is introducing [module]. We observe that .... Considering that ..., we .... In contrast to [generic alternative], our module ....`
- **Version 4, observation-driven:**
  `Our innovation is .... We observe that [intuitive observation]. Considering that ..., we [implementation]. This leads to [advantage] and achieves [gain].`

The "one sentence for the key novelty" is a core skill. Make it concrete enough that a reviewer could explain the idea back to you.

**Examples:** `examples/introduction/pipeline-version-1-one-contribution-multi-advantages.md`, `examples/introduction/pipeline-version-2-two-contributions.md`, `examples/introduction/pipeline-version-3-new-module-on-existing-pipeline.md`, `examples/introduction/pipeline-version-4-observation-driven.md`

### Introduction Anti-Patterns

- **Naive-baseline patching:** Never present a naive solution and then describe your paper as fixes on top of it. Even when the work is incremental, this framing makes it read as obvious, kills curiosity, and invites low novelty scores. Frame around the root challenge instead.
- **Hiding behind abstract terms:** If the method is simple, do not hide the concrete design behind buzzwords and new terminology to create an illusion of novelty. Reviewers read this as shallow. Explain the actual mechanism (*be clear*; *prefer the standard to the offbeat*). See `examples/introduction/pipeline-not-recommended-abstract-only.md`.

## Part 3: Contribution Bullets

End the Introduction with two to four bullets. Each must be **specific** and **verifiable**, pointing to a section, table, or theorem, and all bullets must use **parallel form** (*express coordinate ideas in similar form*).

- **Weak:** "We propose a novel framework for efficient inference."
- **Strong:** "We propose RouteKV, a token-level cache router that reduces KV-cache memory by 3.1× at equal accuracy on four long-context benchmarks (Section 5.2)."

Rules:

- Give each bullet one contribution type: task, method, theory, empirical finding, or resource.
- Do not list "extensive experiments" as a contribution. State the finding the experiments reveal.
- Bullets must match the Abstract and Conclusion exactly, with the same numbers and terms.
- Every bullet needs an entry in the Claim | Evidence map (`reviewer-audit.md`).

## Part 4: Title and Method Name

- The title names the task and the key idea or result (see `submission-checklist.md` Section 5).
- Choose a short, pronounceable method name that is not already a well-known model or system, and use it identically everywhere.

## Introduction Checklist

- Does the first sentence of each paragraph state its message, and does each paragraph carry only one?
- Are the technical challenge, its technical reason, and the mechanism that solves it all explicit?
- Is every claim aligned with experimental evidence?
- Is terminology stable across all sections?
