---
kind: paper
title: "The Harness Effect: How Orchestration Design Sets the Token Economics of Enterprise Agentic AI"
authors: ["Muayad Sayed Ali", "Aliaksandra Novik", "Anji Boddupally", "Artem Yavorskyi", "Chris Nickerson", "Daniel Rica", "Emily DuGranrut", "Felix Leung", "Garrett Prince", "Grace Barnett", "Heath Robinson", "Hosain Al Ahmad", "Jesse Resnick", "Jyothi Swaroop Meruga", "Leonid Kuznetsov", "Brock Perry", "Luke Gorham", "Marie Schmoll", "Michael Paciullo", "Saumya Das", "Sharath Sheripally", "Tommy Griscom", "Mykyta Osadchyi", "Neha Mantri", "Nick Westrum", "Olivia Benowitz", "Parikshith Kulkarni", "Radik Chernyshov", "Rakshith Vasudev", "Rohith Nadimpally", "Vikas Gangadevi", "Waseem AlShikh"]
institutions: ["Writer, Inc."]
year: 2026
venue: "arXiv 2607.06906 (cs.AI), v2 2026-10-05, preprint, 21 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2607.06906"
code_url: null    # App. D lists artifacts "to accompany the public release"; no link is given
citations: null
source: "raw/papers/ali2026the.pdf"
added: "2026-12-28"
relevance: 3
credibility: 2
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/harness-prescription]]"
  - "[[concepts/hierarchical-delegation]]"
  - "[[concepts/context-eviction-policy]]"
  - "[[concepts/hybrid-model-backends]]"
tags: ["harness-design", "harness-comparison", "vendor-self-evaluation", "token-economics", "model-strength", "correlation", "small-n", "single-run-baseline", "prompt-caching", "compaction", "subagents", "capability-floor", "llm-judge", "enterprise-agents", "writer", "palmyra", "claude-sonnet-4.6", "gemini-3.1", "qwen-3.6", "glm-5.1"]
---

# The Harness Effect: How Orchestration Design Sets the Token Economics of Enterprise Agentic AI

## TL;DR

Writer, Inc. replaces its old production agent loop with its new harness and
reruns 22 of its own tasks on six models. Cost per task falls **41% ($0.21 to
$0.12)** and tokens 38%, with quality level, 0.78 to 0.81 by LLM judges (Table
3, p.12). The baseline was run **once**, and the reported costs and token counts
do not fit together (below).

The headline for this hub is that stronger models gain more quality (**r =
0.99, n = 6**, p.14). The number is real arithmetic on the printed table, but it
**does not show that strong models need more harness**. Both arms are heavy
harnesses, "strength" is the score in the vendor's own old loop, over a range of
0.71 to 0.79, and that loop had prompts tuned per model that the new one drops.

## Claims

- The orchestration layer, not the model, sets most of an agent's token bill
  (abstract, §7.1).
- Savings hold for every model (−33% to −61%); quality gains depend on model
  capability, "harness leverage" (§6.2, §6.4).
- Changing the harness moved cost more than changing the model (p.13).
- Advanced features have a capability floor: subagents work only on the two
  strongest models (§6.5).
- Harness features should be cut back by model tier (p.16).

## Methods

- **Baseline.** The vendor's previous production loop, frozen 2026-06-07: a
  system prompt of about 49 KB resent each turn, tool calls parsed from XML text,
  middle-truncation on overflow, **per-model prompt tuning**, waiting by polling
  (p.6).
- **New harness.** One code path for all models, native tool calls, a stable
  cached prefix, structured compaction at 80% of the input budget, large outputs
  sent to files, subagents with 8 KB returns, stops for repeated failing calls
  (p.6–9).
- **Tasks.** 22 prompts chosen by the vendor over eight capabilities, so under
  three per capability (ours), plus subagent tasks run in the new arm only
  (p.11).
- **Models.** Sonnet 4.6, Gemini 3.1, Gemini Flash 3.5, Qwen 3.6, GLM 5.1 and
  the vendor's own Palmyra X6 (Table 2).
- **Scoring.** An LLM-judge panel on pass/fail criteria. Judge models are not
  named. Cost is tokens times a pinned list price (p.11).
- **No intervals or tests anywhere.** Runs per task in the new arm are not
  stated.

## Results

- **Blended (Table 3, p.12).** Median time 48 s to 27 s; tokens per task 14.2k
  to 8.8k.
- **By model (Table 4 for cost, Table 6 for quality; p.13, p.20).** Quality is
  the mean of eight capability scores.

  | | Cost | Quality, old | Quality, new | Change |
  |---|---|---|---|---|
  | Palmyra X6 (own model) | −52% | .789 | .867 | +.079 |
  | Sonnet 4.6 | −39% | .785 | .858 | +.073 |
  | Gemini 3.1 | −33% | .765 | .815 | +.050 |
  | GLM 5.1 | −47% | .752 | .780 | +.028 |
  | Gemini Flash 3.5 | −61% | .740 | .750 | +.010 |
  | Qwen 3.6 | −44% | .710 | .679 | −.031 |

- **Cells.** Of 48 capability-by-model cells, 30 improve, 11 hold and 7 fall.
  **Five of the 7 are Qwen's**, the largest on external tools (−0.15). The text
  says six of the seven are in tools, Playbooks or Presentations (p.13); Table 6
  gives five.
- **Subagents, new arm only (Table 5, p.14).** Palmyra 0.86, Sonnet 0.85,
  Gemini 3.1 0.70, GLM 0.58, Flash 0.45, Qwen 0.42.
- **A trade-off inside the average.** The dearest task, multi-step research
  synthesis, got 46% cheaper and fell from 0.80 to 0.60 (p.15).
- **Caching.** 99.9% of prompt tokens were read from cache, on *one* call with
  an identical prefix (p.7). No hit rate over real tasks is given.

## What r = 0.99 on n = 6 supports

**The arithmetic holds.** From Table 6 we get r = 0.999. The usual interval for
six points is about [0.99, 1.00], and dropping any one model leaves it at 0.997
or more. So the six printed points do lie on a line.

**It does not carry the interpretation**, for five reasons (ours):

1. **It is not a test of more against less harness.** The old loop is heavy
   too, and the new one sends 38% fewer tokens. There is no thin arm.
2. **"Baseline strength" is a score in the vendor's old loop**, not an outside
   measure. It spans 0.079. A model that suited the old XML loop badly counts as
   weak.
3. **Weaker models lost something specific.** The old loop tuned prompts per
   model; the new one never branches on the model (p.6, p.9). That alone could
   make some models gain less.
4. **The top two points are not neutral.** One is the vendor's own model. The
   other is by the maker of Claude Code, some of whose patterns the harness
   adopted or was validated against (p.10).
5. **The interval treats the scores as exact.** They come from 22 shared
   prompts, LLM judges and one baseline run. If each model's mean carried an
   error of just 0.01, an exact underlying line would still print r ≥ 0.985 in
   only about 2% of draws (our simulation). A fit this tight says the
   measurement error is very small or the scores were smoothed. Without traces
   nobody can tell which.

The paper calls the figure "suggestive rather than conclusive" on p.14. The
abstract calls it "strongly correlated" and gives n, without that caution.

## Critique / open questions

- **The abstract is roughly at the evidence on quality ("unchanged") and above
  it on leverage and on the cause of savings.**
- **The costs and token counts do not reconcile (ours).** $0.21 for 14.2k tokens
  is $14.8 per million, about Sonnet 4.6's *output* price, for work the paper
  calls input-dominated. At the highest OpenRouter price listed on 2026-12-28,
  Qwen's $0.16 would need about 50k output tokens. A 49 KB prompt is also about
  12k tokens, so 14.2k per task leaves room for hardly more than one turn, where
  the paper speaks of a dozen. Prices may have changed since their snapshot, and
  cached or resent tokens may be left out. The paper does not say.
- **The cause is not isolated.** Six groups of mechanisms changed at once, with
  no ablation. Caching is named the most important, yet cost is defined as
  tokens at list price, which would leave the cache discount out.
- **"More than the choice of model" depends on the arm.** Dearest to cheapest
  model saves 36% in the old loop but 53% in the new one ($0.15 to $0.07; ours).
  Gemini's 33% is below even the first figure.
- **"Decisive" has no variance behind it.** The savings are large and share a
  sign across models, which is some evidence, but the baseline ran once (p.17).
- **Only 4 of 22 tasks are reported** (Table 7). The rest are in an internal
  report. No prompts, traces or judges are released.
- **The product comparison (Table 1) is not measured.** It scores six rival
  systems from documentation, and Writer is the only one with "yes" throughout.
- **To its credit**, §8 states the single run, the judge dependence, the six
  points and the single-vendor pair, and the regressions are printed.

## Relation to the graph

- **[[concepts/harness-prescription]]'s trend is not contradicted.** That page
  asks whether strong models do better with *less* prescribed. This paper
  compares an old heavy harness with a leaner-running, better engineered one.
- [[literature/papers/hu2026beyond]] is the actual counter-evidence in the
  graph: a minimal and a full harness, with the strongest models gaining from
  the full one on repository builds. It too is single-run.
- [[literature/papers/zeng2026freehand]] has the thin arm and finds the reverse
  order by tier. It also evaluates its authors' own harness.
- [[literature/papers/luyten2026what]]: the benefit of separate contexts
  *shrinks* with strength there. Here the weak models cannot operate subagents.
  Both can hold: one measures whether delegation is needed, the other whether it
  is carried out.

## Trust signals

- **Credibility:** 2. A vendor testing its own product and its own model on 22
  tasks of its own choosing, one baseline run, unnamed judges, nothing released,
  and figures that do not reconcile. The conflict is disclosed and the threats
  section is candid.

## Follow-up

- **Relevance:** 3. On topic for [[concepts/harness-prescription]] and useful
  mainly to stop its headline being read as evidence it is not. The subagent
  floor is worth a line.
- **For this box (our inference).** Nothing to change. The part that fits
  other evidence is modest: do not give subagent delegation to lower-tier models
  by default.
- **What would change this note:** released traces, repeated runs, a thin-harness
  arm, and model strength measured outside the vendor's loop.
- **Candidates** (cited, not in the graph): Yao et al. 2026, Harness-Bench
  (arXiv 2605.27922), 5,194 trajectories across models and harnesses; Gu 2026,
  scaling the harness (arXiv 2605.26112).
