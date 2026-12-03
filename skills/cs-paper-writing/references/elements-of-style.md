# The Elements of Style for CS Papers

This file is the soul of the skill. Every sentence Claude writes or revises must pass these rules, whatever the section or venue. The section templates in the other reference files decide *what* to say. This file decides *how* each sentence says it.

The rules follow William Strunk Jr.'s *The Elements of Style* (1918; public domain) and the "Approach to Style" reminders E. B. White added in later editions. Rule names are paraphrased. All explanations and CS examples are original to this skill.

> "Vigorous writing is concise. A sentence should contain no unnecessary words, a paragraph no unnecessary sentences, for the same reason that a drawing should have no unnecessary lines and a machine no unnecessary parts." (Strunk, 1918)

**Never let a rule invent evidence.** Rules 4 and 5 push toward numbers and thresholds. A rewrite may only use facts the paper already reports. When the concrete version needs a value the draft lacks, write a placeholder (`[N]`, `Table [k]`) and ask the author. In the examples below, every number stands for a result the paper reports.

**Hard rules and soft defaults.** Rules marked *(soft)* are stylistic defaults that modern scientific English often relaxes. Apply them to remove real ambiguity, not mechanically. Everything else is a hard rule.

**How to apply:** When you revise, cite the rule you used. For example, write "Omit needless words: cut *it is worth noting that*." The author learns the rule along with the edit. When rules conflict, clarity for a skimming reviewer wins.

---

## Part I. Principles of Composition

### 1. Choose a suitable design and hold to it

Plan the paper, section, and paragraph before writing the prose. In a CS paper the design is the story: task → challenge → insight → method → evidence. Once you choose a structure, keep it. If the first results subsection runs Question → Setup → Result → Takeaway, every results subsection does.

- Outline first: one line per paragraph, each stating that paragraph's claim.
- Use the section templates in `abstract-and-intro.md`, `method-and-related-work.md`, and `experiments-and-conclusion.md` as the design.

### 2. Make the paragraph the unit of composition

One paragraph covers one topic. Begin with a topic sentence that states the paragraph's claim, and end the paragraph in agreement with that claim.

- **First-Sentence Test:** Read only the first sentence of every paragraph in a section. Those sentences alone should summarize the section.
- If a paragraph makes two claims, split it. If two paragraphs make the same claim, merge them.
- Respect a visual cap: about 10-12 lines in two-column formats and 4-7 lines in single-column formats.

| Weak | Strong |
|---|---|
| *We use the ImageNet dataset. It has 1.28M images. Our model uses a ViT-B backbone. Training takes 3 days. We observe that accuracy improves over the baseline.* | *Our router improves ImageNet accuracy by 2.1 points at equal compute.* (then setup and evidence that support this one claim) |

### 3. Use the active voice

The active voice is direct and names who acts. In CS papers the actor is usually "we", the method, or a component.

| Weak | Strong |
|---|---|
| An evaluation was conducted on three benchmarks. | We evaluate on three benchmarks. |
| It was found by Smith et al. that caching reduces latency. | Smith et al. found that caching reduces latency. |

Use the passive voice when the actor does not matter ("The weights are initialized from a Gaussian.") or when it keeps the familiar subject first and preserves Old → New flow (see `style-and-flow.md`).

### 4. Put statements in positive form

Say what *is*, not what is *not*. Negative statements are vague and make the reader do the work of inverting them.

| Weak | Strong | Evidence the strong version needs |
|---|---|---|
| The baseline does not perform well on long inputs. | The baseline's accuracy drops on inputs longer than `[N]` tokens (Table `[k]`). | The length threshold and the table. Do not upgrade "performs poorly" to "fails" unless the results show failure. |
| This is not an uncommon failure. | This failure is common. | None: same claim, positive form. |
| Prior work did not pay attention to memory. | Prior work ignored memory. | None, provided the original claim was accurate. |
| The method is not very sensitive to $\lambda$. | Accuracy varies by less than 0.3 points for $\lambda \in [0.1, 10]$. | A sensitivity sweep that reports exactly this range. |

See `examples/layer1-edits.md` for a worked counter-example of an edit that invents a threshold.

### 5. Use definite, specific, concrete language

Prefer the specific to the general and the measured to the vague. Reviewers trust numbers, named datasets, and named mechanisms.

| Weak | Strong |
|---|---|
| Our method significantly improves performance. | Our method raises top-1 accuracy from 76.2% to 79.0% (Table 2). |
| It works well in challenging settings. | It keeps 95% of its accuracy under 30% label noise. |
| We use a special technique to handle this. | We clip per-token gradients to norm 1.0. |

### 6. Omit needless words

Every word must do work. This does not mean every sentence must be short. It means no word can be removed without loss.

| Needless | Concise |
|---|---|
| it is worth noting that X | X |
| in order to | to |
| the fact that | that (or rephrase) |
| due to the fact that | because |
| is able to / has the ability to | can |
| a large number of | many (or the number) |
| in terms of accuracy | in accuracy (or rephrase) |
| it can be seen from Table 2 that | Table 2 shows that |
| we perform an analysis of | we analyze |
| for the purpose of | for, to |
| at this point in time | now |
| whether or not | whether |
| has been shown to be | is |
| the proposed method | [Name] (after it is introduced) |

Whole sentences can be needless too. Cut sentences that only announce what comes next ("In this section, we will describe...") unless they act as a real roadmap.

### 7. Avoid a succession of loose sentences

A loose sentence is two clauses joined by *and*, *but*, or *which*. A string of them reads as monotone and hides which idea matters. Vary the structure: subordinate the lesser idea, or split the sentence.

| Weak | Strong |
|---|---|
| The model is trained on web data, and it is then fine-tuned, and the results are reported on GLUE, which is a standard benchmark. | After pretraining on web data, we fine-tune the model and report results on the GLUE benchmark. |

### 8. Express coordinate ideas in similar form

Parallel content needs parallel grammar. This applies to lists, contribution bullets, table rows, subsection titles, and the rhythm of experiment subsections.

| Weak | Strong |
|---|---|
| Our contributions are: a new router; we also benchmark six methods; and releasing code. | We (1) propose a new router, (2) benchmark six methods, and (3) release our code. |
| Subsections: "Effect of depth", "How does width matter?", "Ablating the router" | "Effect of depth", "Effect of width", "Effect of the router" |

### 9. Keep related words together

Words that belong together should sit together. Keep the subject next to its verb and each modifier next to the word it modifies.

| Weak | Strong |
|---|---|
| Our method, which relies on a learned router that is trained with a contrastive loss on synthetic pairs, outperforms the baseline. | Trained with a contrastive loss on synthetic pairs, our learned router lets the method outperform the baseline. |
| We only evaluate on English. (ambiguous) | We evaluate only on English. |

### 10. In summaries, keep to one tense

CS papers follow a stable convention:

- **Present tense** for what the paper contains and for general truths: "Table 2 shows...", "Our method uses...", "Attention scales quadratically."
- **Past tense** for specific actions already completed: "We trained each model for 100K steps." Many authors also use present tense here. Choose one and stay with it.
- **Related Work:** use one tense throughout, usually present ("Smith et al. propose...").

Never switch tense within one paragraph without a reason.

### 11. Place the emphatic words of a sentence at the end

Readers remember the end of a sentence (the stress position) best. Put the new result, the number, or the insight there. Put familiar context at the start.

| Weak | Strong |
|---|---|
| A 12% gain over GPT-4 on GSM8K is achieved by our routing strategy. | On GSM8K, our routing strategy outperforms GPT-4 by 12%. |
| Quadratic memory is the main bottleneck, as our profiling shows. | Our profiling shows that the main bottleneck is quadratic memory. |

---

## Part II. An Approach to Style

These reminders are paraphrased from White's chapter, each applied to CS writing.

1. **Place yourself in the background.** The work is the subject, not the authors' cleverness. Avoid "we believe our elegant solution...". Let the evidence argue.
2. **Write in a way that comes naturally.** Do not imitate the inflated style of other papers. Plain sentences read as confident.
3. **Work from a suitable design.** Outline before you draft (Rule 1).
4. **Write with nouns and verbs.** Strong verbs carry meaning. Adjectives and adverbs usually signal a missing number. Turn nominalizations back into verbs ("perform an optimization of" → "optimize").
5. **Revise and rewrite.** Good papers go through many drafts. Each pass should target one level: structure, then claims, then flow, then sentences, then words.
6. **Do not overwrite.** Ornate prose ("a rich tapestry of", "the intricate interplay between") hides content. Name the concrete objects.
7. **Do not overstate.** Calibrate every claim to its evidence. "Proves" needs a proof. "Solves" needs a solved problem. "Always" needs no counterexample. Overstatement makes reviewers distrust the rest of the paper.
8. **Avoid qualifiers.** *Very, rather, quite, fairly, pretty, somewhat, extremely* weaken writing. Replace them with a number or delete them.
9. **Do not explain too much.** Trust the reader. Do not restate an equation in words immediately after a sentence that already gave the intuition. Do not tell the reader what is "interesting".
10. **Make sure the reader knows who is speaking.** Separate your claims, prior work's claims, and established fact. "It is believed that..." hides the source, so cite it or own it.
11. **Avoid fancy words.** *utilize* → use; *facilitate* → help, enable; *methodology* → method; *leverage* → use; *paradigm* → approach; *commence* → start; *in order to* → to.
12. **Be clear.** Clarity beats brevity and elegance. Resolve every ambiguous *it*, *this*, *which*, and *they*. Define every term at first use.
13. **Do not inject opinion.** Cut *obviously, clearly, of course, unfortunately, surprisingly* unless the evidence supports the judgment. "Obviously" annoys a reviewer for whom it was not obvious.
14. **Use figures of speech sparingly.** "Bridge the gap", "holy grail", "silver bullet", and "unlock the potential" are clichés. Say what actually changes.
15. **Do not take shortcuts at the cost of clarity.** Define acronyms and symbols at first use. Do not use undefined abbreviations ("w.r.t.", "SOTA") in formal prose without need.
16. **Prefer the standard to the offbeat.** Use the field's conventional terms, notation, metric names, and section names. Novel terminology must earn its place.

---

## Part III. Elementary Rules of Usage

These are the usage rules that most often fail in CS drafts.

1. **Use the serial comma.** Write "accuracy, latency, and memory", and do it consistently throughout the paper.
2. **Enclose parenthetic expressions between commas.** "The router, unlike prior gating networks, is trained jointly." Write "e.g.," and "i.e.," with a following comma (American style).
3. **Put a comma before a conjunction that joins two independent clauses.** "The model converges quickly, but it overfits on small data."
4. **Do not join independent clauses with a comma.** "The model converges quickly, it uses fewer steps" is a comma splice. Use a period, a semicolon, or a conjunction. Watch *however*: "X improves; however, Y degrades."
5. **Do not break sentences in two.** "Which is why we propose X." is a fragment. Join it to the previous sentence.
6. **A participial phrase at the start of a sentence must refer to the grammatical subject.** This is the most common grammar error in CS papers.
   - Wrong: *Using the router, accuracy improves by 2 points.* (Accuracy does not use the router.)
   - Right: *Using the router, we improve accuracy by 2 points.* or *With the router, accuracy improves by 2 points.*
7. **Possessives and contractions.** Write "its" (possessive) and "it's" (= it is); avoid contractions entirely in formal papers. Write "the model's output", not "the output of the model of ours".

---

## Part IV. Words and Expressions Commonly Misused in CS Papers

| Expression | Guidance |
|---|---|
| **which / that** | Use *that* for restrictive clauses (no comma) and *, which* for non-restrictive clauses. "The layer that we prune" vs. "The final layer, which we prune, ..." |
| **less / fewer** | *Fewer* for countable things (fewer parameters), *less* for mass quantities (less memory). |
| **data** *(soft)* | Pick singular or plural and use it consistently. |
| **allow to** | "allows to compute" is ungrammatical. Use "allows us to compute", "allows computing", or "enables". |
| **respectively** *(soft)* | Use it only for two parallel lists in matching order. Prefer to avoid it, because it forces the reader to map back. |
| **comprise** | The whole comprises the parts. Avoid "is comprised of" and use "consists of". |
| **due to** *(soft)* | Traditional usage limits it to an adjective after *be* ("The gain is due to caching"). Modern technical English accepts "due to" as "because of". Change it only when the sentence is clumsy. |
| **since / as** *(soft)* | Causal *since* and *as* are standard. Switch to "because" only when the time reading is plausible ("Since the update, loss has dropped"). |
| **while** *(soft)* | Contrastive *while* is standard. Switch to "whereas" only when the time reading is plausible ("While training, the loss spikes"). |
| **significant** | Reserve it for statistical significance (state the test). Otherwise give the number. |
| **novel** | Let reviewers judge novelty. Use it at most once, if at all. |
| **different** | Often needless: "three different datasets" → "three datasets". |
| **interesting / important** | Show why instead of asserting it. |
| **etc.** | Avoid it in technical lists, and never use it after "e.g.". Give the full list or say "such as". |
| **e.g. / i.e.** | *e.g.* = for example (a partial list); *i.e.* = that is (an equivalent restatement). |
| **orders of magnitude** | Each order is a factor of 10. Do not use it for 3×. |
| **exponentially** | Only for an actual exponential relation. |
| **optimal / optimize** | "Optimal" requires a proof of optimality. Otherwise use "best" or "improve". |
| **robust / scalable / efficient** | Use each only when an experiment measures that property. |
| **compared to / compared with** *(soft)* | Traditionally, *compared with* examines differences and *compared to* likens. Most readers do not notice the difference, so be consistent rather than strict. |
| **affect / effect** | *Affect* is usually a verb; *effect* is usually a noun. |
| **former / latter** *(soft)* | They force the reader to look back. Repeat the noun when the referents are more than a few words apart. |
| **percent vs. percentage points** | 70% → 75% is +5 percentage points (pp), or a 7.1% relative gain. State which you mean. |
| **state of the art** | Hyphenate when it is an adjective ("a state-of-the-art model"), not when it is a noun ("the state of the art"). Avoid "SOTA" in prose. |
| **and/or** | Rewrite it: "A, B, or both". |

---

## Part V. Matters of Form for CS Papers

- **Numbers:** Spell out one through nine in prose unless a unit follows ("three datasets", "3 ms"). Keep decimal places consistent within a comparison. Write "2.3×" for multiplication, not "2.3x".
- **Compound modifiers:** Hyphenate them before a noun ("long-context inference") but not after ("the context is long").
- **Cross-references:** Capitalize them ("Table 2", "Section 3", "Figure 1a") and keep abbreviations consistent ("Fig." everywhere or "Figure" everywhere).
- **Sentence openers:** Do not start a sentence with a symbol, a numeral, or a citation. Write "The variable $x$..." and "Twelve models...".
- **Citations are not nouns:** Write "Smith et al. [12] show...", not "[12] shows...".
- **Person:** Use "we" consistently, even for a single author, as most CS venues do. Never write "the authors".
- **Footnotes:** Use them sparingly, for asides that would break flow.

---

## Part VI. Sentence-Level Audit

When polishing any passage, check every sentence against this list. Report the rules you applied.

- [ ] **Omit needless words:** Can any word or phrase be removed without loss?
- [ ] **Active voice:** Is the actor named, unless passive preserves flow?
- [ ] **Positive form:** Is any "not" phrase better stated positively?
- [ ] **Definite, specific, concrete:** Is every vague claim replaced by a number, a name, or a mechanism?
- [ ] **Related words together:** Are subject and verb close, and does each modifier sit next to its target?
- [ ] **Emphatic words at the end:** Does the sentence end on its new information?
- [ ] **Parallel form:** Are coordinate ideas in the same grammatical form?
- [ ] **One tense:** Is the tense consistent within the paragraph?
- [ ] **Do not overstate:** Is every claim calibrated to its evidence?
- [ ] **Avoid qualifiers and fancy words:** Are *very*, *utilize*, *leverage*, and similar words gone?
- [ ] **Dangling participles:** Does each opening phrase refer to the subject?
- [ ] **Misused words:** Have *which/that*, *less/fewer*, *allow to*, and *significant* been checked? Have the *(soft)* rules been applied only where there is real ambiguity?
- [ ] **No invented evidence:** Does every number, threshold, and strengthened verb come from the paper's own results?
