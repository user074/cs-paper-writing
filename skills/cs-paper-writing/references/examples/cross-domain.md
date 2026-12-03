# Cross-Domain Examples: Systems, NLP, and Theory

The rest of the example bank comes from 3D vision. This file shows the same Layer 2 templates applied to other venues, written to obey Layer 1.

> **Constructed examples.** Every system, method, dataset, and number below is **fictional**. They were written for this skill to illustrate structure and style, and they are not quotations or summaries of real papers. When writing a real paper, use only results the paper reports, and insert `[X]` placeholders for anything missing.

Each sentence is labeled with its template role (`%`) and, where useful, the Layer 1 rule it shows (`%%`).

---

## 1. Systems (OSDI / NSDI / EuroSys style)

Reference: `references/systems-papers.md`. Abstract Template B, with a motivating measurement.

```latex
% Task and its importance
Serving large language models to many tenants requires sharing GPU memory across requests.
% Technical challenge: limitation + technical reason (backed by a measurement)
Existing serving systems reserve key-value (KV) cache memory for each request's maximum length,
so on production traces they leave 38% of GPU memory idle and reject requests under bursty load.
%% Definite, specific, concrete: the challenge is a measured number, not "inefficient".
% Insight (one sentence)
Our key insight is that KV-cache growth is predictable at the granularity of a few decoding steps.
% Contribution implementing the insight
We present Tidal, a serving system that allocates KV-cache memory in step-sized increments
and reclaims it ahead of predicted completion.
% Benefit
Tidal keeps memory utilization high without risking out-of-memory preemption.
% Experiments (systems style: real workloads, tail latency, a named baseline)
On three production traces, Tidal serves 2.1$\times$ more requests than vLLM at the same p99 latency SLO.
%% Emphatic words at the end: the headline result closes the abstract.
```

**Design-goals paragraph (Section 3).** Systems reviewers expect explicit, testable goals:

```latex
Tidal targets three goals.
\textbf{G1: High utilization.} Idle KV-cache memory should stay below 10\% under bursty load.
\textbf{G2: Bounded tail latency.} Allocation must not raise p99 time-per-token by more than 5\%.
\textbf{G3: No model changes.} Tidal must serve unmodified checkpoints.
Section~\ref{sec:eval} evaluates each goal in turn.
%% Express coordinate ideas in similar form: three goals, same grammar, each measurable.
```

## 2. NLP (ACL / EMNLP / COLM style)

Reference: `references/abstract-and-intro.md`. Introduction, Part B (Version 1: the challenge chain) and Part C (Version 4: observation-driven).

```latex
% Part B, technical challenge chain
Retrieval-augmented models answer knowledge-intensive questions by conditioning on retrieved passages.
Early systems retrieve once per question, so they fail on multi-hop questions whose second hop
depends on the first answer.
Iterative retrieval methods address this by retrieving after every generation step.
However, they retrieve even when the model already knows the answer, which doubles latency
and often injects distracting passages that lower accuracy.
%% Old -> New: each sentence opens with the previous sentence's new information.
%% Positive form: "retrieve even when the model already knows", not "do not avoid unnecessary retrieval".

% Part C, observation-driven pipeline
Our innovation is to retrieve only when the model is uncertain.
We observe that the entropy of the next-token distribution spikes at the first token
of a fact the model does not know.
Considering this signal, we introduce Probe, which triggers retrieval at entropy spikes
and otherwise continues generation without retrieval.
Selective retrieval leads to 47% fewer retrieval calls and a 3.2-point gain in exact match on four multi-hop benchmarks.
```

**Contribution bullets.** These are parallel and each one can be checked against a section:

```latex
\begin{itemize}
  \item We show that next-token entropy predicts knowledge gaps in four open models (Section~3).
  \item We propose Probe, an entropy-triggered retrieval policy that requires no training (Section~4).
  \item We show that Probe halves retrieval calls while improving accuracy on four benchmarks (Section~5).
\end{itemize}
```

## 3. Theory (COLT / NeurIPS / ICML theory track style)

Reference: `references/theory-and-math.md`. A theorem with its assumptions, followed by an interpretation paragraph.

```latex
% Plain-language intuition before the statement
Intuitively, a router that sends each token to its best expert with small error
should lose little accuracy compared with a dense model.
Theorem~\ref{thm:routing} makes this precise.

\begin{assumption}[Bounded loss]\label{asm:bounded}
Each expert loss $\ell_e$ takes values in $[0, 1]$.
\end{assumption}

\begin{theorem}[Routing regret]\label{thm:routing}
Under Assumption~\ref{asm:bounded}, if the router misroutes each token with probability at most $\epsilon$,
then for $n$ i.i.d.\ tokens, with probability at least $1-\delta$,
\[
  \mathcal{L}_{\mathrm{routed}} - \mathcal{L}_{\mathrm{dense}}
  \le \epsilon + \sqrt{\frac{\log(E/\delta)}{2n}},
\]
where $E$ is the number of experts.
\end{theorem}

% Interpretation: what it says, why it matters, how tight, are assumptions realistic
The excess loss of routing is at most the misrouting rate plus a sampling term
that shrinks as $1/\sqrt{n}$.
The bound therefore justifies training the router for accuracy rather than load balance alone (Section~4.2).
The dependence on $\epsilon$ is tight: Proposition~\ref{prop:lower} gives a matching lower bound.
Assumption~\ref{asm:bounded} holds for 0-1 and clipped cross-entropy losses but excludes unbounded regression losses.
%% Do not overstate: the scope of the assumptions is stated in the same paragraph as the result.
```

---

## What These Examples Demonstrate

| Pattern | Where |
|---|---|
| Challenge stated as a measured limitation + technical reason | Systems abstract, NLP Part B |
| One-sentence insight marked by "Our key insight is" / "Our innovation is" | Systems abstract, NLP Part C |
| Parallel, verifiable goals and contribution bullets | Systems design goals, NLP bullets |
| Intuition → statement → interpretation for theory | Theory example |
| Scope of claims stated next to the claim | Theory interpretation, systems "at the same p99 latency SLO" |
