---
kind: paper
title: "History-Aware and Scope-Constrained Skill Evolution for Coding Agents"
authors: ["Xuyang Zheng", "Zhonghao Jiang", "Zhongxin Liu", "Tao Jiang", "Jianfeng Chen", "Shuiguang Deng"]
institutions: ["Zhejiang University", "Ant Group"]
year: 2026
venue: "arXiv 2612.28888 (cs.AI), v1 2026-12-17, 24 pages. Header reads \"Published as a conference paper at ICLR 2027\"; not confirmed (no OpenReview record found, and v1 predates ICLR's usual late-January decisions)"
peer_reviewed: unknown
url: "https://arxiv.org/abs/2612.28888"
code_url: "https://github.com/xuanZH424/EvoGraph"    # Apache-2.0 Harbor fork, created 2026-12-21. Has src/evograph, configs for the full system and four ablations, and the task orders. No run results, trajectories or skill banks in the file tree. Not run here.
citations: null
source: "raw/papers/zheng2026historyaware.pdf"
added: "2026-12-22"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/skill-library-lifecycle]]"
  - "[[concepts/shared-skill-namespace]]"
  - "[[concepts/verified-memory-writes]]"
tags: ["skills", "skill-evolution", "skill-library", "version-history", "repository-scope", "scoped-retrieval", "cross-repository-contamination", "knowledge-degeneration", "consolidation", "coding-agents", "swe-bench-verified", "swe-bench-pro", "claude-code-harness", "harbor", "qwen3.6", "gpt-5-mini", "deepseek-v4-flash", "gpt-6-luna", "single-run", "harness-confound", "code-released"]
---

# History-Aware and Scope-Constrained Skill Evolution for Coding Agents

## TL;DR

EvoGraph keeps a coding agent's skills in a graph. Old versions stay as
inactive nodes, and edges record revisions, merges and which skill a new
one came from. Each skill is also labelled general or tied to one
repository. The editor sees a skill's past versions before changing it.
Retrieval and edits only reach general skills and skills for the current
repository. On Claude Code with four models, it beats every baseline in
all eight settings (Table 1, p. 8). Over the **best** baseline the margin is
2.0–5.2 points on SWE-bench Verified and 4.1–5.1 on Pro (our arithmetic).
There is one run per cell and no intervals.

**The ablation separates history from scope (Table 2, p. 8; Qwen3.6-27B
only).** Removing the history costs 3.6 points on Verified and 3.56 on Pro.
Removing the scope filter costs 1.2 and 2.6. Online updating without
history is barely better than a frozen library. So most of the gain comes
from showing the editor its history, and scoping is the smaller part.

## Claims

- Updates that ignore history make a library redundant and over-specific
  ("knowledge degeneration"). Updates that ignore scope let one repository's
  lessons into shared skills ("cross-repository contamination") (pp. 1–2).
- Keeping versions and typed edges lets the editor spot an update that
  narrows a skill or repeats old guidance (§3.2, p. 4).
- A scope label, used for both retrieval and edits, stops contamination
  without stopping skill use (§5, p. 10).
- The library stays 9–12× smaller than the baselines' while scoring higher
  (§5, p. 9).

## Methods

- **Graph (§3.2, p. 4).** Each node is a skill version: the `SKILL.md`
  content, a routing description, a scope (GENERAL or one repository) and
  active or inactive. Edges are *revision*, *consolidation* (a merge) and
  *derivation* (from each skill used in a rollout to each skill that
  rollout produced). Contents are stored under SHA-256 and never overwritten
  (App. A.6, p. 18).
- **Retrieval (§3.3; Alg. 1, p. 17).** Filter to general skills plus the
  current repository's. Take the top 3 versions by embedding match, active
  or not (Qwen3-Embedding-8B; N = 3, p. 16). Add one-hop parents, children
  and siblings. Map inactive versions to their active replacements. An LLM
  router picks the final set.
- **Maintenance (§3.4, p. 6).** An extractor turns the trajectory and test
  results into "atomic experiences" that must cite trajectory steps or code.
  The editor sees the active skills and all their past versions, and
  chooses skip, update or create. It also sets each change's scope: a
  change that depends on the repository's own APIs, paths or conventions is
  scoped to that repository. A merge pass runs every 100 rounds (App. A.7,
  p. 18).
- **Setup (§4.1, p. 7; App. D, p. 19).** SWE-bench Verified (500) and Pro
  (731). Tasks are ordered by base-commit date to prevent leakage. The
  graph is first seeded on 1,000 SWE-smith tasks from other repositories,
  keeping only general skills. Router, extractor and editor use the same
  model as the agent. Open models are served with vLLM on eight H100s.
- **Baselines.** mini-SWE-agent, Claude Code, Live-SWE-agent, ReasoningBank
  and MemGovern, each at its default settings. ReasoningBank runs on
  mini-SWE-agent (App. C, p. 19), so in Table 1 it differs from EvoGraph in
  harness as well as method.
- **Variance.** No repeated runs, seeds or intervals are reported.

## Results

- **Main results, % resolved (Table 1, p. 8).** "Best baseline" is the
  strongest of the five; the gaps are our arithmetic.

  | Model | Verified: EvoGraph / best baseline | Pro: EvoGraph / best baseline |
  |---|---|---|
  | Qwen3.6-27B | 71.20 / 66.00 (+5.2) | 52.26 / 47.19 (+5.07) |
  | GPT-5 mini | 59.20 / 54.80 (+4.4) | 39.26 / 35.02 (+4.24) |
  | DeepSeek-V4-Flash | 75.80 / 73.80 (+2.0) | 52.80 / 48.70 (+4.10) |
  | GPT-6-Luna | 78.40 / 75.80 (+2.6) | 53.08 / 48.42 (+4.66) |

  On Verified, +2.0 points is 10 of 500 tasks. The baselines that learn
  from experience trail the best plain agent in 11 of 16 cells (p. 7).
- **Ablation, Qwen3.6-27B (Table 2, p. 8).** Task counts are ours.

  | Variant | Verified | Pro |
  |---|---|---|
  | EvoGraph | 71.20 | 52.26 |
  | w/o Evolution History (keeps updating, editor sees no history) | 67.60 (−18 tasks) | 48.70 (−26) |
  | w/o Scope-Constrain | 70.00 (−6) | 49.66 (−19) |
  | w/o EHG Initialization | 69.60 (−8) | 51.71 (−4) |
  | w/o History-Aware Maintenance (graph frozen) | 66.80 | 47.74 |
  | w/o EHG (= the Claude Code row) | 66.00 | 46.65 |

  Updating without history adds only 0.8 points on Verified and 0.96 on Pro
  over the frozen graph. The seed skills add 0.8 and 1.09 over plain Claude
  Code (p. 9).
- **Library size (§5, Fig. 2, pp. 9–10; Table 4, p. 21).** On Pro, active
  skills end at 216, 241 and 207 (GPT-5 mini, DeepSeek, Qwen). ReasoningBank
  ends at 2,193 items, and Live-SWE-agent at 2,858 and 2,238 tools. Of 150
  Live-SWE-agent scripts checked by hand, 143 hard-code task details
  (Table 3, p. 20). Across the three models EvoGraph made 433–489 revisions
  and 134–174 skips.
- **What history changes (Tables 5–6, pp. 21–22; Pro, Qwen).** Against the
  no-history variant: 207 vs 242 active skills, 144 vs 179 creates, and
  267.0K vs 300.9K tokens of active skill text. Hand labels on 50 tasks:
  redundant creates 0/11 vs 2/16, over-specific updates **3/35 vs 19/28**.
  Removing the evidence citations raised drifted edits from 1/46 to 5/51.
  Inter-rater κ was 0.910 and 0.822 (p. 20).
- **What scope changes (§5, p. 10; Pro, Qwen).** Contaminated skill calls,
  i.e. calls to skills holding another repository's specifics: **341 of 407
  (83.78%) without scope, 17 of 441 (3.85%) with it**. All 17 came from
  three general skills that contained repository-specific contracts. The
  paper does not say who labelled the calls.
- **Regression (App. E.2, p. 20).** For 30 sampled updates, the earlier task
  was rerun with the updated skill. 2 of 30 flipped from resolved to
  unresolved.
- **Cost (App. E.3–E.4, pp. 20–22).** The history adds 3,911–4,419 tokens
  per task, 0.23–0.29% of maintenance. Maintenance itself is 1.30–1.94M
  tokens per task on Pro (Table 7). Qwen on Pro costs $0.2977 per task
  against $0.2748 for Claude Code (+8.3%), with about 92% cache hits.
  Figs. 3–4 cap the token budget per task: EvoGraph leads Claude Code and
  ReasoningBank on Claude Code at most budgets. mini-SWE-agent leads at
  small budgets.

## Critique / open questions

- **The history/scope ablation is one model, one run.** On Verified the
  scope effect is 6 tasks. The paper's own numbers show this much movement
  between runs (next point). Only the Pro history effect (26 tasks) and Pro
  scope effect (19) look clearly larger than noise, and neither has an
  interval.
- **The budget figures report different Qwen numbers from Table 1.** In
  Figs. 3c and 4c, EvoGraph's end points are 69.60 and 51.71 (p. 22). These
  match the *w/o EHG Initialization* row, not 71.20 and 52.26. App. E.4's
  "+10.85% over Claude Code" is 51.71 / 46.65. Its "15.39% more tokens" does
  not match Table 1's 3.457M vs 2.937M (+17.7%). Either the budget study ran
  without the seed library and doesn't say so, or it is a separate run. If
  it is a separate run, the full system's score moved by 1.6 points, more
  than the scope effect on Verified.
- **The token column may leave out maintenance.** Table 7 puts maintenance
  at 1.30–1.94M tokens per task. That is 37–46% of EvoGraph's Pro totals in
  Table 1, and E.4's "15.39% more" leaves no room for it. The paper doesn't
  say whether Table 1 includes it.
- **The harness is a confound in Table 1.** ReasoningBank on Claude Code
  scores 45.55 on Qwen/Pro. On mini-SWE-agent it scores 39.83 (Fig. 4c,
  Table 1). The harness alone is worth 5.7 points, more than EvoGraph's
  scope effect. So the 31.21% "improvement" over ReasoningBank is mostly
  the harness. This matches [[literature/papers/thangarajah2026when]]:
  changing the harness mattered as much as the library.
- **Stale skills are the motivation but are never tested.** The abstract
  opens on repositories changing under the agent. The scope key, though, is
  the repository, not the repository at a given commit. History means the
  skill's past versions, not the code's. Date ordering only prevents
  leakage. Nothing measures whether a skill went out of date.
  [[literature/papers/liu2026rsidrift]] tests exactly that, and finds agents
  rarely notice.
- **The model assigns the scope.** The editor decides whether a change
  depends on the repository. The 17 leaks through "general" skills show
  that it misjudges. The harness supplies the repository identity, but
  whether a lesson is general is still the model's call. In elyagoubi2026learned the key came from a trusted
  channel (see [[concepts/skill-library-lifecycle]], 12-08).
- **Contamination was widespread and cost little.** 84% of calls were
  contaminated, yet removing scope cost 2.6 points on Pro. The unscoped
  variant still beat plain Claude Code by 4.0 and 3.0 points. Unlike flat
  loading in [[literature/papers/kim2026why]], an unscoped library ranked by
  relevance was not inert here.
- **The regression check has no noise control.** No same-version rerun is
  reported, so 2 of 30 flips cannot be told from run-to-run variation.
- **Small hand-labelled samples.** The degeneration evidence is 11–35
  actions per cell from one model, labelled by the authors.
- **Verified is near saturation** for the strong models (the paper says so,
  p. 7–8), which is where the margins are smallest.

## Abstract against the full text

- **Overstates:** "6.90%–14.04% average relative improvements over all
  baselines" averages *relative* gains over all five baselines and both
  benchmarks, per model. Our reconstruction gives DeepSeek 6.90, GPT-6-Luna
  8.02, GPT-5 mini 13.25 and Qwen 14.04. That includes baselines on a weaker
  harness. Over the best baseline the gain is 2.0–5.2 points, from a single
  run.
- **Overstates:** the framing about repositories changing over time.
  Staleness is never measured.
- **Understates:** it does not mention the 9–12× smaller library or the
  84% → 4% fall in contaminated calls. Both are among the stronger results.
- **Leaves out:** history is worth more than scope, and scope's effect on
  resolution is small.

## Trust signals

- **Credibility:** 3. Reputable groups (Zhejiang University, Ant Group).
  Code and ablation configs are released, and the system is described in
  enough detail to reimplement. Held at 3: the ICLR 2027 header is
  unconfirmed, there is one run per cell with no intervals, the Qwen
  numbers differ between Table 1 and the budget study, it is unclear what
  the token column counts, and the main-table baselines run on different
  harnesses. No results or trajectories are released.

## Follow-up

- **Relevance:** 4. The first ablation in the hub that separates showing
  the editor a skill's history from scoping skills by repository, on
  SWE-bench at scale. History carried more of the gain. It is material
  evidence for skill-library-lifecycle and scoped skills. Not 5: coding,
  not research, and the effects come from single runs.
- **For this box (our inference).**
  - When a skill is rewritten (by `/ingest`-style automation or by hand),
    put its git history in front of the editor. Ask whether the edit
    narrows the skill to one task or restores something an earlier edit
    removed. This costs a few thousand tokens.
  - Project-scoped skills and rules match EvoGraph's scope filter. Promote
    a lesson to the user-global layer only deliberately, since the model
    misjudges whether a lesson is general.
  - Keep superseded versions readable (git does this). Don't keep them
    loadable.
- **What would change this note:** repeated runs of Table 2 with
  intervals; the ablation on a second model; a run with repository versions
  changing over time; a consistent token count that includes maintenance.
- **Candidates** (cited, not in the graph): Li & Hu 2026, SkillHone
  (arXiv 2606.08671, EMNLP Industry), which keeps each skill's decision
  history; Duan et al. 2026, Repo2Skill-Evo (arXiv 2608.21964), on
  repository skills going stale; Kim et al. 2026, memory transfer across
  domains in coding agents (arXiv 2604.14004).
