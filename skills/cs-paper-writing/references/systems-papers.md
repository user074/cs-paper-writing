# Systems Paper Guide (SOSP, OSDI, SIGCOMM, NSDI, EuroSys, ATC, MLSys)

Use this reference when the paper targets a systems, networking, or ML-systems venue, or when the contribution is a system (design + implementation + evaluation) rather than a model or algorithm. The core writing rules in `SKILL.md` and `style-and-flow.md` still apply; this file covers how systems papers differ.

## 1. How Systems Papers Differ from ML Papers

| Aspect | ML venues (NeurIPS, ICML, ICLR) | Systems venues (SOSP, OSDI, NSDI, SIGCOMM) |
|---|---|---|
| Core contribution | Model, algorithm, or analysis | A working system and the design insights it embodies |
| Story driver | Technical challenge -> insight -> method | Workload or deployment problem -> design goals -> key ideas -> system |
| Evidence | Benchmarks, ablations, theory | End-to-end performance, microbenchmarks, real workloads, deployment experience |
| Length | Short main text + appendix | Longer, self-contained body; appendices are less central |
| Key reviewer question | "Is this new and does it work?" | "Is the problem real, is the design principled, and does it work on realistic workloads?" |

## 2. Canonical Structure

1. **Introduction** (often 1.5-2 pages): the problem in the real world, why existing systems fail (with a number), the key insight, the system name, headline results, and a contribution list.
2. **Background and Motivation:** describe the workload or environment and present a **motivating measurement study** that quantifies the problem (for example, "GPU utilization drops to 38% under bursty traffic"). This section earns the right to build a new system.
3. **Design Goals / Overview:** 3-5 explicit, testable goals (for example, "G1: tail latency under 10 ms at p99"), plus an architecture figure and an end-to-end walk-through of one request.
4. **Design:** one subsection per key idea or component. For each: the challenge, the design, alternatives considered and why rejected, and the trade-off accepted.
5. **Implementation:** language, lines of code, integration points, what was modified in existing systems, and engineering decisions that matter for performance.
6. **Evaluation:** see Section 3 below.
7. **Discussion / Limitations:** generality, assumptions, deployment considerations, security or failure implications.
8. **Related Work:** thematic, with explicit differences (often placed late in systems papers).
9. **Conclusion:** short.

## 3. Evaluation for Systems Papers

Structure the evaluation around explicit questions that map to the design goals:

- **End-to-end:** Does the system beat state-of-the-art systems on realistic workloads and metrics (throughput, p50/p99 latency, cost, utilization)?
- **Where does the benefit come from?** Break down gains by turning on design components one at a time (the systems analog of ablations).
- **Microbenchmarks:** Isolate each mechanism's overhead and benefit.
- **Scalability:** Vary cluster size, load, data size, or number of tenants.
- **Sensitivity and robustness:** Vary key parameters, workload skew, and failure scenarios.
- **Overheads:** CPU, memory, network, and engineering complexity costs.

### Systems Evaluation Rules

- **Report tail latency, not only averages.** Include p99 (and p99.9 where relevant) and CDFs for latency distributions.
- **Describe the testbed precisely:** hardware, OS and kernel versions, network, software versions, and configuration of baselines.
- **Tune baselines fairly** and say how. Reviewers check whether baselines were misconfigured.
- **Use realistic workloads:** production traces or widely used benchmarks; justify synthetic workloads.
- **Repeat runs** and show variance; state warm-up and measurement duration.
- **Explain every result.** For each graph, say *why* the curve has its shape, not only what it shows.

## 4. Writing Tips Specific to Systems Papers

- **Name the system** with a short, memorable name and use it consistently.
- **Lead with the insight, not the mechanism list.** "The key insight is that X is predictable at Y granularity, which lets us Z."
- **Use a running example** throughout Design to make mechanisms concrete.
- **Quantify every motivation claim** with a measurement or citation.
- **Make design trade-offs explicit.** Reviewers reward honest discussion of what the design gives up.
- **Artifact evaluation:** Many systems venues offer artifact badges (Available, Functional, Reproduced). Plan scripts that reproduce key figures from the start.

An annotated (fictional) systems abstract and design-goals paragraph is in `examples/cross-domain.md`.

## Systems Paper Checklist

- [ ] A measurement or motivating study quantifies the problem before the design.
- [ ] Design goals are explicit and each is evaluated.
- [ ] Each design component discusses alternatives and trade-offs.
- [ ] Baselines are current, fairly tuned, and configured as documented.
- [ ] Tail latency and variance are reported where relevant.
- [ ] Gains are broken down by component.
- [ ] Testbed and workloads are fully described.
- [ ] Limitations and deployment assumptions are discussed honestly.
