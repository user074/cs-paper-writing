# Method and Related Work Guide

> **Layer 2: CS top-tier writing basics.** Adapted from
> [Master-cai/Research-Paper-Writing-Skills](https://github.com/Master-cai/Research-Paper-Writing-Skills)
> (MIT), which organizes Prof. Peng Sida's research-writing notes. Apply `elements-of-style.md` to every
> sentence you draft from these templates.

Use this reference when drafting or revising the Related Work or Method sections.

## Part 1: Related Work

### Workflow

1. List the directly competing and most recent baseline papers first. Never hide the strongest baselines.
2. Group the literature into two to four technical topics, never by year alone. For example: mainstream methods for the task, methods closest to your core idea, and auxiliary techniques you build on.
3. For each topic, summarize the shared paradigm, then the key limitation relevant to your challenge.
4. End each topic by stating how your work differs.

### Paragraph Template

1. **Topic sentence:** the scope of this group (*make the paragraph the unit of composition*).
2. **Representative methods:** a compact synthesis of the shared mechanism, not a list.
3. **Limitation:** tied to your target technical challenge, with its technical reason.
4. **Distinction:** one or two sentences on how your method differs and which limitation it addresses.

### Rules

- **Avoid laundry lists.** Never write "A did X. B did Y. C did Z." That is a *succession of loose sentences*. Synthesize what the group shares instead.
- **Contrast in technical terms, not marketing terms.** Compare mechanisms, assumptions, and failure modes.
- **Be fair.** Critique assumptions and trade-offs objectively (*do not inject opinion*).
- **Cover the field.** Every core claim needs complete citation coverage.

## Part 2: Methodology

### Step 0: Pre-Writing Questions

Before writing, list every module in the pipeline. For each one, answer three questions, ideally in a table or mind map:

1. **How does it run?** Its workflow, from input to output.
2. **Why do we need it?** The problem it addresses.
3. **Why does it work?** Its technical advantage.

### Writing Steps

1. Sketch the pipeline figure.
2. Map the Method subsections from the sketch, one subsection per module.
3. Plan each subsection's three elements: motivation, design, and advantage.
4. Write the **module design first**. It is the concrete backbone.
5. Add the motivation and technical advantages afterward.

```latex
\section{Method}
% Overview: setting, core contribution, pointer to the pipeline figure, map of subsections
% 3.1 Module 1: motivation -> design -> advantage
% 3.2 Module 2: motivation -> design -> advantage
% 3.3 Training / inference / implementation details
```

**Examples:** `examples/method/pre-writing-questions.md`, `examples/method/section-skeleton.md`

### The Overview Subsection

1. One or two sentences on the task setting (inputs and outputs).
2. One or two sentences on the core contribution.
3. A pointer to the overview figure, if the pipeline is novel.
4. A map of what each subsection covers. Make it a logical roadmap, not a table of contents.

**Example:** `examples/method/overview-template.md`

### The Module Triad (Each Module Subsection)

1. **Motivation:** problem-driven. Because problem X exists, we design module Y. State the specific failure before introducing the module, and keep the motivation independent of implementation details. Typical openings:
   `A remaining challenge is ...` / `However, directly applying ... leads to ...` / `Previous methods have difficulty in ...`
2. **Design:** first the data structures (the representation, network, or data structure), then the forward process in strict execution order.
   `We represent ... with .... Given [input], we first ..., then ..., and finally .... This produces [output], which is used for ....`
3. **Technical advantage:** why this design beats obvious alternatives, such as lower complexity, better gradient flow, or tighter invariance. Tie it to measurable behavior when possible.

**Examples:** `examples/method/example-of-the-three-elements.md` (a fully annotated Neural Body method section), `examples/method/module-triad-neural-body.md`, `examples/method/module-design-instant-ngp.md`, `examples/method/module-motivation-patterns.md`, `examples/method/neural-body-annotated-figure-text.md`

### The Three-Representation Rule

Present every complex mechanism in three complementary forms:

1. **Plain text for intuition:** what the component does and why, before any symbols.
2. **Equations or pseudocode for precision:** enough detail to replicate it (see `theory-and-math.md`).
3. **A diagram for architecture:** module names and symbols must match the prose word for word (see `figures-and-visuals.md`).

### Training, Inference, and Implementation Details

Separate training-time procedures (losses, regularization, schedules) from inference-time behavior. Put hyperparameters, normalization, and other practical details at the end of Method or in a dedicated Implementation Details subsection. Report complexity and overhead honestly.

### Clarity Check at Three Levels

1. **Logic:** After drafting, restate the Method's logic in a few lines. Is it smooth and easy to follow?
2. **Paragraph:** Does each first sentence tell the reader what the paragraph is about, with one message per paragraph?
3. **Sentence:** Is the *motivation of each sentence* explicit, so the reader always knows why it is there? Do sentences flow Old → New? Are key terms stable?

### Method Checklist

- Can a knowledgeable researcher reproduce every key module from the text and equations alone?
- Does every module have an explicit motivation connected to a challenge stated in the Introduction?
- Is every symbol introduced in prose before its first equation, with no collisions across subsections?
- Do figure labels, equation symbols, and prose terms match exactly?
- Does the narrative read as a principled design rather than an ad-hoc stack of patches?
