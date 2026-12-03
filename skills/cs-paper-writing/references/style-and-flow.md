# Flow and Coherence Guide

Use this reference when a draft is choppy or hard to follow, or when the user asks "does this flow?". It covers the levels above the sentence: how sentences link, how paragraphs build a section, and how a reviewer skims. For the sentence and word rules, see `elements-of-style.md`, which applies to every edit.

## 1. Section Level: Design for the Skim Test

Reviewers skim. Design each section so a skim recovers its argument.

- **Open with a functional roadmap.** Replace a mechanical table of contents ("Section 3.1 describes X") with a one- or two-sentence logical roadmap. Example: "To separate routing from capacity, we first formalize the routing objective (Section 3.1) and then analyze its convergence under fixed budgets (Section 3.2)."
- **Enforce parallel subsection rhythm.** This is *express coordinate ideas in similar form* applied at section scale. In Experiments, give every subsection the same arc: Question → Setup → Result → Takeaway.
- **Use bold lead-ins** (`\paragraph{...}`) for three to five related points, such as ablations, design choices, or limitations, so the hierarchy is visible at a glance.
- **Use temporary headings while drafting.** If the flow is weak, add a heading above every paragraph naming its role. Delete them before submission. They expose paragraphs that have no role or two roles.

## 2. Paragraph Level: Cohesion

- **First-Sentence Test** (*make the paragraph the unit of composition*): Every paragraph makes one claim, stated in its first sentence. Read only the first sentences of a section. They should form a coherent summary.
- **Old → New chaining** (Gopen and Swan, *The Science of Scientific Writing*, 1990): Begin each sentence with familiar information (the topic position) and end it with new information (the stress position). The next sentence picks up that new information as its topic.
  - Broken: "Attention layers scale quadratically with sequence length. Memory bottlenecks are caused by this scaling during long-context inference."
  - Fixed: "Attention layers scale quadratically with sequence length. This quadratic scaling creates severe memory bottlenecks during long-context inference."
- **Make every relation explicit.** Each sentence relates to the one before it by cause, contrast, consequence, refinement, or example. If the relation is not obvious, add the word that names it (see the list below), or reorder the sentences.
- **End in conformity with the beginning.** The last sentence of a paragraph should close the claim the first sentence opened, often with the takeaway or a bridge to the next paragraph.
- **Every sentence needs a reason to exist.** For each sentence, the reader should know why it is there. Cut or move any sentence that does not serve the paragraph's claim.

### Transition Words by Relation

Use these sparingly. Good Old → New chaining often makes them unnecessary.

| Relation | Words |
|---|---|
| Cause → effect | therefore, thus, hence, consequently, as a result, so |
| Contrast | however, in contrast, whereas, although, yet, instead, nevertheless |
| Comparison | similarly, likewise, in the same way |
| Example | for example, for instance, such as, in particular |
| Refinement | specifically, more precisely, in other words, that is |
| Addition | also, in addition, moreover (avoid chains of these) |
| Sequence | first, second, finally, then, next |
| Summary | in short, overall, in summary, to summarize |

## 3. Reverse-Outlining Audit

Run this audit whenever the user asks whether a section flows:

1. Write down the section's main claim (its thesis).
2. List the first sentence of every paragraph, in order.
3. Under each first sentence, list the paragraph's supporting points.
4. **Check the mapping.** Each topic sentence should advance the thesis, and each supporting point should support its topic sentence.
5. **Check for overlap and gaps.** No two paragraphs should make the same claim, and no step of the argument should be missing.
6. **Read as an outsider.** Every key noun should be understandable without hidden context, and every term defined before use.
7. Revise, split, merge, or cut any paragraph that fails to map cleanly.

If the reverse outline is easy to write, the section is well organized. If it is hard, the thesis or topic sentences are unclear. Fix those before editing sentences.

## 4. Terminology Consistency Check

Strunk's *prefer the standard to the offbeat* and *be clear*, applied paper-wide:

1. List the paper's core concepts: the method name, each module, the task, key metrics, and dataset names.
2. For each concept, find every surface form the draft uses, for example "router / gating network / selector / dispatcher".
3. Pick one canonical term per concept and replace every variant in the text, figures, tables, and captions.
4. Make capitalization and hyphenation identical everywhere ("pre-training" vs. "pretraining").
5. Define each acronym once at first use in the main text (and again in the Abstract if it appears there), then use it consistently.

Never vary terms for elegance. In technical writing, a new word signals a new concept.

`scripts/paper_lint.py` flags multiple names for "our method" and undefined acronyms to speed up this check.

## 5. Avoid Generic or Machine-Sounding Prose

Prose that reads as generic or auto-generated breaks several Elements of Style rules at once: *do not overwrite*, *avoid fancy words*, *use figures of speech sparingly*, and *use definite, specific, concrete language*. Reviewers increasingly flag it.

| Pattern | Examples | Fix |
|---|---|---|
| Inflated verbs | delve into, leverage, harness, unlock, unleash, empower, revolutionize | use, apply, enable, improve, or the precise verb |
| Empty intensifiers | crucial, pivotal, paramount, groundbreaking, remarkable, seamless, robust (without a robustness test) | delete it, or state the measured property |
| Grand openers | "In today's rapidly evolving landscape...", "In the era of large language models..." | open with the task or the problem |
| Vague framing nouns | landscape, realm, tapestry, paradigm shift, intricate interplay | name the actual objects |
| Formulaic transitions | Furthermore, Moreover, Additionally at the start of consecutive sentences | use Old → New chaining instead |
| Triplet padding | "efficient, scalable, and robust" with no evidence for each | keep only adjectives an experiment supports |
| Hollow summaries | "Overall, these results highlight the importance of..." | state the specific takeaway with a number |
| Self-praise | "our novel and elegant approach" | *place yourself in the background* |

When rewriting a user's draft, preserve the author's voice and technical content. Remove these patterns without adding new ones.

## 6. Ordered Editing Passes

When asked to "polish" a section with no further guidance, run these passes in order and report what changed, naming the rule behind each change:

1. **Design pass:** Reverse outline (Section 3). Fix the paragraph order, and split paragraphs that carry two messages.
2. **Claim pass:** Every claim has a number, a citation, or a pointer to a table, figure, or theorem. Apply *do not overstate*.
3. **Flow pass:** Check Old → New chaining and explicit relations. Give every "This" a noun ("This shows" → "This gap shows").
4. **Sentence pass:** Run the Sentence-Level Audit in `elements-of-style.md`.
5. **Word pass:** Check terminology consistency, misused words, qualifiers, fancy words, and machine-sounding phrases.
6. **Length pass:** *Omit needless words.* Most first drafts can lose 10-20% without losing content.
