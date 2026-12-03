# Rebuttal and Author Response Guide

Use this reference when the user has received reviews and needs to write an author response (rebuttal), a response to a meta-review, or a revision cover letter for a journal-style or resubmission cycle.

## 1. Mindset

- **The audience is the Area Chair, not only the reviewer.** The AC reads every rebuttal quickly and decides whether concerns were resolved. Write so the AC can verify each resolution in seconds.
- **The goal is to move scores and give champions ammunition.** A positive reviewer needs concrete facts to defend the paper in discussion; a negative reviewer needs a reason to raise their score without losing face.
- **Be polite, factual, and brief.** Never argue with tone, never call a reviewer wrong without evidence, and never sound defensive.
- **Do not overpromise.** Only promise revisions you will actually make in the camera-ready version, and keep them feasible within the page limit.

## 2. Workflow

1. **Collect every concern.** Split each review into atomic concerns and label them (`R1-W1`, `R2-Q3`, ...).
2. **Classify each concern:**
   - **Misunderstanding:** The answer is already in the paper. Point to the exact section, line, table, or equation, and offer to clarify the text.
   - **Missing experiment:** Run it if feasible within the rebuttal window and report the numbers.
   - **Missing baseline or citation:** Add the comparison, or explain precisely why it is not applicable (different setting, concurrent work, unavailable code).
   - **Clarity issue:** Acknowledge and state the concrete text change.
   - **Fundamental disagreement:** Respond with evidence and reasoning; concede scope where honest.
   - **Out of scope:** Acknowledge value, explain why it is beyond this paper, and optionally add it to Limitations.
3. **Find shared concerns.** If two or more reviewers raise the same issue, answer it once in a "General Response" and reference it from each individual response.
4. **Prioritize by score impact.** Address the concerns that most likely drive low scores first and most thoroughly. Do not spend space on minor typos beyond a one-line acknowledgment.
5. **Draft, then cut.** Most venues impose strict character or page limits. Cut adjectives, preambles, and repeated thanks first.
6. **Check consistency.** Every new number must be reproducible and consistent with numbers in the paper and across responses.

## 3. Response Structure

### General Response (when allowed)

```
We thank all reviewers for their feedback. Reviewers found [strength 1] (R1, R3),
[strength 2] (R2), and [strength 3] (R1, R2, R4). We address shared concerns below
and individual questions in each response.

**G1. [Shared concern, e.g., Comparison with X].** [Answer + new result/table.]
**G2. [Shared concern].** [Answer.]

**Summary of revisions.** (1) ... (2) ... (3) ...
```

### Per-Concern Pattern

Use this three-beat pattern for every concern:

1. **Restate the concern in one short line** (bold or quoted) so the AC can scan.
2. **Answer directly in the first sentence** (yes / no / here is the number).
3. **Support with evidence** (new result, pointer to the paper, or reasoning) and **state the revision** you will make.

Example:

> **R2-W1: "The gains may come from extra parameters rather than the routing module."**
> The gains come from routing, not parameter count. We trained a parameter-matched baseline (+0.0M params vs. ours) under identical settings: it reaches 71.2 vs. 74.8 for ours (mean of 3 seeds, std ≤ 0.3). We will add this control to Table 3.

## 4. Phrase Bank

| Situation | Phrasing |
|---|---|
| Pointing to existing content | "This is reported in Table 4 (Sec. 5.2); we will make it more prominent." |
| Accepting a valid criticism | "We agree this is a limitation. We have [action] and will discuss it in Sec. 6." |
| Correcting a misunderstanding | "We apologize for the confusion. Our method does not require X; Eq. 3 is computed only from Y. We will revise Sec. 3.1 to clarify." |
| Declining an infeasible request | "Training at that scale requires ~N GPU-days, beyond our rebuttal window; as a proxy we report Z, which shows the same trend." |
| Concurrent work | "Paper X appeared on arXiv after our submission deadline (date). We will discuss it in Related Work; the key difference is ..." |
| Disagreeing respectfully | "We respectfully note that ..., as shown in Table 2, where ..." |

## 5. Anti-Patterns

- **Thanking at length.** One line of thanks total is enough.
- **"As stated in the paper" with no pointer.** Always give the exact location.
- **Arguing about scores or confidence.** Never mention the reviewer's score, expertise, or effort.
- **Burying the answer.** The first sentence of every response must answer the question.
- **New claims without evidence.** Every promise and every new claim needs numbers, a proof sketch, or a concrete plan.
- **Attacking other reviewers or prior work.** Stay neutral and technical.
- **Breaking anonymity.** Do not link to non-anonymized repositories or reveal identity in the rebuttal; follow venue rules on external links.
- **Ignoring a concern.** Even a minor point deserves one line; an unanswered concern reads as a concession.

## 6. Rebuttal Checklist

- [ ] Every reviewer concern has a labeled response.
- [ ] Shared concerns are answered once in a General Response.
- [ ] Every response starts with a direct answer.
- [ ] New experiments include setup details, seeds or variance, and match the paper's protocol.
- [ ] All promised revisions are listed and feasible within the page limit.
- [ ] The response fits the venue's length and formatting limits (characters, pages, or Markdown/LaTeX support).
- [ ] Anonymity is preserved and external links follow venue policy.
- [ ] Tone is courteous; no sentence sounds defensive or dismissive.
