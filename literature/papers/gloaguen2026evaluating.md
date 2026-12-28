---
kind: paper
title: "Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?"
authors: ["Thibaud Gloaguen", "Niels Mündler-Sasahara", "Mark Niklas Müller", "Veselin Raychev", "Martin Vechev"]
institutions: ["ETH Zurich", "LogicStar.ai"]
year: 2026
venue: "arXiv 2602.11988 (cs.SE), v3 2026-09-29 (v1 2026-02-12), preprint, 25 pages"
peer_reviewed: false    # the PDF says "Preprint"; yang2026ai cites an ICLR 2026 MemAgents workshop version, not checked
url: "https://arxiv.org/abs/2602.11988"
code_url: null    # no code or benchmark link in the PDF
citations: null
source: "raw/papers/gloaguen2026evaluating.pdf"
added: "2026-12-28"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/harness-prescription]]"
  - "[[concepts/intent-level-briefing]]"
  - "[[concepts/constraint-pinning]]"
  - "[[concepts/skill-library-lifecycle]]"
tags: ["agents-md", "claude-md", "context-files", "ctxbench", "swe-bench-lite", "llm-written-instructions", "inference-cost", "repository-overview", "instruction-following", "null-result", "single-run", "multiple-comparisons", "claude-code", "codex", "qwen-code", "python"]
---

# Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?

## TL;DR

Four coding agents, each run once per task, with no context file, one the
agent wrote itself, or the one the repository's developers committed. On the
new CTXbench (138 tasks, 12 Python repos) the agent-written file changes
success by **−1.8 points (p = 0.37)** and the developers' by **+2.4 (p =
0.21)**, neither distinguishable from zero (Tables 3 and 5, p.6, p.15). Cost
rises by **20–23% with agent-written files and about 19% with developers'**
(Table 2, p.6).

The one significant success result is developer over agent-written, **p =
0.038**. The paper calls it "7%"; in points it is **4.2**, and our
reconstructed interval is about **[+0.2, +8.1]**. It is one of four
uncorrected tests and would not survive correction. Read this as "no gain
shown, at a real cost", not as "context files hurt".

## Claims

- Context files do not generally improve task success, and raise inference
  cost by over 20% on average, for both origins (abstract).
- Developer-committed files significantly outperform LLM-generated ones (p.2,
  p.6).
- Instructions in the files are followed, so the null is not a failure to
  follow instructions (§4.3, p.8, p.14).
- Repository overviews do not help agents find the relevant files (p.7).
- LLM-generated files are mostly redundant with existing documentation
  (App. B, p.16).
- Advice: omit LLM-generated files for now; human-written ones should hold only
  what the README does not (p.2).

## Methods

- **Agents.** Claude Code with Sonnet 4.5, Codex with GPT-5.2 and GPT-5.1 mini,
  Qwen Code with Qwen3-30B-Coder. Temperature 0, except 0.7 for Qwen. **One
  completion per agent and task** (p.5).
- **Tasks.** SWE-bench Lite (300 tasks, 11 repos, no developer files) and
  CTXbench (138 tasks from 5,694 PRs in 12 repos that all commit a context
  file) (p.5).
- **How CTXbench was built.** GPT-5.2 in Codex filtered the PRs, set up the
  environments, rewrote each issue into a six-section specification and wrote
  the missing tests (p.4–5). The authors inspected all tasks and hand-edited
  the tests of 25 (p.18).
- **Conditions.** None; LLM (the agent's own recommended init command and model,
  on the pre-patch repo); Dev (the file at that commit, CTXbench only) (p.5).
- **Tests.** Cochran-Mantel-Haenszel for success, stratified permutation for
  cost and steps (Tables 3 and 6). The strata are not stated. Standard errors
  are given per cell, but no interval on any difference.
- **Ablations.** Generator model, init prompt, file length, removal of one
  section type, documentation stripped from the repo, tasks before and after
  the knowledge cutoff (§4.4, App. B).

## Results

- **Success, % ± SE (Table 5, p.15).**

  | | Sonnet 4.5 | GPT-5.2 | GPT-5.1 mini | Qwen3-30B |
  |---|---|---|---|---|
  | SWE-bench, None | 59.9 ± 3.0 | 56.6 ± 2.9 | 47.7 ± 3.1 | 31.1 ± 2.7 |
  | SWE-bench, LLM | 58.7 ± 2.9 | 54.4 ± 2.9 | 47.6 ± 3.2 | 32.4 ± 2.7 |
  | CTXbench, None | 73.2 ± 3.8 | 65.2 ± 4.1 | 54.3 ± 4.3 | 45.7 ± 4.3 |
  | CTXbench, LLM | 65.2 ± 4.1 | 68.1 ± 4.0 | 50.7 ± 4.3 | 47.1 ± 4.3 |
  | CTXbench, Dev | 70.3 ± 3.9 | 68.1 ± 4.0 | 55.8 ± 4.2 | 53.6 ± 4.3 |

- **Differences on CTXbench, pooled over agents.** The intervals are ours,
  rebuilt from the task counts and the printed p-values, assuming the test was
  paired by task and agent.

  | Contrast | Points | 95% (ours) | p (Table 3) |
  |---|---|---|---|
  | LLM − None | −1.8 | [−5.8, +2.1] | 0.37 |
  | Dev − None | +2.4 | [−1.3, +6.0] | 0.21 |
  | Dev − LLM | +4.2 | [+0.2, +8.1] | 0.038 |

  On SWE-bench, LLM − None averages −0.5 points (p = 0.87, p.6).
- **By agent (ours, from Table 5).** Dev − LLM is +5.1, 0.0, +5.1 and +6.5 in
  the table's order. Dev − None is −2.9, +2.9, +1.5 and **+7.9**, so the weakest
  model supplies most of the developer gain. Claude Code scored lower with
  either file: −8.0 with its own, −2.9 with the developers'. Neither has a test.
- **Cost (Table 2, p.6; percentages ours).** With LLM files +20% on SWE-bench
  and +23% on CTXbench; with developers' files +19%. **GPT-5.2 drives the
  mean**: +34%, +50% and +42% in the three settings. Without it they are +16%,
  +14% and +11%. Claude Code pays +16%, +16% and +13%. All cost and step tests
  are significant (Table 6, p.16).
- **Instructions are followed.** `uv` is used 1.6 times per task when the file
  names it and under 0.01 when it does not; repository-specific tools 2.5
  against under 0.05 (p.8). Agents run more tests and read, search and write
  more files (Fig. 5).
- **Overviews.** 95–100% of the files written by three of the four models have
  one; GPT-5.1 mini's 36% (p.7). Steps before the first touch of a file in the
  real patch do not fall, and rise for GPT-5.1 mini, which re-reads files it
  already has in context (Fig. 4, p.7).
- **Removing one section type, GPT-5.2 only (Table 7, p.17).** No accuracy
  change is significant. On CTXbench, dropping the overview goes 68.1 → 62.3
  (p = 0.15), against the direction of the paper's claim. Dropping the testing
  section cuts cost on both sets ($0.47 → $0.37, p = 0.023; $0.33 → $0.28, p =
  0.0035); dropping tooling cuts it on SWE-bench only.
- **Documentation stripped, three agents (Fig. 12, p.16).** LLM files now lead.
  The text says they "consistently improve performance by 2.7% on average". By
  our reading of the bars the gains are about +4, 0 and +1 points with
  overlapping error bars, and no test is given.
- **Other nulls.** A stronger generator gives +2% on SWE-bench and −3% on
  CTXbench (p.8). Neither init prompt is consistently better (p.9). File length
  shows no relation to success or cost (Fig. 13). Success does not differ
  clearly by knowledge cutoff (Fig. 14).

## Critique / open questions

- **The abstract is close to the evidence on success and slightly over it on
  cost.** "Over 20%" for both origins holds for LLM files; the developers'
  average is 19% (the text's "at most 19%", p.6). One model carries much of it.
- **"7% on average" and "2.4% on average" sit on different scales.** 4.2 points
  on a base of 57.8 is 7.2% relative. The 2.4 is in points. The paper does not
  say so, and a reader will set them side by side.
- **The developer-over-LLM result is fragile.** The interval nearly touches
  zero; Bonferroni over Table 3's four tests gives p ≈ 0.15. The test treats
  four agents on the same 138 tasks as separate evidence. There are only 12
  developer files, so authorship is confounded with repository, and nothing is
  clustered by repository. The order reverses once documentation is stripped.
- **The null is wide.** Gains of up to about 6 points from a developer file, or
  losses of about 6 from an LLM file, remain possible (our intervals).
- **Success is scored by tests that rarely look at what context files are
  for.** Conventions and non-functional requirements are not measured (§5). The
  conclusion that files "are useful for specifying non-standard coding
  practices" rests on tool-use counts, not an outcome.
- **"Overviews are not helpful" rests on steps to the first relevant file.** The
  direct ablation is one model and inconclusive.
- **The detailed task text may leave a file little to add.** The same rewrite
  raises SWE-bench success by about 14–17 points (Table 8, p.19).
- **Small inconsistencies.** The SWE-bench baselines differ between Table 5 and
  Table 8 (56.6 against 57.0; 31.1 against 30.3). Our reconstruction does not
  reproduce p = 0.87 for SWE-bench, so we give no interval there. Table 5 still
  labels the benchmark "PlanBench".
- **The finding softened between versions.** v1's abstract said context files
  "tend to reduce task success rates" and make tasks harder. v2 and v3 say they
  do "not generally improve" them. Anything citing the reduction cites v1.
- **Old models.** Nothing newer than Sonnet 4.5 and GPT-5.2; Python only.

## Relation to the graph

- [[literature/papers/giampieri2026cortex]]: rules kept only after a paired test
  gained +55 points on Haiku 4.5 where success *meant* following house rules,
  and +5.6 [−2.8, +13.9] on Sonnet 5. Compatible: files pay when the outcome
  depends on something the repository does not show.
- [[literature/papers/tsuchida2026do]] reuses these tasks and finds one marker
  rule followed in 17–78% of Claude Code sessions, depending on wording and
  model. That qualifies "well followed" here, which is a rise in average tool
  use and not per-session compliance.
- [[literature/papers/mehtiyev2026when]]: a wrong command in the file is acted
  on, and task success does not show it. Same blind spot in the metric.
- [[literature/papers/pan2026harnesstax]]: the same pattern one level up. More
  harness raises cost, with no success gain that can be detected.

## Trust signals

- **Credibility:** 3. An established benchmark group (ETH Zurich with
  LogicStar.ai), executed tests, many ablations and nulls reported. Held from 4
  by single runs, no intervals on differences, no code or data link, no peer
  review shown, and a headline that changed between versions.

## Follow-up

- **Relevance:** 4. The source nine notes here cite for the cost of instruction
  files, and the only outcome test in the graph of agent-written against
  developer-written ones. Not 5: coding tasks, older models, and the key
  contrast is marginal.
- **For this box (our inference).** Keep `CLAUDE.md` to what an agent could not
  find in the repository, and do not keep `/init` output unedited. Justify
  that by cost and redundancy; this paper does not show harm. A
  line that tells agents to run tests is paid for on every task, so it should
  be there because the tests are wanted.
- **What would change this note:** repeated runs with current models, an outcome
  that scores conventions, or the released benchmark, which would allow
  intervals clustered by repository.
