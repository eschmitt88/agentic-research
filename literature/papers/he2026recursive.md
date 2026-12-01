---
kind: paper
title: "Recursive Collective Intelligence: Emergence on an Equal-Budget Ladder in Multi-Agent LLM Systems"
authors: ["Lixuan He", "Shengqu Cai", "Fang Wu", "Shikang Zheng", "Liwei Jiang", "Manling Li", "Yi Ma", "Li Fei-Fei", "Leonidas Guibas", "Gordon Wetzstein", "Yejin Choi", "Yining Hong"]
institutions: ["Stanford University", "University of California, Berkeley", "NVIDIA", "Northwestern University"]
year: 2026
venue: "arXiv 2611.32606 (cs.MA), v1 2026-11-24, preprint (17-page main text, 32 pages with appendices A–M)"
peer_reviewed: false
url: "https://arxiv.org/abs/2611.32606"
code_url: "https://github.com/lixuan27/RCI-official"    # named on the title page with a project site and playground; not checked
citations: null
source: "raw/papers/he2026recursive.pdf"
added: "2026-12-01"
relevance: 4
credibility: 4
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/pass-at-k]]"
  - "[[concepts/hierarchical-delegation]]"
  - "[[concepts/shared-substrate-contagion]]"
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/programmable-evaluator-oracle]]"
tags: ["multi-agent", "equal-budget-ladder", "compute-matched-vote", "pass-at-n-bound", "information-structure", "hidden-profile", "hiddenbench", "fact-forwarding", "debate", "blackboard", "emergent-organization", "coordination-cost", "self-written-prompt", "label-free-self-training", "gated-recursion", "fresh-confirmation-slice", "shapley-credit", "qwen", "planbench", "hanabi"]
---

# Recursive Collective Intelligence: Emergence on an Equal-Budget Ladder in Multi-Agent LLM Systems

## TL;DR

The paper asks when a group of same-model agents beats the same agents
working apart, at the same token cost. Its instrument is the
**equal-budget ladder**. A group's completion tokens are converted into
n_B, the number of independent agents those tokens would pay for. The
group is then graded against one agent (level 1), the majority vote of
n_B independent agents (level 2), and their pass@n_B (level 3). Each
level is a one-sided paired test at 0.025, clustered by question and
tested in order. Proposition 1(ii) is the load-bearing step: any rule
that commits to one of n independent answers (vote, confidence, verifier,
judge) is right at most pass@n of the time. So only a group above pass@n
has produced answers through what its members exchanged. Most runs use
Qwen models (4B–35B-A3B) on hidden-profile decisions, where the decisive
facts are split across members (HiddenBench, 65 tasks; the authors'
SplitBench, 697 generated tasks), plus six shared-information
benchmarks. The second half trains generations of the group on its own
protocol-checked outputs ("label-free") and releases a generation only
when it beats its parent on fresh tasks.

Five results matter for this graph:

1. **With shared information, three prior multi-agent methods never
   beat the compute-matched vote.** Re-implemented debate, DeLM
   (blackboard) and AOrchestra (coordinator) with Qwen3.5-9B on GPQA-D,
   BrowseComp-Plus, LongBench v2, MMLongBench-Doc, SWE-bench Verified
   and FATE-M. No cell is significantly above the vote, and several are
   far below it: AOrchestra −0.360 and DeLM −0.506 on SWE-bench Verified,
   DeLM −0.235/−0.304 on FATE-M (Table 12). Of 78 9B group cells, none on
   the five subsets whose two references differ is above pass@n in any
   cost unit (App. K.1). With 27B, the blackboard
   and two-round debate on GPQA-D sit at level 0, below one agent (0.909,
   0.899; Table 1). The one arm that beat the vote on all four
   benchmarks where it ran is a **27B reviewer selecting among 9B
   members' answers** (+0.037 to +0.131), so it is a stronger selector,
   not interaction.
2. **Level 3 needs information that no single agent holds, and the
   channel must carry facts, not conclusions.** On HiddenBench with four
   Qwen3.8-27B members (Table 2), fact forwarding (verbatim, host-checked
   facts) reaches 0.959 at n_B 6.2, +0.310 over pass@n. Shared context
   (facts with free comments) reaches 0.881, +0.190. The blackboard (0.369)
   and two-round debate (0.688) stay at level 2. Their messages carry
   conclusions drawn from partial facts, and readers adopt them. Comments
   attached to facts misled even a member holding every fact (Fig. 6b).
   Fact forwarding reaches level 3 at 9B, 27B and 35B-A3B. **But the
   relevant ceiling is centralization.** One full-information agent at
   equal budget scores 0.942. The group matches it (+0.017, no test
   reported). It does not exceed it in any meaningful sense.
3. **Self-organization formed hubs in one model and spent about two
   thirds of its tokens coordinating.** Identical 27B agents that may give
   away their one-message reading budget made a hub in 34.5% of records.
   Accuracy rose from 0.496 to 0.677 (+18 pp; Table 3). Qwen3.5-4B/9B,
   Qwen3.6-35B-A3B and GLM-4.5-Air formed no hubs, and gpt-oss-120b formed
   them in 4.5% of records (Table 3b). Self-organized groups stayed at
   level 2, at n_B 21.3 against 11.3 for a designed hub. 67% of their
   tokens were waiting and negotiation (Table 9b). A prompt the model
   wrote from the rules alone described the same hub. It reached level 3
   at n_B 9.2 against 23.4, 39% of the tokens (our arithmetic). That
   comparison is cross-batch and labelled descriptive.
4. **Two label-free generations climbed the ladder at 9B and beat a
   matched control, and the gain was in pooling, not solo skill.** On
   196 held-out SplitBench tasks (3-step debate, Table 4), the 9B margin
   over base pass@n went −0.253 → −0.028 → +0.159. G2 beat a control
   trained the same way on base-model turns by +0.192. Over four further
   training seeds the gap was +0.115 ± 0.008, positive in all eight pairs
   (App. F). Solo accuracy with every fact stayed at 0.927 → 0.926 while
   the group gained +0.177 on tasks both generations solve alone (Table
   10a). At 27B the second step came from cost: n_B fell from 9.6 to 6.4
   at the parent's accuracy. "Label-free" means no answer labels and no
   stronger model. The checks are a plan simulator (PlanBench), the game
   score (Hanabi), and on HiddenBench agreement with the answer that ≥3
   of 4 *base-model members given every fact* return. That is a
   privileged-information oracle built from the same model.
5. **Gated recursion released 4–6 generations, and the later steps are
   at the edge of the release bars.** Each round confirms the candidate
   against its parent on tasks no earlier round has used. PlanBench G1–G4
   steps were +0.295, +0.080, +0.024 (2.0 SE) and +0.021 (2.1 SE), against
   a 1.645 SE bar. T3k on HiddenBench released five of eight rounds at a
   fixed d > 0.026. Hanabi released at d − SE > 0, a one-SE bar. Its
   G5 and G6 steps (+0.087 ± 0.074, +0.125 ± 0.075) are smaller than G5's
   own swing between two deal sets: 4.523 in round 9, 4.357 in round 10
   (0.166, our arithmetic; Table 7). The level-3 climb of HiddenBench
   generations (Fig. 12: −0.15 at G0, +0.06 at G1, +0.23 at G5, n_B 13.9 →
   7.9) is read on the 200-task **selection set**, which the authors flag
   as optimistic.

## Claims

- Beating one agent is not evidence that interaction helps. A team must
  be graded against compute-matched independent agents, and only
  exceeding their pass@n shows answers that no selection could produce.
- Information structure decides what extra agents buy. With shared
  information they add correlated samples, which pass@n bounds. With
  split information, only interaction can combine the facts.
- Interaction pays when the information it moves is worth more than the
  tokens spent coordinating. Margins split into an accuracy term and a
  cost term (Eq. 1).
- Identical agents form hubs and relays on their own, and a
  model-written prompt encoding that organization reaches level 3 at
  less than half the budget.
- A group can make its next generation better from its own verified
  outputs, without a teacher or answer labels (recursive collective
  intelligence, RCI). Collective training beats single-agent
  self-training when facts are split.
- When only the group's joint output is scored, Shapley credit (charge
  each wrong claim to its author, split shared findings) is the credit
  rule that raises precision; own-success and team rewards collapse it.
- Sustained recursion needs a supply of frontier problems, fresh
  evidence for every release, and cost reported beside accuracy, because
  a gain can come from a cheaper behaviour.

## Methods

- **Budget unit.** c₁ is the mean completion tokens of one independent
  pool member of the same model, protocol family and platform. A group
  record's n_B is its completion tokens / c₁. V(n) uses the group's own
  commit rule (most backers, ties to higher total confidence) on n pool
  members drawn without replacement, stratified by seat. T(n) is exact.
  Grid 1–48, linear interpolation. A cell whose n_B exceeds its pool is
  graded at levels 1–2 only and marked capped (App. C).
- **Independent references in split tasks.** Each independent agent gets
  the shared facts and one seat's private facts, exactly as a member
  does. Pools of 32 (Table 2) to ≥64 members per question.
- **Tests.** One-sided paired tests at 0.025 with question-clustered SEs,
  levels in order. Benjamini–Hochberg within a task flags non-robust
  passes. A/A checks per experiment (split-half pools, pseudo-groups).
  The recursion naming rule uses a Holm family across three model scales
  (App. G).
- **Tasks.** HiddenBench (Li, Naito & Shirado, ICML 2026): 65
  three-option decisions where shared facts favour a decoy. SplitBench:
  1,500 tasks written by Qwen3.8-27B, 697 admitted by the same model's
  behaviour (solvable only by pooling), 501 train / 196 held out by hash,
  frozen before training. Full-information consensus matches the
  writer's key on 98.6%. DocSweep: 128 questions over a shared corpus,
  12 actions per member, admitted only when a single capped member
  answers at most one of four seeds, selected on the 27B model (conceded).
  Contradiction audit: planted contradictions in documentation of 16
  projects.
- **Harness.** Async step clock, one model call per turn. Append-only
  blackboard whose messages cite earlier ones and are ranked by BM25 plus
  a citation weight. In the hidden-profile protocols, the host verifies
  each forwarded line against the task's facts, labels unread messages by
  whose facts they hold, lets only a member holding every fact post an
  analysis, and holds submissions until step 16 unless an analysis has
  arrived (App. D).
- **Training.** Full-parameter SFT (batch 8, lr 2×10⁻⁶, 240–320 steps) on
  protocol-verified first turns: turns that state all of a member's
  private facts and no stance. G2 keeps the shortest passing turn of four
  samples. The control uses G2's recipe on turns sampled from G0. The
  Shapley study uses clipped GRPO-style updates on Qwen3.5-4B, 40 steps,
  λ = 0.25, γ = 0.5 citation flow (App. K.2).
- **Gated recursion (App. L).** Four Qwen3.5-9B agents. Each round:
  play fresh training tasks, accept outputs by an automatic check, train
  candidates from the current weights, rank on a selection set, confirm
  the best against the incumbent on fresh tasks paired by task, release
  if d clears the bar. Health gates anchored at the base model check
  budget, format and control-task accuracy. HiddenBench T3 has a matched
  single-agent self-training run. Hanabi has a non-recursive control that
  trains on games of a fixed generation.
- **Compute.** H200 and A800 clusters. A 448-record 27B cell takes 9–26
  h on four GPUs (App. M).

## Results

- **Shared information and shared corpus (Table 1, 27B).**

  | Task | Protocol | Acc. | n_B | Margin over pass@n | Level |
  |---|---|---|---|---|---|
  | GPQA-D | Blackboard | 0.909 | 4.22 | −0.039 | 0 |
  | GPQA-D | Debate, 2 rounds | 0.899 | 4.24 | −0.049 | 0 |
  | DocSweep | Self-organized | 0.200 | 4.93 | +0.026 | 2 |
  | DocSweep | Self-written prompt | 0.861 | 4.02 | +0.706 | 3 |
  | DocSweep | Designed aggregator | 0.930 | 4.56 | +0.759 | 3 |

  DocSweep pass@n is about 0.16–0.17 (our arithmetic), low by its
  admission rule. Self-organized readers opened overlapping documents.
  Assigned shares exceeded pass@n.
- **Split facts (Table 2, 27B, all 65 tasks).** Blackboard 0.369 (n_B
  8.6, −0.331, L2); Debate-2R 0.688 (8.8, −0.015, L2); Debate-3R + hint
  0.841 (11.1, +0.109, L3); Shared context 0.881 (7.9, +0.190, L3); Fact
  forwarding 0.959 (6.2, +0.310, L3); SC + forwarding 0.972 (6.0, +0.328,
  L3); full-information agent at equal budget 0.942. Level 2 is easy
  here, because independent members mostly vote for the decoy (vote of 8
  = 0.099 at 9B; Fig. 11b).
- **Accuracy vs cost (Table 9a, Fig. 9).** Evidence protocols stay above
  pass@n even at the reference protocol's budget (fact forwarding 27B:
  +0.256 ± 0.049 at debate's budget), so accuracy carries them. Designed
  hub and self-written prompts clear pass@n only at their own lower
  budget (e.g. designed hub vs self-organized: accuracy +0.187, cost
  +0.067, margin at the reference's budget +0.063 ± 0.055). Emergent
  structures clear it at neither. Removing all waiting turns would put
  the self-organized group at n_B 16.9 and +0.100 (Table 9b).
- **Hubs across families (Table 3b, 65 tasks).** Hub share / transfer
  share / gain from allowing transfers: Qwen3.8-27B 0.345 / 0.611 /
  +0.181; gpt-oss-120b 0.045 / 0.372 / +0.036; the other four ≤ 0.024
  transfers and no hubs.
- **Label-free generations (Table 4, SplitBench held-out).**

  | Model, protocol | G0 | G1 | G2 | Control | G2 − control |
  |---|---|---|---|---|---|
  | 9B, 3-step | −0.253 | −0.028 | +0.159 | −0.033 | +0.192 |
  | 27B, 3-step | −0.009 | +0.201 | +0.284 | +0.016 | +0.268 |
  | 9B, standard | −0.228 | −0.090 | +0.098 | — | +0.116 (undecided) |
  | 4B, standard | −0.498 | −0.077 | +0.117 | — | — |

  Margins are over pass@n of base-model agents. Against each
  generation's own members, 9B G2 is +0.082 ± 0.025 and a member alone
  improved +0.005 (Table 10b). The 9B standard-debate control contrast
  is left undecided because the harness closed the control's members
  more often (App. F). A same-weights supervisor rewriting the 27B
  team's roles from unlabelled records added +0.111 on held-out tasks.
- **Shapley credit (Table 5, contradiction audit, Qwen3.5-4B, 40 steps).**
  N = 4 held-out precision: untrained 33.3, own success (GRPO) 12.2, team
  reward 15.3, Shapley 58.4; F1 10.5 → 15.9. At N = 8 the F1 gain is 19.5
  → 20.1; precision 33.9 → 49.7. Proposition 2 gives the reason: under
  recall any claim with q > 0 raises the expected score, under F1 only
  claims with q > F1/2 do. In the distributed setting, Shapley shares
  without the citation flow reproduce the full gain (Table 14).
- **Gated recursion (Tables 6, 7, 15; Figs. 10–11).**
  - PlanBench (300-problem selection set): group 0.613 → 0.857 → 0.937
    → 0.940 → 0.950. Single agent's final plan 0.423 → 0.773. From G1
    the group equals "any of four" (0.860/0.857 … 0.950/0.950).
    Truncated calls fell 0.598 → 0.265. Confirmation d: +0.295 (0.020),
    +0.080 (0.014), +0.024 (0.012), +0.021 (0.010).
  - HiddenBench T3k: 0.509 → 0.886 over five releases in eight rounds
    (selection set). Rounds 1 and 4 have no recorded SE. Collective
    training stays far above matched single-agent self-training in every
    generation (run T3 only; T3k has no such control).
  - Hanabi: 0 → 4.48/25 over six releases in ten rounds; rounds 2–5 were
    flat. The non-recursive control plateaus near 2.9. Early candidates
    lost fewer lives by playing fewer cards, because the training filter
    removed uncertain plays.

## Critique / open questions

- **Against the digest entry: at, with the scope narrower than the
  phrasing.** The ladder is as described. "Most reported team gains are
  a vote" is the paper's reading of the literature (Choi et al.'s
  "Debate or Vote", NeurIPS 2025). Its own evidence is its 9B
  re-implementations of three methods on six shared-information
  benchmarks, with adaptations to an async tool harness (App. J). It
  does not re-analyse published gains. Within that scope it is stronger
  than "a vote": no prior-method cell beat the vote, and several fell
  well below it. The entry leaves out the half that matters most here:
  the regime boundary (split facts or divided reading) where teams do
  clear pass@n.
- **What the ladder adds to [[literature/papers/lyu2026when]].** Lyu
  compares Multi with *one* agent at equal spend. The ladder adds two
  references at the team's budget, the vote and pass@n of n_B
  independent runs, and a proof that no selector exceeds pass@n. That
  separates three sources of a team gain: extra compute (level 1),
  selection among independent attempts (between levels 2 and 3), and
  information created by exchange (above level 3). Applied to Lyu's
  numbers (our inference): two runs of one Single setup differ by 7.1
  points per task, so best-of-2 Single sits about 3.5 points above the
  pair's mean at 2× cost (max(a,b) − mean = |a−b|/2). That is as large
  as Multi's +1.2 to +4.7 at 2.6–3.8×. The oracle selector is not
  deployable, but as a bound it says random-task Multi would sit at
  level 1 at most. The paper also names the regime. Repository builds
  give every agent the whole specification, the shared-information case
  where it found prior methods at or below the vote. Lyu's large Opus
  gains came on three hard tasks (delta, solar, lightningcss). Those are
  the closest analogue to DocSweep's divided reading, where *assigned*
  shares cleared pass@n and self-organized overlap did not (our
  inference; Lyu has no pass@n arm to test it). Finally, coordination
  overhead has the same shape in both: 67% of a self-organized group's
  tokens, against 67–89% of GPT-5.6 Sol's cost on four hard tasks going
  to subagents that wrote no product code.
- **Level 3 on split tasks is close to designed in.** HiddenBench and
  SplitBench are admitted *because* agents with their own facts mostly
  fail, and DocSweep because one capped member almost never answers. So
  pass@n is low by construction, and "above pass@n" there mostly
  certifies that facts moved. The informative contrasts are within a
  pool: evidence vs debate protocols, and the group against a
  full-information agent (0.959 vs 0.942). Interaction recovered what
  centralization gives. It was not shown to beat it.
- **The emergent-organization story is one model in an engineered
  harness.** Only Qwen3.8-27B formed hubs. The host checks forwarded
  facts, labels whose facts a message holds, restricts analyses to
  complete readers and holds submissions until step 16. Those are
  strong scaffolds for pooling. The self-written-prompt level 3 is
  cross-batch and descriptive.
- **"Without a teacher or external labels" needs its oracle named.**
  HiddenBench training acceptance, SplitBench admission and the Fig. 12
  reference answers all use the base model's full-information consensus.
  PlanBench uses an external simulator. These are programmable oracles
  in [[concepts/programmable-evaluator-oracle]]'s sense; one of them
  holds information the group lacks. It is label-free, not
  verifier-free.
- **In-loop readings and loose release bars.** Table 6, Fig. 11a and
  Fig. 12 are on selection sets. The fresh confirmation slices are the
  clean evidence. Hanabi's one-SE bar passes a null candidate about 16%
  of the time per round (our arithmetic). Its last two steps are smaller
  than a generation's swing between deal sets. "Each generation
  outperforms its predecessor for four to six generations" counts the
  three runs with at least four releases (Table 15 caption). T3, the run
  with the self-training control, released three.
- **PlanBench gains look individual.** There is no single-agent
  self-training arm (disclosed). The single agent's final plan rose 0.35
  (our arithmetic), and the group commit equals any-of-four from G1. The
  group reaches its own members' pass@4 and is not placed on the ladder.
- **Forking paths, disclosed.** T3, T3k and Hanabi were designed after
  earlier runs on other benchmarks were read. T3k's design and
  PlanBench's domain and token cap were chosen after earlier
  measurements (App. L).
- **Consistent with neighbours.**
  [[literature/papers/piriyakulkij2026subagents]] (no accuracy gain from
  subagents for frontier models at 1.3–1.7× tokens),
  [[literature/papers/kanke2026rtaste]] (team gain for small models only),
  [[literature/papers/zhang2026review]] (an equal-call choice between
  independent answers beats review), and
  [[literature/papers/zhang2026multiagent]] (an integration channel that
  carried each worker's selection lost cross-partition detection). This
  paper is the positive control for that last one: when the channel was
  forced to carry verbatim facts, pooling worked.

## Trust signals

- **Credibility:** 4.
  - For:
    - Stanford, Berkeley, NVIDIA and Northwestern authors, including
      Fei-Fei, Guibas, Wetzstein, Choi and Ma. Code repository, project
      site and playground named.
    - The bound behind the ladder is proved (App. B), and the grading
      protocol is fully specified: unit cost, pool construction, ordered
      one-sided tests, BH flags, A/A checks.
    - A matched control for recursion, replicated over four training
      seeds. A single-agent self-training arm on HiddenBench. A
      non-recursive control on Hanabi.
    - Limits stated in place: selection-set optimism, descriptive
      cross-batch cells, DocSweep's model-specific admission, the
      forking-paths disclosure.
  - Against:
    - Not peer reviewed. Code not checked.
    - Qwen models throughout, except the hub-formation probe. No
      frontier closed model.
    - Hidden-profile tasks are built so that only pooling solves them,
      and two benchmarks are written and admitted by the model under
      test.
    - Prior methods are re-implemented with adaptations.
  - Not 5: unreviewed and one model family. Not 3: the statistical
    design and controls are well above a typical multi-agent preprint.

## Follow-up

- **Relevance:** 4.
  - It supplies the equal-budget reference set (vote and pass@n at the
    team's own budget, margin split into accuracy and cost) that
    [[concepts/hierarchical-delegation]]'s equal-cost nulls lacked, and
    a selector bound that sharpens [[concepts/pass-at-k]].
  - Its evidence-vs-argument contrast is the measured version of
    [[concepts/shared-substrate-contagion]]'s rule that an integration
    channel must carry evidence, not each worker's conclusion.
  - Its gated recursion is a worked fresh-slice release gate for
    [[concepts/hce-evaluation]].
  - Not 5: hidden-profile decisions and games, not research agents;
    open models only.
- **Checks a future reader can run cheaply.**
  - From the released records, grade fact forwarding against the
    full-information agent with the same paired test (0.959 vs 0.942).
  - Re-run Hanabi's last two release decisions at the PlanBench bar
    (1.645 SE).
- **Candidates** (cited, not yet in the graph):
  - Li, Naito and Shirado 2026, "Systematic Failures in Collective
    Reasoning under Distributed Information in Multi-Agent LLMs" (ICML
    2026; HiddenBench). Also a candidate in zhang2026multiagent.
  - Choi, Zhu and Li 2025, "Debate or Vote: Which Yields Better Decisions
    in Multi-Agent Large Language Models?" (NeurIPS 2025).
  - Mao et al. 2026, "Decentralized Multi-Agent Systems with Shared
    Context" (DeLM, arXiv 2606.10662).
  - Ruan et al. 2026, "AOrchestra: Automating Sub-Agent Creation for
    Agentic Orchestration" (ICML 2026).
  - Feng et al. 2026, "Scaling Participation in Modular AI Systems"
    (arXiv 2606.07812).
