---
kind: paper
title: "Measure Then Revise: Budgeted Compute Routers From a Harness Self-Improvement Loop"
authors: ["Tanmay Sah", "Dolly Sah", "Harshul Jain", "Tanya Sah", "Saroj Pradhan"]
institutions: ["Independent Researcher", "Georgia Institute of Technology"]
year: 2026
venue: "arXiv 2611.39968 (cs.AI), v1 2026-11-29 (25 pages incl. appendices, marked \"Preprint\", no venue named, no Limitations section)"
peer_reviewed: false
url: "https://arxiv.org/abs/2611.39968"
code_url: "https://github.com/tradertanmay/measure-then-revise"    # named in the paper; GitHub returned 404 on 2026-12-08
citations: null
source: "raw/papers/sah2026measure.pdf"
added: "2026-12-08"
relevance: 4
credibility: 2
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/spend-forecast-calibration]]"
  - "[[concepts/budget-as-ceiling]]"
  - "[[concepts/evolutionary-search-grain]]"
tags: ["harness-self-improvement", "harness-evolution", "compute-router", "reasoning-effort", "adaptive-test-time-compute", "token-budget", "per-episode-cap", "measure-then-revise", "discard-and-resample", "cost-telemetry", "safety-margin", "gain-decomposition", "cap-loss", "selection-loss", "search-heldout-split", "prompt-guidelines-null", "execution-guards", "uniform-effort-baseline", "compute-matched-baseline", "tau-bench", "customer-service", "gpt-oss-120b", "glm-5.3", "deepseek-v4.1-flash", "gemini-4-argon", "not-research-domain"]
---

# Measure Then Revise: Budgeted Compute Routers From a Harness Self-Improvement Loop

## TL;DR

A harness self-improvement loop on τ-bench retail customer service:
frozen gpt-oss-120b executor (temp 0, gpt-oss-120b as the simulated
customer), all-low reasoning effort as the root, 50 search tasks and 65
disjoint held-out tasks, 4 rounds × 3 candidates (13 harnesses per loop),
and a cap of 2× the root's mean executor output tokens per episode. Six
prose-guideline and guard settings ship −3.0 to +0.2 pp on unseen tasks.
Python "compute routers" that only pick low/medium/high effort per turn
beat the root in 172/180 cases, but 109/180 break the cap. The paper's
fix: when a draft overruns, give the proposer its measured per-tier
token use and turn counts and have it revise the draft (up to 3 times,
target 0.85× the cap) instead of discarding it. On GLM-5.3, six seeds per
arm, same executor, split, loop and cap: cap violations 38/72 → 2/72,
shipped held-out gain 5.4 ± 6.4 → 11.6 ± 2.9 pp (seed-level 95% CI of the
difference −0.6 to 13.0; task-paired t = 3.03). The revised routers do
not beat uniform medium effort, which gains 9.1 ± 2.1 pp at 1.64× tokens
(absolute 49.7% vs 48.2%, t = 0.80). The authors' own conclusion: here,
harness evolution is "automated, training-free compute calibration", not
a more efficient allocation.

## Claims

- Prompt guidelines and pre-write guards "produce little improvement on
  unseen tasks (−3.0 to 0.2 percentage points)" (abstract, §5.1).
- Two-stage compute routers "generalize across all five proposer models
  (95.6% outperform the initial harness)", but 60.6% exceed the 2×
  budget "without runtime cost feedback" (§1, §5.3).
- Measure-then-revise cuts search-cap violations 38/72 → 2/72 and
  wasted search episodes by 53%, with all six seeds positive (§5.4.1–2).
- The shipped gain difference "comes from retaining effective routing
  strategies within budget": unconstrained ceilings are similar, 12.3
  vs 11.3 pp (§5.4.4).
- "Because evolved routers match rather than surpass uniform medium
  effort, harness evolution here acts primarily as automated,
  training-free compute calibration" (§7).
- Adaptive routing "requires an executor whose accuracy responds to
  increased reasoning compute" (§6, App. D.2).

## Methods

- **Setup (Table 1, App. A.1).** gpt-oss-120b on one H100 via vLLM,
  executor temp 0, max 4,096 output tokens per turn; customer simulator
  gpt-oss-120b at temp 1.0. τ-bench retail split by partition seed 4321
  into 50 search and 65 held-out tasks; 3 rollouts per task (150 + 195 =
  345 episodes per harness, 4,485 per loop). Airline: 20/30 split.
- **Budget and eligibility (§3.1).** B = 2× the root's mean output tokens
  per episode. Primary rule (six-seed GLM-5.3 comparison): eligibility
  from search episodes only, selection = best search score among
  eligible. The three-seed sweeps use "combined-cost" eligibility over
  search and held-out tokens, applied retrospectively; during those online
  searches intermediate parent selection "also referenced the aggregate E
  flag" (App. A.3), so held-out token counts touched parent choice there.
  Held-out rewards were never visible to proposer or selector.
- **Gain decomposition (§3.2).** Shipped gain = ceiling (best held-out
  gain in the archive) − cap loss (ceiling minus best eligible) −
  selection loss (best eligible minus shipped). Root included, so both
  oracles are ≥ 0.
- **Edit spaces (§4.1, App. B.1).** Prose guidelines (≤ 150 or ≤ 400
  words); prose plus a Python pre-write guard `check(tool, args, ctx)`;
  or a ≤ 150-line router `route(stage, info, ctx)` that returns an effort
  tier before generation and may regenerate a low/medium tool call once
  at a higher tier (both attempts billed). Routers see step, last role,
  last tool, 2,000 chars of last content, writes, errors; no environment
  state, policy text or evaluator.
- **Measure-then-revise (Algorithm 1, App. B.2).** Screen each draft on
  one rollout of the 50 search tasks; if mean output tokens > B, revise
  without the other two rollouts. Otherwise finish 150 search episodes
  and revise if > 0.95B. The revision prompt gives the router code, mean
  tokens as a multiple of the cap, per-tier turns and tokens, and
  regenerations per conversation; target 0.85B; "keep the idea of the
  router; do not fall back to all-low"; K ≤ 3. Discard-and-resample
  (the "History + discard" arm) rejects over-budget drafts and allows up
  to two replacement drafts, with prior candidates' cost history in the
  prompt.
- **Matched comparison (App. A.2.1).** GLM-5.3 on Tinker, effort high,
  max 12,000 tokens, temp 1.0, seeds 0–5 for both arms, same command line
  except `--budget-repair 2` vs `--trim 3`.
- **References and controls (§5.2, §6, App. C.3).** Uniform low, medium,
  high; five single-trigger "event routers"; three reimplemented
  turn-level allocators (Confidence-Turn, BAAR-Turn on ModernBERT,
  CPO-RL-Turn primal-dual), each calibrated on the same 50 search tasks
  to 1.80×; an offline TF-IDF task-level classifier; start-from-medium
  loops at 1.2× and 2.0× of medium's cost.
- **Statistics.** Mean ± SD across loop seeds, task-paired t over the 65
  held-out tasks (115 for train→test, 30 airline). Held-out SE for one
  seed ≈ 3.5 pp; task difficulty is 69% of episode variance; 63% of tasks
  both pass and fail across 12 root runs.

## Results

- **Main table (Table 2, held-out gain over each seed's all-low root, pp).**

  | Arm | Seeds | Shipped gain | Cost | Over cap | Eligible oracle |
  |---|---|---|---|---|---|
  | Uniform medium (no loop) | 3 | 9.1 ± 2.1 | 1.64× | – | – |
  | GPT-OSS self, no cap control | 3 | 3.4 ± 6.4 | 1.65× | 27/36 | 5.6 |
  | GPT-OSS self, history + discard | 3 | 4.8 ± 1.3 | 1.88× | 8/36 | 5.3 |
  | Gemini 4 Argon, discard | 3 | 7.7 ± 6.0 | 1.89× | 21/36 | 11.1 |
  | Gemini 3.8 Flash, discard | 3 | 9.1 ± 5.6 | 1.93× | 26/36 | 12.5 |
  | DeepSeek V4.1 Flash, discard | 3 | 7.9 ± 2.4 | 1.79× | 21/36 | 10.9 |
  | GLM-5.2, discard | 3 | 9.2 ± 6.2 | 1.86× | 19/36 | 12.3 |
  | GLM-5.3, discard (search cap) | 6 | 5.4 ± 6.4 | 1.89× | 38/72 | 9.7 |
  | **GLM-5.3, revise (search cap)** | 6 | **11.6 ± 2.9** | 1.79× | **2/72** | 11.7 |
  | DeepSeek V4.1 Flash, revise (Tinker) | 3 | 7.4 ± 3.6 | 1.59× | 0/36 | 11.8 |
  | From medium, 1.2× cap | 3 | −1.2 ± 2.1 | 1.01× | 12/36 | 0.0 |
  | From medium, 2.0× cap | 3 | −5.0 ± 7.8 | 1.43× | 0/36 | 0.9 |

  The DeepSeek revise run used a different provider and decoding config
  from the DeepSeek discard run; the authors call it "a standalone
  replication rather than a controlled comparison" (§5.4.3).
- **Decomposition (Fig. 1).** GLM-5.3 discard: ceiling 11.3 − cap loss
  1.6 − selection loss 4.3 = 5.4. Revise: 12.3 − 0.6 − 0.1 = 11.6. Three
  discard seeds shipped −2.6 to +1.5 pp. The revise arm picked the
  eligible oracle in five of six seeds (Table 3: 11.8, 6.7, 12.3, 11.3,
  15.9, 11.8; root 36.9–39.0%).
- **Calibration (Table 3, Table 10, App. A.1.1).** 64 of 72 first drafts
  triggered revision, up to 3.44× the root. 96 draft evaluations
  triggered revision (81 at the screen, 15 at 0.95B); 94 valid
  revisions. Search episodes on over-budget drafts 13,500 → 6,300; wall
  clock on them 23.6 → 13.7 h; proposer tokens −38%. Counterfactual K:
  combined-cost violations 86.1% (K = 0) → 31.9 → 9.7 → 5.6% (K = 3).
  Trigger margin, pooled over all 144 GLM-5.3 routers: passing search at
  ≤ 1.00B, 13/109 (11.9%) exceed 2× over all episodes; at ≤ 0.95B, 3/90
  (3.3%); at ≤ 0.90B, 0/53. The one-rollout screen has 92.7% precision
  (38/41) against the full-search trigger.
- **What revision changes (Fig. 5, Table 8, seeds 0–2).** Per search
  conversation: initial drafts 5.3 low / 6.7 medium / 2.7 high turns,
  4,019 tokens; revised 6.5 / 6.8 / 0.8, 2,915 tokens; discard survivors
  9.2 / 3.8 / 1.5, 3,028 tokens. Revision cuts high turns and
  regenerations and keeps medium turns. On held-out (585 conversations
  per group), unneeded human hand-offs fall 135 → 63 and missing writes
  133 → 74.
- **Prose and guards (Table 13, Table 6; 3 seeds each).**

  | Edit space / feedback | Split | Shipped | Mean step |
  |---|---|---|---|
  | 400w prose / failed transcripts | train → test | −0.6 ± 0.6 | −3.6 |
  | 150w prose / failed transcripts | train → test | −3.0 ± 0.4 | −1.7 |
  | 150w prose / write-action diffs | train → test | −0.3 ± 1.1 | 0.0 |
  | 150w prose + guard / diffs | train → test | −0.7 ± 2.1 | −4.4 |
  | 150w prose / write-action diffs | 50/65 | 0.0 ± 4.9 | −1.6 |
  | 150w prose / contrastive pairs | 50/65 | +0.2 ± 1.6 | −0.8 |

  Train → test uses τ-bench's original training tasks (all with order IDs,
  no conditional requests) for search and the 115 test tasks for
  evaluation; 9% of test tasks omit order IDs and 40% have conditional
  requests. On the matched split, failure-fixing rules raise previously
  failed tasks 2.3–3.3 pp and drop previously successful ones 26 pp;
  guards hurt guarded tasks in 32 of 36 candidates (§5.1). The 400w and
  150w-transcript cohorts also ran six and three "reward-agnostic/blind
  control" seeds whose results are not reported (Table 6 footnote).
- **Other references (§5.2, §6, Table 4, Table 11).** Uniform high +9.6
  ± 1.9 pp at 4.4× (115 tasks). Best event router +1.0 ± 1.8.
  Confidence-Turn +2.6 at 1.31× (pre-set grid) and +6.3 at 1.81×
  (threshold chosen after seeing held-out); BAAR-Turn +6.5 at 1.83× (one
  seed over cap on held-out, 2.04×); CPO-RL-Turn +6.8 at 1.37×, its seeds
  collapsing to near-uniform medium, the untrained initial policy, and
  near-uniform low. TF-IDF task classifier at C = 0.1 sends 64 of 65
  tasks to medium (+9.1 at 1.63×). An in-sample task oracle reaches +12.5
  at 1.23×.
- **Transfer and executors (App. D).** Airline, GLM-5.2, open loop: 34/36
  beat root, 27/36 over cap, shipped 5.2 ± 5.1 (t = 1.23, n = 30). On
  Qwen3.8-27B and Inkling 2 Small, higher uniform effort gives no
  significant gain (+4.1 pp t = 1.02; −2.1 pp), so no loops were run
  there; the gpt-oss-20b probe changed max_tokens with effort.
- **Selection noise (App. C.1, C.4).** Among eligible routers, the
  search score correlates r = 0.14 with fresh search rollouts. Re-scoring
  57 eligible open-loop routers with 12 instead of 3 rollouts raises the
  selected gain 8.5 → 9.2 pp against an eligible oracle of 11.7, closing
  22% of the gap.

## Critique / open questions

- **The router gain is mostly a compute purchase.** Against an all-low
  root, any edit that raises effort gains: uniform medium buys 9.1 pp
  at 1.64× with no loop at all. The revised routers spend 1.79× for
  11.6, and the absolute comparison with uniform medium is not
  significant (49.7% vs 48.2%, t = 0.80). The authors say this plainly
  in §6–7; the abstract's "generalize, with 95.6% outperforming their
  initial harness" reads stronger than it is, since 109 of those 180
  routers spent more than 2× to get there.
- **The prose null and the router gain are not matched arms.**
  - Split: four of the six prose settings, including the −3.0 headline,
    run train → test, a distribution shift the router arms never face.
    Only two run on the 50/65 split: 0.0 ± 4.9 and +0.2 ± 1.6.
  - Proposer: Table 13 names only the executor. The prose rows' proposer
    is never stated; the router arms name five.
  - Compute: prose edits leave effort at the root's low tier (0/36 over
    cap in every prose row), while routers spend 1.6–1.9×. So "prose vs
    router" confounds edit type with extra compute.
  - Feedback and loop size differ (failed transcripts, write diffs or
    contrast pairs vs diff plus cost history; the 400w runs evaluate 12
    harnesses, not 13).
  - Power: three seeds, single-seed held-out SE ≈ 3.5 pp; a 0.0 ± 4.9
    null does not exclude a few pp either way.
  The paper's own matched check is weaker evidence against prose and
  stronger against "code beats prose": five single-trigger Python event
  routers, which also buy compute, gain at most 1.0 ± 1.8 pp.
- **Revise vs discard is matched; its significance is mixed.** Same
  proposer, executor, split, loop, cap and seeds; only the over-budget
  handling differs. The difference is 6.2 pp with a seed-level CI of
  −0.6 to 13.0 (it crosses zero); the task-paired t = 3.03 pools task
  noise across seeds. The gap is driven by three discard seeds that
  shipped near zero (−2.6 to +1.5), mostly through selection loss (4.3
  pp), not cap loss (1.6 pp). Why revision also nearly removes selection
  loss is not explained; fewer, more similar eligible candidates is one
  possibility.
- **Some held-out information touched the three-seed sweeps.** Combined
  cost eligibility includes held-out token counts, and App. A.3 says
  intermediate parent choice in online search referenced it. No held-out
  reward was used. The GLM-5.3 six-seed comparison uses search-only
  eligibility, and its parents match under both rules in 24/24 (revise)
  and 20/24 (discard).
- **One post hoc arm is labelled as such.** Confidence-Turn's q = 0.425
  was chosen after seeing held-out results; the paper reports it
  separately. Table 10's K and trigger analyses are retrospective
  replays over recorded drafts, not new runs.
- **Domain and executor are narrow.** τ-bench retail customer service
  with one simulated customer model; one executor whose accuracy
  responds to effort (two others did not). Not a research task. The
  budget is executor output tokens; total tokens rise only 1.21×.
- **Unreported controls.** Nine blind-control prose seeds sit in the
  ledger without results. The abstract's "over 445,000 conversations"
  cannot be reconstructed from the per-setting counts; the ledger gives
  492,143 including screening, allocators and re-scoring.
- **Numbers check out internally.** Table 3's per-seed values give the
  stated means and SDs; Fig. 1's decompositions sum; Fig. 3's 94.7%,
  53% and 38% follow from the counts and Table 5's proposer tokens; the
  180-router totals are consistent with Table 2 plus Table 8's 22
  over-cap GLM-5.3 seeds 0–2. One loose end: App. C.2's "66
  budget-eligible retail candidates" in the repair-bias analysis does
  not match the 57 eligible of 144 two paragraphs earlier.
- **Uniform medium's cost moves between evaluations:** 1.64× (65
  held-out), 1.68× (115 test), 1.65× (Table 11) and 1.82× (2,806 vs 1,542
  tokens in App. C.3.5), so the reference point itself carries ±0.1×.

## Trust signals

- **Credibility:** 2. Four independent researchers (three sharing a
  surname, Gmail addresses) and one Georgia Tech author; arXiv preprint,
  no venue, no Limitations section. The named code repository returned
  404 on 2026-12-08. By the rubric that is a 2. Pulls up, strongly:
  a full experiment ledger with result-file names, exact commands and
  seeds, task-paired statistics, a compute-matched uniform-effort
  reference, a post hoc arm flagged as post hoc, a "standalone
  replication" labelled as uncontrolled, and a conclusion that undercuts
  the method's novelty (it matches uniform medium). It would be a 3 if
  the code goes live.
  - For:
    - The six-seed revise/discard comparison is fully specified and
      matched, and its arithmetic closes.
    - The authors report their own negative reference results (event
      routers, from-medium loops, uniform-medium parity).
  - Against:
    - Code unavailable at ingest; nine control seeds unreported.
    - Prose settings' proposer unstated.

## Follow-up

- **Relevance:** 4. Material new evidence for
  [[concepts/spend-forecast-calibration]] (a proposer's code overran its
  stated cap in 64 of 72 first drafts; measured per-tier telemetry and a
  5% margin fixed it, in a matched six-seed comparison) and
  [[concepts/budget-as-ceiling]] (a per-episode cap on the evolved
  artifact plus a compute-matched uniform-effort reference, the two
  remedies ding2026harnessdelta asked for, applied together). Adds an
  edit-space result to [[concepts/evolutionary-search-grain]]. Not 5:
  customer service rather than research, one executor, a 2 on
  credibility, and the prose null is not a matched arm.
- **How far the entry reaches.**
  - *Summary:* at the text on every number, above it in framing. IDs
    and numbers are right: arXiv 2611.39968, 2026-11-29, 5 authors, 75
    full-loop runs, 966 harnesses, "over 445,000" conversations, a 2×
    budget, −3.0 to +0.2 pp, 172/180, 109/180, 38/72 → 2/72, 11.6 ± 2.9
    vs 5.4 ± 6.4. No wrong number. It omits the paper's own conclusion
    that the revised routers only match uniform medium effort (9.1 pp
    at 1.64×; 49.7% vs 48.2%, t = 0.80), so "routers generalize" reads as
    more than a compute purchase. It omits that 2/72 is the search-only
    count (4/72 on all episodes) and that the 6.2 pp difference has a
    seed-level CI of −0.6 to 13.0.
  - *Why, "a matched null on prompt-level harness edits":* above the
    text. Four of six prose settings, including the −3.0, run on a
    shifted train → test split; only two share the router arms' 50/65
    split (0.0 ± 4.9, +0.2 ± 1.6). The prose proposer is unnamed, and
    prose edits spend no extra compute while routers spend 1.6–1.9×.
    The null is real on its own terms, not matched to the router gain.
  - *Why, "the kind `/elevate` mostly proposes":* above the text. These
    are 150- or 400-word guidelines auto-written from failure traces for
    gpt-oss-120b at low effort in retail customer service, accepted on
    a 150-episode search score. `/elevate` proposals are human-reviewed
    rule, skill and hook changes for a frontier research agent. What
    transfers is a measurement: rules written to fix failures cost 26 pp
    on previously successful tasks, so count regressions as well as
    repairs.
  - *Why, evidence for `spend-forecast-calibration`:* at the text.
    Revise-from-measured-spend is the paper's method, and it comes with
    a measured margin (0.95B: drift 11.9% → 3.3%).
  - *Why, evidence for `budget-as-ceiling` in self-improvement loops:*
    at the text, with a scope note: the cap bounds the evolved
    artifact's per-episode spend, not the loop's own spend, which is
    reported (proposer tokens, wall clock) but not capped.
- **Box check (our inference, 2026-12-08).** Any loop here that edits
  a harness, skill or effort setting and reports a gain should carry two
  references the paper shows are cheap: uniform effort at each tier,
  with its cost multiplier, and the per-task flip count (previously
  passing tasks lost vs failing tasks fixed).
- **Concept candidate waiting for a second source.** *Repair over
  resample for constraint-failing candidates*: when a generated
  candidate fails a hard, measurable constraint (budget, size, validity),
  return the measured violation broken down by the component that caused
  it and revise, rather than discard and redraw. Here it cut violations
  38/72 → 2/72 and proposer tokens 38% without lowering the ceiling.
  Recorded for now as a section under
  [[concepts/spend-forecast-calibration]].
- **Candidates** (cited, not yet in the graph):
  - Tian et al. 2026, "Harness Evolution Hits a Ceiling: When Weight
    Training Should Begin" (arXiv 2610.11655).
  - Jali et al. 2026, "Not All Turns Are Equally Hard: Adaptive Thinking
    Budgets For Efficient Multi-Turn Reasoning in Agents" (arXiv
    2604.05164), the BAAR-Turn baseline's source.
  - Jiang et al. 2026, "HarnessMM: Recursive Self-Improvement for Harness
    Token Efficiency" (arXiv 2610.32813).
