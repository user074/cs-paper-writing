# Layer 1 Edits of the Example Bank

The excerpts in this example bank are the original published wording. They show strong section *logic*, but many of their sentences break Layer 1 rules (`references/elements-of-style.md`). This file pairs each such sentence with an edited version, so you learn both the structure and the style.

**Rules these edits follow.** Use the same rules when you edit a user's draft:

1. **Change the wording, never the claim.** The edits do not add numbers, thresholds, datasets, or stronger verbs that the source does not support.
2. **When a concrete version needs evidence the draft lacks, insert a placeholder.** Use `[X]` and ask the author for the value. Do not invent one.
3. **Keep terms of art.** "Novel view synthesis" is a task name, so its "novel" stays. "A novel representation" is self-praise, so it goes.
4. **Keep signposts that serve the template.** In Template B, "Our key idea is ..." marks the insight sentence for a skimming reviewer. Shorten what follows it, but keep the marker when the template depends on it.

---

## Abstract, Template B (Challenge → Insight → Contribution)

Source: `abstract/template-b.md`

| # | Original | Edited | Rules applied |
|---|---|---|---|
| B1 | In recent years, generative models have undergone significant advancement due to the success of diffusion models. | Diffusion models have advanced generative modeling. | Grand opener cut; *significant* reserved for statistics; nominalization ("undergone advancement") → verb; *omit needless words* |
| B2 | The success of these models is often attributed to their use of guidance techniques, such as classifier and classifier-free methods, which provides effective mechanisms to tradeoff between fidelity and diversity. | Guidance techniques, such as classifier and classifier-free guidance, let these models trade fidelity for diversity. | *Omit needless words*; *active voice*; "provides effective mechanisms to" → verb |
| B3 | However, these methods are not capable of guiding a generated image to be aware of its geometric configuration, e.g., depth, which hinders the application of diffusion models to areas that require a certain level of depth awareness. | However, existing guidance ignores the geometry of the generated image, such as its depth, which limits diffusion models in applications that need depth awareness. | *Positive form* ("not capable of" → "ignores"); "a certain level of" cut; *omit needless words* |
| B4 | To address this limitation, we propose a novel guidance approach for diffusion models that uses estimated depth information derived from the rich intermediate representations of diffusion models. | We therefore guide diffusion models with depth estimated from their own intermediate representations. | *Place yourself in the background* ("novel" cut); qualifier "rich" cut; "depth information derived from" → "depth estimated from" |
| B5 | Some recent works have shown that learning implicit neural representations of 3D scenes achieves remarkable view synthesis quality given dense input views. However, the representation learning will be ill-posed if the views are highly sparse. | Implicit neural representations of 3D scenes synthesize high-quality views from dense inputs, but learning them becomes ill-posed when the views are sparse. | Intensifier "remarkable" removed (if the paper reports a metric, cite it: `[PSNR X dB]`); qualifier "highly" cut; two loose sentences joined around the contrast |
| B6 | To solve this ill-posed problem, our key idea is to integrate observations over video frames. | Our key idea is to combine observations across video frames. | *Omit needless words*: the previous sentence already names the problem. The signpost stays for Template B. In free-form prose, "We combine observations across video frames." is enough. |
| B7 | To this end, we propose Neural Body, a new human body representation which assumes that the learned neural representations at different frames share the same set of latent codes anchored to a deformable mesh | We propose Neural Body, a human body representation in which the neural representations of all frames share one set of latent codes anchored to a deformable mesh, | "To this end", "new", "learned", and "assumes that" cut; *definite, specific, concrete* ("one set" instead of "the same set of") |

**Edited Template B abstract, assembled** (the Neural Body example):

> This paper addresses novel view synthesis of a human performer from a sparse set of camera views. Implicit neural representations of 3D scenes synthesize high-quality views from dense inputs, but learning them becomes ill-posed when the views are sparse. Our key idea is to combine observations across video frames. We propose Neural Body, a human body representation in which the neural representations of all frames share one set of latent codes anchored to a deformable mesh, so observations across frames integrate naturally. The deformable mesh also gives the network a geometric prior, which makes learning 3D representations more efficient. Experiments on `[datasets]` show that Neural Body `[main quantitative result]`.

The source says "a very sparse set of camera views". The edit drops "very". If the sparsity is the point, state the number of views: `[N] views`.

## Abstract, Template C (Multiple Contributions)

Source: `abstract/template-c.md`

| # | Original | Edited | Rules applied |
|---|---|---|---|
| C1 | This paper introduces a novel contour-based approach named deep snake for real-time instance segmentation. | We propose deep snake, a contour-based approach to real-time instance segmentation. | "novel" cut; *active voice* with "we" |
| C2 | ...we propose to use circular convolution in deep snake, which better exploits the cycle-graph structure of a contour compared against generic graph convolution. | ...deep snake uses circular convolution, which exploits the cycle-graph structure of a contour better than generic graph convolution does. | "propose to use" → "uses"; *keep related words together* (the comparison sits next to "better") |
| C3 | ...a two-stage pipeline for instance segmentation: initial contour proposal and contour deformation, which can handle errors in object localization. | ...a two-stage pipeline of contour proposal and contour deformation that handles errors in object localization. | "can handle" → "handles"; *omit needless words* |

## Introduction

| # | Source file | Original | Edited | Rules applied |
|---|---|---|---|---|
| I1 | `introduction/pipeline-version-1-one-contribution-multi-advantages.md` | In this paper, we introduce a novel implicit neural representation for dynamic humans, named Neural Body, to solve the challenge of novel view synthesis from sparse views. | We introduce Neural Body, an implicit neural representation of dynamic humans for novel view synthesis from sparse views. | The first "novel" is self-praise, so it is cut. The second is a term of art, so it stays. "to solve the challenge of" cut |
| I2 | `introduction/technical-challenge-version-3-novel-task.md` | Second, these already limited instances may vary significantly in pixel values. | Second, these few instances may vary widely in pixel values. | *significant* reserved for statistics. The hedge "may" stays because removing it would strengthen the claim. |
| I3 | `introduction/technical-challenge-version-2-existing-task-insight-backed-by-traditional.md` | ...a typical approach is leveraging the planar prior of manmade scenes, which has long been explored in literature. | ...a common approach uses the planar prior of man-made scenes, which the literature has long explored. | *Avoid fancy words* ("leveraging" → "uses"); *active voice* |
| I4 | `introduction/pipeline-version-2-two-contributions.md` | ...a class-specific prior preservation loss, which leverages the semantic prior on the class that is embedded in the model, and encourages it to generate diverse instances of the same class as our subject. | ...a class-specific prior-preservation loss, which uses the model's built-in semantic prior to keep generating diverse instances of the subject's class. | *Avoid fancy words*; *omit needless words*; hyphenated compound modifier |

## Method

| # | Source file | Original | Edited | Rules applied |
|---|---|---|---|---|
| M1 | `method/example-of-the-three-elements.md` | Given a viewpoint, we utilize the classical volume rendering techniques to render the Neural Body into a 2D image. | Given a viewpoint, we render Neural Body into a 2D image with classical volume rendering. | *Avoid fancy words* ("utilize"); *omit needless words*; consistent name (no article before "Neural Body") |
| M2 | `method/example-of-the-three-elements.md` | Inspired by [65, 56, 49], we choose the SparseConvNet [21] to efficiently process the structured latent codes, whose architecture is described in Table 1. | Following [49, 56, 65], we process the structured latent codes with SparseConvNet [21] (architecture in Table 1). | *Omit needless words*; citations sorted; "efficiently" cut unless efficiency is measured |

---

## A Counter-Example: Concrete Language Without Evidence

*Use definite, specific, concrete language* is the rule most likely to tempt an editor into inventing facts.

- **Draft:** "The baseline does not perform well on long inputs."
- **Wrong edit:** "The baseline fails on inputs longer than 4K tokens." This invents a threshold (4K) and strengthens "performs poorly" into "fails". Neither change has evidence behind it.
- **Right edit, without the data:** "The baseline's accuracy drops on inputs longer than `[N]` tokens (Table `[k]`)." Then ask the author for N and the table.
- **Right edit, when Table 3 shows it:** "The baseline's accuracy drops from 71% to 38% on inputs longer than 4K tokens (Table 3)."
