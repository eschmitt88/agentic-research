---
kind: paper
title: "Mark Now, Sweep Later: Scheduling Context Edits under Prefix Caching in LLM Agents"
authors: ["Haoxuan Jia", "Yingguang Yang", "Yang Liu", "Shang Luo", "Chenhao Wu", "Yangming Li", "Yancheng Chen", "Kefu Xu", "Congjing Ran", "Hao Peng", "Philip S. Yu", "Bin Chong"]
institutions: ["Nanyang Technological University", "Peking University", "University of Chinese Academy of Sciences", "Tsinghua University", "Wuhan University", "Beihang University", "University of Illinois Chicago"]
year: 2026
venue: "arXiv 2612.28038 (cs.CL), v1 2026-12-17, preprint, 43 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.28038"
code_url: null    # none named; preregistration plans, change logs and hashes are "in the supplementary material" (p. 33)
citations: null
source: "raw/papers/jia2026mark.pdf"
added: "2026-12-22"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/context-eviction-policy]]"
  - "[[concepts/lossless-context-offload]]"
  - "[[concepts/harness-prescription]]"
  - "[[concepts/budget-as-ceiling]]"
tags: ["prefix-caching", "observation-masking", "context-editing", "sweep-timing", "rent-or-buy", "ski-rental", "competitive-analysis", "offline-optimum", "lazysweep", "cadoc", "self-gc", "cache-hit-rate", "price-ratio", "vllm", "engine-time", "memory-pressure", "preregistered", "swe-bench-verified", "codex-cli", "swe-agent", "openhands", "qwen3-coder", "gpt-oss-20b"]
---

# Mark Now, Sweep Later: Scheduling Context Edits under Prefix Caching in LLM Agents

## TL;DR

Replacing a dead tool result with a stub saves rent (it is no longer re-read
from cache each call) but costs a price (everything after it is recomputed
once, uncached). So **when** to remove it is a rent-or-buy problem whose price
moves. The authors compute the best schedule in hindsight and propose
**LazySweep**: sweep the deepest dead suffix once the rent it has paid plus
this call's rent reaches the price of sweeping it. Over 7,215 recorded
sessions and seven cache price ratios it stays within 6.8% of the optimum under
their default marking (p. 8, Fig. 4). **Eager masking, the "every step"
default, is 1.74–3.05× the optimum at 12.5× prices** (p. 8).

Who decides *what* is dead is out of scope. Marks are given. Five
preregistered live SWE-bench runs on small open models found no solve-rate
cost within about 2 points, but **that bound comes from a pooled analysis
the authors did not plan** (p. 10, p. 37).

## Claims

- The conflict in the masking literature is one effect at different cache
  prices. Lindenbauer et al.'s "masking halves cost" was right for prices
  without a cache discount (§2).
- Any schedule's cost splits exactly into a fixed base, rent on dead unswept
  tokens, and a price per sweep of (w − r) × retained tokens behind the cut
  (Lemma 1, p. 4). The same split holds for measured engine time (Lemma 2,
  p. 7).
- The optimum in hindsight takes O(GT³) time; over full sweeps only, O(T²)
  (Theorem 1, p. 5).
- LazySweep is 2(1 + η)-competitive over full sweeps, where η is how far the
  price rises within a cycle. No deterministic rule does better than 2
  (Theorem 2, p. 5). In steady state it loses only to second order (Theorem
  3, p. 6).
- A rule that prices only the cached tail behind the newest dead result, as
  CADOC does, has no worst-case guarantee (Proposition 2, p. 6, p. 18).

## Methods

- **Model.** Context = ordered segments. A marking rule gives each a death
  time and a stub. A sweep (t, c) stubs every unswept dead segment from
  index c on. Price ratio κ = w/r, uncached over cached (p. 3–4).
- **Rules compared.** Eager (sweep at every death), Never, Every-n (n = 3, 5,
  10, 20, 40), Clear-X (sweep once X ∈ {5k, 20k, 50k, 100k} tokens can be
  reclaimed), Budget-Y (Y ∈ {100k, 150k}), CADOC's commit rule, Self-GC's
  commit test, LazySweep, and LazySweep⁺, which adds a session-length prior
  (mean residual life, leave-one-out per trace set) (p. 6, p. 8). Every-3
  and Clear-5k are the published settings of two systems (TokenPilot and
  Anthropic's context editing, p. 8, p. 10).
- **Traces.** 9 sets, 7,215 sessions, 311,690 calls (Table 9, p. 25). Seven
  are coding agents: Codex CLI with GPT-5.4 on SWE-bench Pro (610 sessions),
  SWE-agent with Gemini 2.5 Flash and Qwen3-Coder 480B, unedited and masked
  (~500 each), OpenHands (1,500) and Nebius SWE-agent (1,496). Two are
  research-like: BrowseComp-Plus deep-research runs (1,500) and a Claude
  Sonnet 4.6 GAIA assistant (110). Median calls per session 14–61.
- **Prices.** κ ∈ {1, 2, 4, 10, 12.5, 25, 50}. Default marking: a result dies
  M = 10 calls after arrival, leaving a 10-token stub (p. 8). Six marking
  rules in all, plus "dedup" (dead when its command is rerun) on the 5 sets
  that record commands (p. 28).
- **Engine.** vLLM 0.11, Qwen3-8B, one H20. A fitted time model (median error
  2.9% on time to first token, 0.2% on decode, p. 7). 12 Codex sessions
  replayed on the engine singly and four at a time; 16 at once on an A100
  under KV memory pressure (App. B).
- **Live runs (App. E).** Qwen3-Coder-30B-A3B on 302 Django and SymPy issues
  of SWE-bench Verified, 5 issues of one repository per session (60
  sessions), dead after M = 5 calls, a 60k forced sweep and 64k stop.
  Paired design: all rules share one trajectory until their sweep decisions
  first differ. Grading rebuilt without Docker from SWE-bench 4.1.0 parsers.
  Analysis plan hashed before grading; margin 5 points. Then four further
  preregistered runs: a confirmation (new seeds), M = 10, gpt-oss-20b, and
  one issue per session (A100, shared). Plus unregistered read-only
  localization runs with Qwen3-8B (E.3).

## Results

### The masking study, re-priced (§2, Table 8, p. 24)

Same released runs, billed at different κ. Input cost of eager masking
(M = 10) relative to no editing:

| Model | κ = 1 | 4 | 10 | 12.5 | 50 | Cache hit, no edit → masked |
|---|---|---|---|---|---|---|
| Gemini 2.5 Flash | 0.24 | 0.52 | **1.00** | 1.17 | 2.88 | 98.2% → 53.7% |
| Qwen3-Coder 480B | 0.50 | 1.08 | **2.00** | 2.32 | 4.89 | 97.8% → 48.0% |

The summarization arm (batches of 21 turns) keeps a 93.0% hit rate and stays
cheaper than not editing up to κ = 50 (0.97). Solve rates barely move (32.8
→ 35.6 Gemini, 53.3 → 54.8 Qwen).

### Against the optimum (Table 1, p. 8; Table 10, p. 25)

Worst case over seven price ratios, M = 10:

| | Eager | Never | Every-5 | Every-20 | Best fixed (hindsight) | LazySweep | LazySweep⁺ |
|---|---|---|---|---|---|---|---|
| Range over 9 sets | 2.05–5.15 | 1.05–3.43 | 1.18–1.80 | 1.04–1.31 | 1.04–1.31 | **1.01–1.07** | **1.01–1.05** |

- LazySweep is within 6.8% in all 63 settings, median 2.6%. No single session
  is more than 24.9% above the optimum at 12.5×, and there it costs 42–66%
  less than eager masking (p. 8–9, Table 12).
- A fixed rule picked on the other eight sets is up to 10.0% off at 12.5×
  and 13.5% at 50× (p. 8).
- **Short sessions should not be edited.** On the research sessions not
  editing is within 1.2% of the optimum and LazySweep costs 1.6% more. On long
  coding sessions LazySweep saves up to 50% against not editing (p. 9).
- Under a hard 64k or 128k window LazySweep is still the cheapest of the
  four rules tested (Table 22, p. 32), though at Codex 64k only by 0.02
  (1.29 vs 1.31).

### Where it breaks

- **Size-aware marking** (big results die after 1–2 calls): LazySweep is up
  to 13.6% off on Codex, because a large fresh result's price rises faster
  than its rent, so the rule never sweeps it. LazySweep⁺ fixes this: within
  6.0% across 378 settings of six marking rules, where every fixed rule is at
  least 63% off somewhere (p. 9, Table 20).
- **Under KV memory pressure the order flips.** With 16 sessions sharing one
  A100 cache, eager masking finished first, in 0.84–0.86× LazySweep's time;
  never sweeping took 1.64–1.66× (p. 23, Table 7). In simulation CADOC, which
  sweeps sooner, was 2.9–5.9% cheaper on average. LazySweep_q, which counts
  observed misses as rent, recovers this: 0.878–0.881 of LazySweep's engine
  work (p. 24).

### CADOC and Self-GC (p. 9, p. 27–28; Tables 14–17)

- **In-order marks:** CADOC's commit rule is close (within 11.0% vs 6.8%;
  better in 13 of 63 settings, by at most 0.3 points).
- **Out-of-order marks (dedup, as Cline does):** CADOC costs 7.4% more than
  LazySweep at 12.5× and 19.4% more at 50×, pooled over 5 sets, and is up to
  29.3% off the optimum against 5.7% (p. 28). Most of the gap is the price
  term, not the choice of cut (Table 16).
- **Self-GC's break-even test** (sweep once expected savings over the
  remaining calls exceed the price) is 1.5–49.4% off the optimum at its worst
  ratio, still up to 38.6% off given the *true* remaining length, and up to
  18.8% with Self-GC's own 30% prune threshold (Table 14, p. 27). The
  forecast is not what fails: each sweep pays for itself, but the next death
  breaks the cache again. Waiting for paid rent batches the sweeps.

### Engine time (§5.3, Tables 4–6)

- On the vLLM replay of 12 Codex sessions, eager masking was 32% slower than
  LazySweep and never sweeping 5% slower; eager's time to first token was
  3.66× the unedited run's (p. 9, Table 5). Engine hit rates matched the
  simulator within 0.16%.
- A price sheet is a poor proxy for engine time: the engine's exchange rate
  runs from 23 (50-token tool call) to 2.0 (2,000-token answer) at a 70k
  context (p. 7). Deciding by a 50× sheet instead of the engine model costs up
  to 7.1% of session time (p. 9, p. 42).

### Live runs (§5.4, App. E, Tables 23–30)

| Run (preregistered) | LazySweep − Overflow-only | LazySweep − Eager | Eager's input cost at 12.5× |
|---|---|---|---|
| First, Qwen3-Coder-30B, M = 5 | **−2.8 [−5.5, −0.2]** | −1.4 [−3.4, +0.6] | 1.63× |
| Confirmation (new seeds) | +0.7 [−1.5, +2.7] | +2.6 [−0.6, +5.7] | 1.67× |
| M = 10 | −0.6 [−2.5, +1.3] | −2.2 [−4.9, +0.4] | 2.28× |
| gpt-oss-20b | +0.2 [−2.4, +2.7] | +0.2 [−2.4, +2.7] | 1.78× |
| One issue per session (A100) | −1.5 [−3.2, +0.1] | +2.8 [+0.4, +5.1] | 2.15× (if every prefix kept) |
| **Pooled, not planned** | −0.8 [−1.8, +0.2] | +0.2 [−0.9, +1.2] | |

(Points of solve rate, 95% intervals; p. 10, p. 33–37.)

- **The first run failed its overflow-only criterion**: a 5-point loss could
  not be excluded, and the authors found no mechanism. The confirmation did
  not replicate it (p. 33–34).
- Solve rates are 24–39%. Sweeping changed *how* sessions ended more than
  whether they succeeded: with gpt-oss, issues ending at the 40-call limit
  rose from 35.6% (overflow only) to 45.6% (LazySweep) and 58.8% (eager)
  (p. 35); with one issue per session, 43.2% / 45.9% / 53.6% (p. 36).
- **After a sweep, the agent re-issued the call that produced a removed
  result** 36.2% of the time under LazySweep and 40.8% under eager (p. 34).
  LazySweep removes larger batches (17.1 results per sweep) and fewer from the
  issue in progress (48.6% vs 83.0% for eager).
- **On a shared GPU eager masking was cheaper by the engine's own count.**
  With 43.2–65.1% of prompt tokens evicted by co-tenants, eager paid 0.79× as
  much for input as LazySweep by reported hits; the 2.15× in the table counts
  hits as if every prefix had been kept, as the plan prescribed (p. 36).
- Read-only Qwen3-8B localization (not preregistered): eager pays 76% more
  for input at 12.5× without solving more (61.0% vs 64.0%, Table 31, p. 40).

## Critique / open questions

- **The abstract's "always within 6.8%" is for one marking rule.** It holds
  for rolling M = 10 over 63 settings. Under size-aware marking LazySweep is
  up to 13.6% off; only LazySweep⁺ (needing a prior) stays within 6.0% (p. 9).
- **"Within 2 points" is from an analysis the authors did not plan** (p. 37).
  The first preregistered run is the one result that fell outside its
  criterion. The abstract calls the runs preregistered and gives the pooled
  bound without separating them.
- **The abstract omits the regime where the conclusion flips.** Under KV
  memory pressure eager masking was fastest on the engine, and on a shared
  GPU it paid 0.79× for input. The authors state this in Limitations (§7);
  the abstract does not. The paper's price model assumes the cache lasts the
  session and that idle gaps never expire it.
- **Marks are taken as given.** A dead result here is assumed never needed.
  Live, 36–41% of removed results were re-requested, which is cost the
  replay study does not see and the live runs absorb. Which content to mark
  is exactly what [[literature/papers/sokolov2026testing]] shows is
  material-dependent.
- **The theory's certificate is loose on real sessions:** the certified factor
  has median 3.5–8.4 while the attained ratio on rent plus price is 1.00–1.24
  (p. 5, p. 17). The steady-state result is for uniform sessions.
- **Live agents are small open models** (~3B active parameters) on two Python
  repositories, with low solve rates. No frontier model ran live. Seven of 9
  trace sets are coding; four share one study's tasks (§7).
- **Self-reported reversals add trust.** App. F lists five hypotheses that
  failed, including a first competitive bound that an independent numerical
  attack broke with 3,151 violations (p. 42). Blinding of the sampling check
  was only partial: stubs reveal which side swept (p. 40).
- **The headline costs are input-token costs.** Total cost per solved issue,
  counting output, narrows the gaps: eager 1.39× in the first run, 1.47× in
  the confirmation pool (p. 33–34).

## Trust signals

- **Credibility:** 3. Exact optimum as yardstick, theorems checked
  numerically, engine replay agreeing with the simulator within 0.16%, five
  hashed preregistrations, public traces, and a frank appendix of failed
  hypotheses. Held at 3: unreviewed, no code release named (plans in
  supplementary material only), live evidence on small open models, an
  abstract that drops the memory-pressure reversal and leans on an unplanned
  pooled bound. Philip S. Yu (UIC) and PKU are a prior, not a verdict.

## Follow-up

- **Relevance:** 4. Turns item 8 of [[concepts/context-eviction-policy]]
  ("eviction commits are a cache decision") from argued to measured against
  an optimum, and shows that [[literature/papers/hao2026selfgc]]'s commit
  test, the hub's existing example, is up to 49% off it. It also contradicts
  [[literature/papers/mason2026missing]]'s "aggressive eviction is correct by
  default" whenever cached tokens are ≥ ~10× cheaper. Not 5: the evidence is
  coding and deep-research traces, not ML-research agents, and it is about
  cost, not task success.
- **Against [[literature/papers/xu2026selfinduced]] (our reading).** The two
  papers bound the same knob from opposite sides. Deferring sweeps keeps
  more dead tokens resident, which moves a harness toward the compaction
  trigger that livelocks in small windows. Jia's rules all fall back to a
  forced sweep on overflow, and the live runs never overflowed (Table 23).
  So in a small window the order is: sweep dead results before compacting,
  and only then summarise. Neither paper tests the combination.
- **Against [[literature/papers/nguyen2026cliffcompaction]] and
  [[literature/papers/lencevicius2026when]].** Same direction (frequent small
  edits cost more under caching), now with a rule that needs no tuned
  threshold.
- **For this box (our inference).** The paper takes Anthropic's ratios as
  12.5×, 25× and 50× across successive model generations (p. 3; "a fortieth
  on the newest models", p. 1), the range where eager masking is worst.
  Anthropic's context editing, clearing once a minimum can be cleared, is
  the paper's Clear-5k: 1.04–1.81× the optimum at its worst ratio across the
  nine sets (Table 1). Sessions of a few dozen calls are best left unedited
  (§8).
- **What would change this note:** a released implementation; live runs with
  a frontier model; a test where marking is learned, not fixed; runs where
  the provider cache expires between turns.
- **Candidates** (cited, not in the graph):
  - Lindenbauer et al. 2025, "The complexity trap" (arXiv 2508.21433): the
    masking study re-priced here.
  - Yao, Zhou and Xu 2026, CADOC (arXiv 2609.37012): the cache-aware commit
    rule compared throughout.
  - Xu et al. 2026, TokenPilot (arXiv 2606.17016): every-three-turns editing.
  - Liu et al. 2026 (arXiv 2608.00101): GitHub Copilot production traces,
    275:1 input-to-output and a 66% hit-rate loss after compaction.
