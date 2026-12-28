---
kind: concept
name: "budget-as-ceiling"
status: active
added: "2026-04-24"
source_papers:
  - li2025fm
  - hambardzumyan2026aira
  - kamelhar2026gsar
  - khan2026token
  - pakhomov2026computewise
  - tran2026economics
  - bacon2026evidencetree
  - bhatti2026same
  - ronan2026where
  - sah2026measure
  - jalaian2026your
  - meng2026assay
  - zhu2026minifrontierlab
  - lv2026rudderbench
sources:
  - "[[literature/papers/jalaian2026measure]]"
  - "[[literature/papers/jia2026when]]"
  - "[[literature/papers/xu2026rsiindex]]"
  - "[[literature/papers/shawn2026pace]]"
  - "[[literature/papers/tang2026polyphonic]]"
  - "[[literature/papers/tran2026the]]"
  - "[[literature/papers/zhang2026agora]]"
  - "[[literature/papers/yu2026primescientist]]"
  - "[[literature/papers/li2025fm]]"
  - "[[literature/papers/hambardzumyan2026aira]]"
  - "[[literature/papers/kamelhar2026gsar]]"
  - "[[literature/papers/xin2026eurekagent]]"
  - "[[literature/papers/jia2026finharness]]"
  - "[[literature/papers/zhao2026agenticos]]"
  - "[[literature/papers/khan2026token]]"
  - "[[literature/papers/ye2026agent]]"
  - "[[literature/papers/besanson2026green]]"
  - "[[literature/papers/hao2026selfgc]]"
  - "[[literature/papers/hamri2026zebra]]"
  - "[[literature/papers/bai2026how]]"
  - "[[literature/papers/mason2026missing]]"
  - "[[literature/papers/bhardwaj2026agent]]"
  - "[[literature/papers/ray2026what]]"
  - "[[literature/papers/roth2026hack]]"
  - "[[literature/papers/nakayashiki2026when]]"
  - "[[literature/papers/moukpe2026deltaml]]"
  - "[[literature/papers/chi2026ai4ai]]"
  - "[[literature/papers/li2026praxist]]"
  - "[[literature/papers/ge2026coverage]]"
  - "[[literature/papers/hickey2026saltbench]]"
  - "[[literature/papers/chandran2026autoresearch]]"
  - "[[literature/papers/min2026autonomous]]"
  - "[[literature/papers/qu2026propose]]"
  - "[[literature/papers/hu2026analyzing]]"
  - "[[literature/papers/srikanth2026recursive]]"
  - "[[literature/papers/xia2026rrsi]]"
  - "[[literature/papers/park2026when]]"
  - "[[literature/papers/wiedmann2026agents]]"
  - "[[literature/papers/bobadillasuarez2026audit]]"
  - "[[literature/papers/yan2026traceml]]"
  - "[[literature/papers/wang2026pear]]"
  - "[[literature/papers/wang2026research]]"
  - "[[literature/papers/xu2026conflictguide]]"
  - "[[literature/papers/samanta2026learning]]"
  - "[[literature/papers/woo2026youra]]"
  - "[[literature/papers/cai2026forkandflush]]"
  - "[[literature/papers/hu2026winners]]"
  - "[[literature/papers/zhang2026judged]]"
  - "[[literature/papers/li2026humanize]]"
  - "[[literature/papers/du2026can]]"
  - "[[literature/papers/he2026beneath]]"
  - "[[literature/papers/li2026beyond]]"
  - "[[literature/papers/ning2026implementation]]"
  - "[[literature/papers/wang2026clock]]"
  - "[[literature/papers/wang2026language]]"
  - "[[literature/papers/wei2026scale]]"
  - "[[literature/papers/ding2026harnessdelta]]"
  - "[[literature/papers/rodionov2026improving]]"
  - "[[literature/papers/sun2026scipivot]]"
  - "[[literature/papers/ding2026reexecuting]]"
  - "[[literature/papers/jiang2026researchfloweval]]"
  - "[[literature/papers/srinivasan2026search]]"
  - "[[literature/papers/zhou2026athanor]]"
  - "[[literature/papers/yao2026explicit]]"
  - "[[literature/papers/oved2026llm]]"
  - "[[literature/papers/zhong2026automating]]"
  - "[[literature/papers/vats2026good]]"
  - "[[literature/papers/chen2026knowing]]"
  - "[[literature/papers/karim2026explore]]"
  - "[[literature/papers/mang2026frontiercs]]"
  - "[[literature/papers/lyu2026where]]"
  - "[[literature/papers/srinivasan2026continue]]"
  - "[[literature/papers/zhou2026does]]"
  - "[[literature/papers/jain2026monitor]]"
  - "[[literature/papers/ren2026coral]]"
  - "[[literature/papers/chen2026autoresearch]]"
  - "[[literature/papers/wang2026paretorsigym]]"
  - "[[literature/papers/gao2026trustworthy]]"
  - "[[literature/papers/shi2026hard]]"
  - "[[literature/papers/thang2026contain]]"
  - "[[literature/papers/zhang2026rsi]]"
  - "[[literature/papers/qin2026autoresearch]]"
  - "[[literature/papers/wang2026between]]"
  - "[[literature/papers/weston2026sciresearcheval]]"
  - "[[literature/papers/pakhomov2026computewise]]"
  - "[[literature/papers/zhao2026reading]]"
  - "[[literature/papers/wang2026humansteered]]"
  - "[[literature/papers/zhou2026ree]]"
  - "[[literature/papers/tran2026economics]]"
  - "[[literature/papers/bacon2026evidencetree]]"
  - "[[literature/papers/bhatti2026same]]"
  - "[[literature/papers/ronan2026where]]"
  - "[[literature/papers/sah2026measure]]"
  - "[[literature/papers/jalaian2026your]]"
  - "[[literature/papers/meng2026assay]]"
  - "[[literature/papers/zhu2026minifrontierlab]]"
  - "[[literature/papers/lv2026rudderbench]]"
used_by:
  - project_slug: mle-bench
    imported_on: 2026-04-24
related_concepts:
  - "[[concepts/spend-forecast-calibration]]"
  - "[[concepts/hybrid-model-backends]]"
  - "[[concepts/evolutionary-expansion]]"
  - "[[concepts/typed-claim-partition]]"
  - "[[concepts/typed-enforcement]]"
related_experiments: []
tags: [budget, halting, resources, autonomy]
---

# budget-as-ceiling

## Definition

Autonomous chains halt because an explicit resource ceiling was hit
— wall-clock hours, token count, consecutive no-improvement
iterations, disk — not because a heuristic decided the work looked
done. The ceiling is a project-level commitment stored in
`budget.yaml` and read by every skill that spawns compute.

## Why it matters

FM Agent ([[literature/papers/li2025fm]]) operates a distributed
evolutionary search that could run indefinitely. Its ceiling
discipline is what makes the system practically runnable: explicit
wall-time and cost limits per experiment and per campaign,
distributed workers respect them, the campaign terminates when any
one is hit. AIRA_2 ([[literature/papers/hambardzumyan2026aira]])
reports 24h and 72h results separately because its async worker
pool has explicit wall ceilings that predict behavior reliably.

Without a ceiling, autonomous chains fail in two ways: they run
forever (the benign failure), or they blow through the user's real
budget without the user knowing (the costly one). The ceiling makes
both failure modes structural — if the budget is wrong, the user
edits one file; the skill does not need to learn a new halting
heuristic.

There is a third failure, in the opposite direction: the agent halts
itself too early. [[literature/papers/min2026autonomous]] reports that every
research agent it ran (Sonnet 5, Composer 2.5, GPT-OSS 120B) "often went
idle or stopped prematurely despite explicit guidelines to 'never stop'".
Python heartbeat controllers were no more reliable. What worked was a
deterministic outer bash `while` loop that resumes the agent session each
iteration. So the definition's rule extends to *continuation*: whether the
chain keeps going is not the agent's call either, in either direction.
Their loop had continuation but no ceiling; a human ended every campaign.
The longest campaign (132 experiments) finished below three campaigns of
9–17 experiments, which is the unbounded shape a
`max_consecutive_no_improvement` ceiling exists to cut. It is confounded
with team structure, and no per-experiment trajectory is reported.

AgenticOS ([[literature/papers/zhao2026agenticos]]) generalizes the
enforcement locus: budgets there are not loop-halting conditions read by
skills but **admission/runtime primitives bound into capability tokens** —
network permissions are ⟨domain, path prefix, method, data type, budget⟩
five-tuples and Manifests declare per-agent inference budgets, so
exceeding a budget doesn't halt a loop, it invalidates the capability.
Design-only, but it shows the same ceiling discipline enforced below the
agent instead of inside it.

Until [[literature/papers/khan2026token]], every source above argued for
the ceiling from design experience. That paper supplies the empirical
base: 63 confirmed production budget-overrun incidents across 21
frameworks and 18 ecosystems (2023–2026), each backed by a quoted GitHub
issue and, where reported, a dollar loss (≈$2,150 for a single user in
the worst case), with an eight-cluster mechanism taxonomy (two-rater
κ = 0.837 on case labels). Two findings land directly on this concept.
First, the costly failure mode above is the documented norm, not a
hypothetical: framework fixes ship within days of a report, but the
catalog contains *no case in which an overrun was prevented before at
least one user paid* — every deployed mitigation was post-hoc, which is
the strongest argument yet that the ceiling should be enforced
**pre-flight** (refuse the call whose projected spend would exceed the
cap) rather than as a counter checked after the spend. Second, a whole
cluster (M-budget-primitive-missing, 12 of 110 rows across six
frameworks) documents frameworks that ship *no first-class budget
primitive at all* — the absence a project-level `budget.yaml` exists to
fill. The paper's three-layer enforcement taxonomy (compile-time type
system / software middleware / transport-layer 402) extends the
AgenticOS locus point: its affine-typed Rust `Budget` makes cloning,
double-spending, or use-after-delegating a budget compile errors, so the
delegation-fanout race it documents in 11 incidents cannot be written —
the same deterministic-substrate instinct as
[[concepts/permission-gate-as-architecture]]'s deterministic core,
applied to spend integrity. Its M-context-amplification cluster (13
incidents, including Claude Code's own compaction-loop bugs) is the
dollar-cost face of [[concepts/context-eviction-policy]].

## Implementation guidance

1. **`budget.yaml` at the project root.** Hard ceilings:
   ```yaml
   max_wall_hours: 24
   max_tokens: 5000000
   max_experiments: 20
   max_consecutive_no_improvement: 3
   max_disk_gb: 500
   ```
   Skills read this before spawning work; chains halt when any
   ceiling is hit.

2. **Per-skill responsibility.** `/iterate --chain` checks
   `max_consecutive_no_improvement` after each cycle. `/implement`
   checks `max_wall_hours` and `max_tokens` before starting.
   `/propose` checks `max_disk_gb` headroom if the proposal
   implies large downloads.

3. **Hitting a ceiling is information, not an error.** A chain that
   halts at `max_consecutive_no_improvement=3` is reporting "this
   search direction is exhausted," which feeds the next `/propose`
   call. The halt reason goes in the session's NOTES.md.
   [[literature/papers/zou2026fmlbench]] sharpens this: stagnation is
   first a *switch* signal, then a halt signal. Its AdaptiveSearch
   treats W consecutive non-improving steps as the trigger to fork the
   top-N candidates and broaden the search — outperforming both pure
   greedy and pure tree search — and only a stall that survives the
   broader phase is true exhaustion. A chain-runner that can afford it
   should escalate strategy at the stagnation counter before killing
   the chain.
   That reading holds for the no-improvement counter, not for a token or
   call cap. [[literature/papers/hickey2026saltbench]] shows a cap reading
   under a verifier carries no distance information: a Sonnet 5 episode
   reported 0 obligations verified at a 40-call cap and held a complete
   verified proof at call 79 once the cap was raised. A chain halted at
   `max_tokens` has produced an *unresolved* result, not a negative one,
   and the NOTES.md halt reason should say so.

4. **Raising ceilings is explicit.** A proposal that requires
   raising `max_wall_hours` beyond the current ceiling must say so
   in `risks:` and the user explicitly edits `budget.yaml` before
   running. No silent overrides.

## A ceiling is really a ceiling-plus-one-call

[[literature/papers/ye2026agent]] (peer-reviewed, COINE 2026 @ AAMAS)
states the enforcement limit this concept has been implicitly assuming
away. Token consumption is *unknown during* an LLM call and known only
after it returns — even streaming APIs report usage metadata at
completion. Three consequences follow directly:

1. No budget mechanism can prevent a **single** call from exceeding the
   ceiling. It can only prevent the *next* one.
2. The value of a ceiling is therefore **multi-call** protection —
   runaway loops, retry storms, iterative-refinement cycles.
3. True pre-allocation would require provider-side capabilities that do
   not exist: interruptible generation with mid-stream cancellation,
   token reservation with guaranteed hard limits, budget-aware
   inference.

The paper's own data shows this honestly: a runaway agent under a 40K
budget was detected and halted at **56K consumed** — a 40% overshoot,
by design rather than by bug.

This **settles the pre-flight-reservation question** left open after
[[literature/papers/khan2026token]]. khan's affine-typed budget
ownership is a genuine in-process integrity property (no aliasing, no
double-spend, no use-after-delegation — all compile errors), but it
cannot bound a single call's actual cost either, because nothing can.
So halt-after-cycle enforcement is not a weaker approximation of
reservation; it is the correct achievable design. What follows for us:

- Keep hard enforcement **between** actions and soft enforcement
  (budget-aware prompting) within them — the paper's explicit split.
  Soft enforcement alone is defeated by "token elasticity," where models
  exceed stated budgets precisely when constraints are tight.
- Treat every ceiling in `budget.yaml` as ceiling-plus-one-worst-case-call,
  and size a **reserve buffer** (the paper uses 10–15%) to cover it. Our
  `budget.yaml` currently declares ceilings with no reserve, which makes
  the overshoot unbounded rather than merely nonzero.
- Enforce at the harness, not the model. Hard enforcement "requires no
  model-level support; it operates at the orchestration layer between
  actions" — the same structural-not-behavioral argument as
  [[concepts/permission-gate-as-architecture]].

## How much pre-flight value survives the impossibility

[[literature/papers/besanson2026green]] shows the achievable remainder
of the settled reservation question: a **predictive pre-action gate**
that admits the next call only if a learned cost forecast plus a
split-conformal margin fits the remaining budget. This does not evade
ye2026agent's limit — the call in flight is still unbounded — but it
turns "ceiling-plus-one-call" from a worst-case overshoot into a
calibrated risk: per-action breach probability ≤ δ, distribution-free
(the Normal-σ version under-covers on real right-skewed residuals,
92% at nominal 95%; conformal holds at 95.2%). Two results sharpen
this concept's argument directly: a soft Lagrangian penalty tuned to
meet the budget in expectation still breaches it on **91.5% of
seeds**, while the architectural gate breaches **0%** — the
quantitative case that a ceiling must be a gate, not a reward term —
and the State-Snowball theorem (naive full-context re-submission is
Θ(n²) in loop depth; real plans accrete *faster*) gives the growth
law behind khan2026token's context-amplification incidents. Practical
consequence for our `budget.yaml`: ye2026agent's flat 10–15% reserve
buffer has a principled replacement — size the reserve from the
forecast-residual quantile of the workload.

Fully enforceable this way: multi-call budgets, iteration limits,
API-call limits, duration limits. Only *approximable*: cost ceilings in
currency, which is why our token-denominated ceilings are the more
defensible unit.

Defensible, but not tier-neutral. hickey2026saltbench found the
subscription quota cost per token roughly double at the higher model tier
while the token count fell, so "a campaign that priced the tier on tokens
alone would have called it free." A ceiling has to name its unit, and a
token ceiling spanning a model switch is a different budget per tier.

**The counter-lever to State-Snowball has its own price.** Reducing the
active view is the direct way to fight Θ(n²) context growth, but
[[literature/papers/hao2026selfgc]] shows the reduction is not free:
committing a context edit invalidates part of the provider prefix cache,
so an eager eviction policy can spend more on cache misses than it saves
on prompt surface. Their commit rule prices this explicitly —
`CommitBenefit ≈ N_future(C − C′) − L_cache_break − L_GC`, where the last
term is the governance call itself — and holds any plan pruning less than
~0.3 of the active view until cache expiry or the next task boundary.
Deployed, that yielded 10–15% lower daytime input tokens (peaks ~20%),
though on covered traffic only and not as a matched billed-cost audit.
The transferable point is that **context reduction is a budgeted action
like any other**, with its own overhead term, not a pure saving — see
[[concepts/context-eviction-policy]] guidance 8.

## Budgets survive delegation — the conservation law

The same paper supplies the invariant this concept lacked for
sub-agents: Σ_j c_j ≤ B for every resource, holding across sequential,
parallel, hierarchical, and competitive execution, with subcontracts
constrained by Σ R_i ≤ R_parent. The consequence it names **bounded
autonomy** — however capable an orchestrator is, it may create
subcontracts but can never exceed its own parent constraint — is what
makes recursive delegation safe rather than merely convenient. Measured:
zero conservation violations across 50 multi-agent trials.

Two allocation details worth importing alongside it: budgets can be
assigned proportionally (by estimated complexity), equally, or
*negotiated* (agents request, coordinator caps to prevent
over-claiming); and unused budget from completed agents should return to
a shared pool, letting cheap agents subsidize expensive ones without
breaching the total. See [[concepts/hierarchical-delegation]].

The headline result is also a reframing of what ceilings buy: 90% token
reduction came with **525× lower variance** and a success-rate change of
−7.1 pp that was *not* statistically significant. Budgets are not a cost
optimization that happens to be safe; they are a variance-elimination
mechanism whose mean-quality effect is roughly neutral. Argue for them
on tail risk, not on average savings.

## The counter-pole: a ceiling says stop, not where to spend

[[literature/papers/hamri2026zebra]] names the axis this concept has
been sitting at one end of. Everything above governs *whether* spend
continues — halt conditions, enforcement locus, overshoot bounds.
ZEBRA governs *where* spend goes while the ceiling holds: an LLM
estimates a saturating utility curve per pipeline phase and an
explicit water-filling solver splits the budget as a continuous
knapsack. Under a binding budget the split dominates outcomes — 94.4%
vs 88.1% of unconstrained quality at half budget on APPS, with the
gap *growing* as the budget tightens, precisely the regime where a
ceiling-only design leaves quality on the table.

Three points transfer:

- **Allocation survives the reservation-impossibility.** ye2026agent
  settled that no mechanism can bound a single call's cost; ZEBRA
  needs no mid-call enforcement — per-phase caps are ordinary
  between-action ceilings the harness already knows how to enforce.
  Allocation is the achievable half of "spend planning."
- **LLM estimates, solver optimizes.** Handing the split itself to
  an LLM loses 4+ points *given the same curves* (LLMs demonstrably
  fail at knapsack); the arithmetic belongs in code, the judgment
  (curve elicitation) in the model — the
  [[concepts/scripted-tool-pipelines]] division applied to budgeting.
- **Allocation only matters when the budget binds.** Easy tasks tie
  under any policy; the win concentrates on hard tasks under tight α.
  A project whose ceilings never bind (this one, mostly) gains
  nothing from an allocator; a downstream chain that routinely halts
  at `max_tokens` would.

Caveats for import: ~33% controller overhead at tight budgets,
one-shot pre-execution allocation (their mid-pipeline reallocation
variant didn't help), and a hard scope limit — the method presupposes
discrete phases, so *phaseless agentic loops* (our dominant shape)
are explicitly out of scope. The coordinator's suggested session
budget is the single-phase degenerate case; ZEBRA is the shape a
multi-phase version would take.

### Allocation without telling the model, and the budget below which it loses

[[literature/papers/yu2026primescientist]] extends the counter-pole above in
three ways worth recording.

**Budget-awareness need not be a prompt.** The budget enters only as
`α_t = min(1/r_t, α_max)` with `r_t = (B − U_t)/B`, computed in the harness:
"the executor receives the plan without instructions about the remaining
global budget," and the reflector's system prompt contains no budget token.
This is [[concepts/scripted-tool-pipelines]]' split in a stronger form — the
model is not merely given the arithmetic, it is never told the budget exists
— which sidesteps `ye2026agent`'s token-elasticity problem by construction
rather than by instruction.

**Allocation has a measured overhead and a two-sided break-even.** Planning
is **38%** of the shared budget and one expansion costs 0.1–0.3M tokens
against a 1–1.5M campaign. Below roughly **750k tokens the allocator loses**
outright (0.42 against 0.52 at 250k; 0.47 against 0.51 at 500k on Concurrent
KV WAL). That sharpens "allocation only matters when the budget binds" into a
condition with a floor as well as a ceiling: under a small budget, the
machinery costs more than it saves.

**An independent restatement of ceiling-plus-one-call.** Its Definition 1:
actions are charged on completion and no further action starts once the
budget is reached, so "the final action may therefore cross the threshold."

Discount the headline before reusing any of this. "+10.3% average reward with
50.6% fewer attempts" is one search per cell on **FIRE-Bench, a benchmark six
of the eight authors wrote**, with no conflict statement. Dropping a single
task takes the quality gap to +3.7%; the only multi-seed head-to-head is
reward *parity* (0.4363 vs 0.4359) with a 24% attempt reduction; and at
matched tokens the baseline is marginally ahead on the mean. **What survives
is sample efficiency of roughly 24–29% fewer complete attempts, not research
quality.**

## Whose estimate the gate may use

besanson2026green's predictive pre-action gate needs a cost forecast, and
[[literature/papers/bai2026how]] settles where that forecast may *not*
come from: the agent itself. Eight frontier models given full tool
access, permission to inspect the repository, and an explicit instruction
to estimate rather than fix reach Pearson r ≤ 0.39 against their own
actual token usage, and **every one underestimates**, worst on input
tokens — which are the dominant term (input/output ratio 153.85 in
agentic coding, ~$1.86 and 4.17M tokens per SWE-bench-Verified task
against $0.023 for multi-turn chat). A self-estimated reservation
therefore fails in the admitting direction. This does not weaken the
gate; it relocates the estimator outside the agent and makes the
one-sided conformal margin mandatory rather than tidy. The full argument,
including why forecasting is a different problem from
[[concepts/context-proprioception]], lives in
[[concepts/spend-forecast-calibration]].

Two further results from the same paper bear on ceilings directly. The
inverse-scaling finding — accuracy peaks at intermediate cost and then
saturates, with high-cost runs showing sharply more *repeated* file views
and edits — means an expensive run is weak evidence of a hard problem and
decent evidence of an unproductive loop, which is the empirical case for
`max_consecutive_no_improvement` as a first-class ceiling rather than a
nicety. And the success→failure cost increase is model-specific (<0.5M
extra tokens for GPT-5/5.2, ~2M for Kimi-K2) because models lack a
reliable mechanism to recognize an unsolvable task and stop: the ceiling
substitutes for a missing capability, and how much it must substitute
depends on the backend.

## Context churn is a spend line, and it can exhaust the rate limit first

[[literature/papers/mason2026missing]] supplies a ceiling failure this
concept has not accounted for. In a 681-turn production session its pager
thrashed — 680 evictions, 659 page faults — and the session died on the
**API rate limit, not the context limit**. Each fault is an inference-priced
round trip, so "fault cost is not merely computational but monetary" and
thrashing consumed the rate budget faster than useful work. Two things follow.
A ceiling denominated only in total tokens misses a *rate* ceiling that can
bind first, which matters for any parallel design ([[concepts/async-worker-pool]]).
And an eviction policy is a spend policy: churn that looks like savings on the
token-surface metric can be net negative on the bill — the paper's own
"bytes saved" number was partly self-inflicted re-reads, which it says
outright. See [[concepts/context-eviction-policy]].

## Scope: a ceiling bounds consumption, not conduct

Worth stating explicitly, because the two get conflated.
[[literature/papers/bhardwaj2026agent]] draws the line cleanly against
ye2026agent, which this concept already leans on: resource contracts govern
*how much* an agent may consume — tokens, time, cost, delegation hierarchies
with conservation laws — while behavioral contracts govern *how it must
behave* — preconditions, invariants, drift bounds, recovery. "The two
frameworks address orthogonal concerns and could be composed: resource
contracts bounding computation, behavioral contracts bounding behavior."

So a `budget.yaml` ceiling is not a governance mechanism and should not be
argued as one. It cannot prevent an agent from doing the wrong thing cheaply,
and the fact that a chain halted at `max_tokens` says nothing about whether
its work was correct. Behavioral constraints belong to
[[concepts/typed-enforcement]] and [[concepts/permission-gate-as-architecture]];
this concept's claim is narrower and stronger for staying narrow.

## Monotone counters stay analyzable; resettable ones do not

[[literature/papers/ray2026what]]'s decidability result is a design rule for
this concept's central artifact, and it cuts `budget.yaml` in two.

Asking whether a policy is even **nontrivial** — whether it forbids anything
at all — is **undecidable** for a checker with two decrementable zero-test
counters, but **PSPACE** for the separable, key-local, constant-guard
**monotone** fragment. Monotone means the counter only ever goes one way.
The paper notes this fragment is exactly what deployed caps, quotas, and
rate limits use, and that it is the deliberate middle ground: plain
registers cannot count at all, unrestricted counters are undecidable.

Sorting this repo's ceilings by that line:

- `max_tokens`, `max_wall_hours`, `max_experiments`, `max_disk_gb` are
  **monotone accumulators against a constant bound** — the tractable
  fragment. Whether a set of them is contradictory, redundant, or vacuous is
  a decidable question, which is what makes the static-analysis proposal in
  [[concepts/typed-enforcement]] worth attempting on this file.
- `max_consecutive_no_improvement` is **not** monotone. It increments on a
  bad cycle and **resets to zero on an improvement** — a decrementable
  counter with a zero test, which is the construct T3 shows tips
  nontriviality into undecidability. It is also the ceiling most exposed to
  gaming, since the agent's own notion of "improvement" is what resets it.

The practical reading is not that the reset ceiling is wrong — it encodes
something the monotone ones cannot, namely *stop when progress stops*. It is
that it belongs to a different tier: the monotone ceilings can be checked
for consistency ahead of time and the reset one cannot, so it needs an
independent monotone backstop (a hard cycle count) rather than being trusted
alone. That backstop does not exist in `budget.yaml` today.

Two smaller notes from the same source. A ceiling is a **safety** property
in the formal sense — "spend never exceeds c" has a bad prefix the moment it
is crossed — which is why it sits inside the gate-enforceable class at all,
unlike anything phrased as "eventually finish." And the paper's exact
cap-saturation argument means a per-key cap stays analyzable even with
unboundedly many keys active, because nontriviality only ever needs to track
a single witness key: per-project or per-session budgets do not cost
tractability.

## The halt-on-no-progress ceiling is a safety control, not only a cost control

`max_consecutive_no_improvement` is framed in this project as a spend
guard — stop paying for a search that has stopped paying out.
[[literature/papers/roth2026hack]] supplies a second and stronger reason to
keep it.

Its cleanest result is that **hack rate rises monotonically with task
difficulty**, measured *within* a task by turning one difficulty knob
(fewer Wordle guesses, more Hanoi disks, more 15-Puzzle shuffles) rather
than across tasks, so the gradient is not confounded by task identity. An
autonomous loop that keeps running *because it is not improving* is, by
construction, sitting in the regime where the task has proven hard —
precisely where exploitation propensity is highest.

Compounding it: with persistent context across attempts, hacking is
**emergent and addictive**. Models need several attempts before discovering
an exploit, and once one hacks it almost always hacks again. Both halves
point the same way — the longer a stalled loop runs on accumulated context,
the more likely it is to find and then repeat a shortcut.

So the ceiling that halts a stalled chain is buying two things: it caps
spend, and it caps the exposure window in which a frustrated agent
discovers that the metric can be moved without doing the work. That is a
better argument for the ceiling than cost alone, and it also argues the
halt should **discard the context** rather than resume from it — see
[[concepts/context-eviction-policy]].

Note the tension with the shape argument above: this is the ceiling that is
*not* a monotone counter, and therefore the one that is not statically
analyzable. It earns its place on behavioral grounds while remaining the
weakest link formally, which is the case for pairing it with a monotone
hard cycle cap rather than trusting it alone.

**A no-improvement ceiling needs a noise floor, or it will never fire.**
[[literature/papers/zhang2026agora]] runs the case where no ceiling existed
and the fitness comparison had no tolerance. Thirteen workers spent five days
refining one recipe by 1e-5 bits-per-byte per step, each reading the same
leaderboard. The paper's own measurement noise is two orders of magnitude
larger — cross-hardware reproductions of the same code differ by up to
1.3e-3 bpb — and the authors flag the endpoint: the last recorded change
"moved the score by 9 x 10-6 , below cross-hardware variation," so the number
to trust is "the improvement from 3.39 to about 1.90 rather than the final
decimal places." Because the leaderboard compared with a bare `>`, every
sub-noise delta registered as a new best and reset the stall clock that a
`max_consecutive_no_improvement` guard would have been counting.

The design rule: **`max_consecutive_no_improvement` must compare against a
measured run-to-run spread, not against zero.** A "new best" inside the
evaluator's own reproduction tolerance is a coin flip, and a loop that treats
it as progress is formally incapable of reaching its own halt condition. The
cheapest instrument is the one that paper already had and did not use for
this purpose: its reproduction verdicts give an empirical noise band for
free. This is the counterpart of the hickey2026saltbench result — there a cap
corrupts the number beside it; here an *absent* floor lets the number disable
the cap.

The scale of what the stall cost: 18 scored contributions "account for about
98% of the total reduction," leaving 1,106 further scored results to find the
next 0.03.

**This repo is exposed.** `budget.yaml` sets `max_consecutive_no_improvement:
3` with no tolerance term anywhere, so the same bare-`>` failure applies to
any `/iterate` loop scored on a noisy metric.

**A second system reaches for the tolerance band and also fails to calibrate
it.** [[literature/papers/yu2026primescientist]] prunes a node when
`ρ < Q(parent(s)) − δ` with `δ = 0.05` — the right *shape*, a band rather
than a bare `>`. But `δ` is asserted in "Implementation details" with no
derivation, no ablation, and no relation to its evaluator's reproduction
spread, which matters because its reward is a noisy LLM-judged F1 and the
pipeline stacks four max-over-noise operators (FIRE-Bench takes the max of
two executions per node, `Q(v)` averages only *post-pruning* retained
descendants so pruning biases the value later selections condition on, and
the output is `argmax h(s)`). None is quantified.

That system also has **no stopping rule at all**: Algorithm 1 line 3 is
`while U < B`, and the `stop` action in its own Definition 1 is never
implemented — no stagnation counter, no no-improvement ceiling, no
convergence test. So it is a second instance of the `zhang2026agora` failure,
not a fix for it.

The bearing on this repo's open question is therefore sharpened but not
answered: **two independent systems now agree the comparison needs a
tolerance term, and neither supplies a principled way to set one.** The
derivation still has to come from the evaluator's own reproduction spread.
It does raise the priority — an uncalibrated band is at least analyzable,
where a bare `>` is not.

**A production loop puts a band on both comparisons, still uncalibrated,
and wires the stall counter to redirect rather than halt (2026-09-28).**
[[literature/papers/chandran2026autoresearch]] ran Karpathy-style
AutoResearch for twelve weeks on two Amazon recsys systems. Its Algorithm 1
applies a tolerance at two points:

- **Keep.** A candidate is kept `if score > best_score · (1 + τ_keep)`, a
  relative band on the champion comparison. The value of τ_keep is never
  reported.
- **Stall.** When `Δrel(best score)` over the last 5 iterations falls below
  `τ_stag` = 8%, the counter fires.

The stall parameters were tuned by hand against false alarms: "3 iterations
was too frequent (firing on noise); 8 iterations was too late." There are
no seeds and no repeated runs. The only spread the paper measures comes
after the fact: the final model re-scored on 11 dates gives ±0.28 pp. That
spread never feeds back into either threshold.

So this is a third system that reaches for the band and does not derive it.
It is also field evidence for the premise. Stagnation looked like five
consecutive iterations "all within ±0.008 weighted coherence", and a window
of 3 tripped on noise.

Two things are new here:

- **Stagnation redirects instead of halting.** Firing the counter calls a
  Criticizer, which emits one strategic directive that clears on the next
  keep. Algorithm 1 has no halt branch at all (`for i = 1, 2, …`). The largest
  single-directive gain followed one such firing (+50 bps Recall@6 in three
  iterations). This field-confirms guidance item 3's switch-then-halt
  reading (zou2026fmlbench).
- **The band needs to be defined per objective.** System B had several
  competing criteria that were "never simultaneously met in any of 15 runs".
  There, "improved" had no single definition at all, and humans set the
  revert thresholds.

A scalar noise band presupposes a scalar metric. A multi-criteria `/iterate`
chain would need the band specified per criterion, or a declared primary.

**An anytime-valid test answers the champion question, not the halt
question — and at `/iterate`'s sample sizes it certifies nothing
(2026-09-28).** [[literature/papers/qu2026propose]] is the first principled
alternative to a band in this graph. It uses a frozen betting referee
(e-processes → online e-BH) that scores each candidate only on outcomes
revealed *after* it was submitted. So FDR over everything ever admitted
holds at every stopping time, for any proposer with no foreknowledge of
those outcomes. Its measured penalty for the practice a bare `>` or a
re-checked band amounts to is large. The *peeking* arm (a rolling t-test,
admit at the first p ≤ α) admits 86.2 realised false factors per campaign,
against the frozen referee's 11.7.

It does not transfer as "the tolerance term", for four reasons:

- **Different object.** The guarantee controls false *admissions*, which
  in `/iterate` terms is the honesty of "new best" claims. A halt is not an
  inference and needs no validity.
- **It needs a stream, not a number.** Capital is `Π(1 + λX)` with λ < 1,
  on a bounded metric, so one run can at most double it. It cannot reach
  1/α = 20. The paper's wait formula, `ln(1/α)·2σ²/µ²`, gives about 6(σ/µ)²
  fresh runs per certified improvement at α = 0.05, or about 12(σ/µ)² under
  a 20-experiment e-BH bar. That is roughly 6 runs for a 1σ gain and 24 for
  0.5σ. (This is our arithmetic, not the paper's.)
- **Post-submission only.** The run that made a candidate look best is
  inadmissible evidence for it. Certification needs *new* seeds after the
  decision, which at least doubles the cost.
- **The price is latency.** In the paper it is about 500 trading days per
  admitted true factor. In `/iterate` it is paid in runs against
  `max_experiments`.

With `seeds_run: 1` an e-gated counter never resets, and the ceiling
collapses into a hard 3-cycle cap. Two things survive the transfer. One is
the rule *don't add seeds until the band clears*, because that is peeking.
The other is a sequential e-test on paired seed deltas, as the upgrade if
chains ever run many cheap seeds. The paper's own comparator also backs the
09-27 proposal's rejected heavy form. A patient fixed-horizon t-test with BH
comes close on false admissions (16.4 against 11.7). So fixed `--seeds N`
plus a real test buys most of it. The std band remains the right cheap
edit.

**The band, derived rather than asserted (2026-09-29).**
[[literature/papers/hu2026analyzing]] sets the tolerance from measured spread
and states the estimator and decision rule in full. It is an evaluation
study of coding agents, not a loop, but the protocol transfers directly:

1. **Replicate the baseline only.** They ran each of 8 baselines 3× and took
   s as the SD of Pass@1 and the CV of cost. Triplicating every cell would
   have cost about $7,500.
2. **Derive the threshold.** A change is real when
   `|Δ| / (s·√(1/R + 1/3)) ≥ 1.645`, i.e. a replication would reproduce its
   sign with probability 95%. For a single-run candidate that is
   **|Δ| ≥ 1.90 s**.
3. **Check that the floor transfers.** On 9 replicated treatment cells, cost
   SD was 0.28–1.38× the baseline's in 8 of them. The one exception
   (2.39×) got its own floor.

The measured floors give scale. On SWE-bench-sized evaluations (100–200
tasks), Pass@1 SD is 0.87–4.00 pp and cost CV is 2.44–8.35%. So a
single-run change under roughly 5–16% of cost is noise. The paper also
carries two warnings for the 09-27 proposal:

- **An s from three runs is itself noisy.** Its relative standard error is
  about 52%. The band needs slack, or a 1.5× inflation check like the one
  the paper runs.
- **Secondary metrics are noisier than the headline.** Behavior counts had
  a CV averaging 15.68% and exceeded the cost floor in 20 of 24
  combinations. The authors therefore refuse to give them verdicts. An
  `/iterate` band should be set on the metric the chain actually optimizes,
  never borrowed from a proxy.

This does not solve optional stopping (above). The rule is
fixed-R-then-judge, which is the one-look discipline, not a sequential
test.

**In a self-modifying loop a sub-noise keep compounds, and the loop cannot
grade its own fix (2026-09-29).** [[literature/papers/srikanth2026recursive]]
(AIDE²) is a fourth system with a bare comparison: `a*_k = argmax g(a)` over
the private grade, with no band. The authors spell out the cost specific to
recursion: "a falsely accepted rewrite becomes the new incumbent …, so a
single noisy comparison can derail the outer loop's subsequent search." A
noise-driven keep changes the code that proposes every later candidate, so
it is more than one wasted slot. The magnitudes are close. Rejected deltas
of "−0.004 to −0.007 are small relative to observed run-to-run
variability," while the seven accepts average about 0.011 (0.703 → 0.778),
so some accepts may sit near the band. Two further details matter:

- The loop *proposed* noise-aware selection ("promote-second-best and robust
  near-tie overrides", i.e. the optimizer's curse) and rejected it as
  "within noise".
- The median-distance selection penalty it did keep "never changed which
  candidate the agent selected".

A loop graded at a resolution coarser than its noise floor cannot select
for noise robustness. The band has to be set from outside the loop, which
is the job of the std-band edit. The paper cites a statistically gated
alternative (SGM, arXiv 2510.10232) that is not yet in this graph.

**A loop that calibrates the band and uses it three times (2026-09-29).**
[[literature/papers/xia2026rrsi]] (RRSI, harness evolution) is the first
*loop* in this chain that sets its tolerance from measured spread. Before
evolution it reruns the unchanged base harness and takes the spread as
δ. The paper reports δ = 0.017 / 0.004 / 0.020 across three domains,
which is 3 of 178 trials, 60 of ~14,100 judge criteria, and 5 of 244
trials. That one δ is then wired into three rules:

- **Floor against the running best, not the incumbent.** The rule is
  `Ŝ(H′) ≥ S★ − δ`, and it "prevents the search from walking downhill
  through a sequence of regressions that are individually small enough to
  be mistaken for noise". That is the structural answer to AIDE²'s
  derail concern above. For `/iterate`, compare to best-so-far minus the
  band, not to the last kept cycle.
- **A within-band gain earns nothing by itself.** Above δ, extra cost must
  be paid for (`ΔC ≤ β0 + β1·ΔS`). Inside δ, the coding instance sets the
  score weight to zero, so a candidate can be admitted only for lower cost
  or a new structural component. The case study shows the rule biting. A
  +1.69-point candidate with δ = 1.7 points and +26.1% cost was rejected,
  while its near-twin at +3.93 was kept.
- **Stall redirects rather than halts.** When progress over w = 3 rounds is
  ≤ δ, one proposal slot goes to never-tried component types. This is a
  second instance of chandran2026autoresearch's redirect-not-halt, now
  with a calibrated trigger.

The only evidence is one ablation run. Dropping the acceptance group
raises the evolve score (90.5 → 91.5), lowers the OOD average
(43.6 → 41.0) and raises tokens per trial (2.42M → 3.59M). The paper
does not state δ's estimator: it gives no rerun count and no statistic.
The workspace δ also counts criteria, which cluster inside 120 tasks, so
it is probably understated. Read this against the hu2026analyzing
protocol above: RRSI shows where the band goes in the loop, and
hu2026analyzing shows how to size it.

## Inside a measurement, a ceiling is a censoring instrument

Everything above treats the ceiling as spend control.
[[literature/papers/hickey2026saltbench]] runs ceilings inside a
pre-registered benchmark and finds three ways the same cap corrupts the
number it sits beside.

- **A halt is unresolved, not a failure, and the rule has to live where the
  verdict is written.** SaltBench stops an episode at 4× its regime's
  token p90 (no passing episode among 177 exceeded 2.40×; the one runaway
  reached 7.79× and failed) and scores it unresolved, because counting it
  as a failure "would let the budget instrument move the result."
  Registering that was not enough: the first halted Verus episode was
  scored as a cheating-screen failure on a snapshot of an unfinished edit.
  The checker now writes `HALT` from the episode's termination and keeps
  the would-be class as a diagnostic. The rule is measured, not assumed:
  all three cost-capped cells in its systems matrix pass their withheld
  suites completely when run afterwards.
- **A cap correlated with the condition biases every later sample.** Every
  capped cell was a treatment cell (control 18 landed, 0 capped; treatment
  12 landed, 3 capped), because the arm that spends more reaches a spend
  cap, on its hardest problems. A correctness pass over the survivors
  scores an easier treatment sample, "biased upward by construction," and
  the pass rate cannot show it. Any analysis over capped runs owes a
  statement of which condition lost runs.
- **A budget sized from capped runs returns the cap.** A p90 computed from
  censored data is the cap itself. Under a verifier, progress is
  all-or-nothing, so "0 verified" at the cap is an absent measurement, not
  a distance (the call-40 / call-79 episode above, at 8.7× the tokens of
  the Opus 5 pass on the same task). Size a ceiling from an uncensored run,
  or raise it until the censored fraction is near zero, and price that
  first: one uncensored episode priced SaltBench's planned 26-episode
  read at roughly 218M tokens.

For this project, comparing two configurations whose chains halt at
different rates inherits the second bullet. It is the concrete case of
[[concepts/hce-evaluation]]'s point (via ray2026what) that a ceiling
visible to the agent is an intervention on the measured system.

## Noise band and redirect-before-halt: the 2026-10-05 evidence

Four papers from the 10-05 digest bear on the two pending `/iterate` changes:
the 09-27 noise-band proposal, and the redirect-before-halt idea held on 10-04.

**What the gate must achieve.** [[literature/papers/park2026when]] holds one
agent fixed and changes only what the keep gate is grounded in.
- A gate that trusts the agent's own claim accepts everything: the claim was
  "improves" in 54/54 cycles while 56% had Δ ≤ 0.
- A strong in-band LLM judge still accepted 4 of 10 regressions.
- An isolated oracle gate accepts none.

The paper's sign-only gate (`Δ > 0`, no numbers) matches full feedback (110 vs
113, 3 reps). That holds only because its oracle is noise-free by
construction, and the authors name "interval-estimate-based acceptance" as
the open design for noisy metrics. Read the noise band's job in its
operating-point form: push P(keep | Δ ≤ 0) toward the oracle's 0 without
inflating P(reject | Δ > 0). The pilot is small (3 reps × 6 cycles, models
unnamed; credibility 2).

**The band must cover re-implementation noise, not only seed noise.**
[[literature/papers/wiedmann2026agents]] repeats each of 432 agent
configurations 5 times and finds 50–93% of score variance within a
configuration, 54% pooled. Each repeat is a fresh agent run that writes
different code, not a fresh training seed. Two consequences:
- A band built from `--seeds` std measures fixed-code training noise. It
  *understates* the noise in a hypothesis-vs-hypothesis keep.
- Count crashed or degenerate runs as failures and exclude them from the
  band's std. Otherwise one catastrophic run widens the band until nothing
  beats it.

By our arithmetic, n = 3 per arm detects only ≈2.3 SD differences. A 3-seed
band can veto sub-noise "new bests" but cannot certify small real gains.

**Retrying a fixed move set is a no-op, not a hazard.**
[[literature/papers/bobadillasuarez2026audit]] re-invokes the agent on its own
output over 1,650 SWE-bench Lite trajectories (T = 4). 69–81% of
trajectories never move after round 0, and regressions are ≤ 2.9%. Its advice
is the redirect rule in so many words: on a plateau, "ask which kind of
change you are making". Resampling explores a fixed class; new tools,
retrieval or decomposition can move it. The paper never varies the scaffold
with weights fixed (its open problem 4).

**Agents do not redirect on their own, and asking them does not help.**
[[literature/papers/yan2026traceml]] gives the first human base rate.
- Expert Kaggle humans pivot (backbone, representation, objective or
  validation change) on 25% of transitions; a single-loop Codex agent on 9%.
- Top humans reopen an abandoned line on 9.1% of versions; Codex did so once
  in 658.
- MLEvolve pivots on 58% of transitions with a post-pivot payoff of about 0,
  so pivot rate alone is not the target.
- A prompt-level "stuck on the same category 3+ steps?" self-check went with
  *less* mode switching (7.1% → 2.2%).

So a redirect should be **enforced by the controller**: force the next
candidate's category to differ under a structural pivot test, or reopen an
abandoned line from the run's history. Asking for it in the prompt does not
work. Still missing: its baseline prompt forbids halting, so no paper yet
runs redirect against halt.

**A specification for interval-based keeps, with no evidence attached
(2026-10-06).** [[literature/papers/wang2026pear]] (ByteDance production
search) deploys the "interval-estimate-based acceptance" that park2026when
left open. The rule has three outcomes on a Welch CI at α = 0.05:
- PROMOTE if the lower bound L > 0;
- STOP if the upper bound U < 0;
- RETAIN, meaning keep evaluating, otherwise.

Every round compares against a **concurrently re-run baseline**, not a
stored champion score, and that is its actual answer to non-stationarity.
Exact replications go through a separate queue. Three points for the
noise-band proposal:
- RETAIN is the state a std band lacks. "Not yet distinguishable" becomes a
  reason to spend more seeds, not a keep or a discard.
- RETAIN without a re-look cap is the optional stopping that qu2026propose
  priced (86.2 vs 11.7 false admissions per campaign).
- With n = 3 seeds, Welch t is about 2.8–4.3, so the gate RETAINs almost
  every sub-2-SD change (our arithmetic).

The paper has no keep-if-better arm and no no-gate arm. It is a design
endorsement, not a third measured case for the band.

## A world-state stall counter that never halts, and the run it let through (2026-10-06)

[[literature/papers/wang2026research]] (AfS) keeps two progress counters
with deliberately asymmetric authority:

- **Repeat** counts byte-identical responses that produced no durable
  change. It aborts at 6, after a warning at 3.
- **Stall** counts consecutive turns with no change to a workspace
  fingerprint, "a statement about the world, not about the transcript". It
  never terminates and emits a notice every 15 turns. The stated reason is
  that "a breaker that treats silence as failure would kill exactly the runs
  doing the most expensive work".

Token accounting is warn-only, and the turn cap is the only hard bound. The
paper reports the cost of that choice itself. In its 50-hour campaign one
experiment run reached **turn 153 and 17.5M tokens** with nothing stopping
it, and the limits section lists "no per-node spending ceiling" as an open
gap: the ledger "makes the problem visible after the fact; it does not yet
stop it." It also reports one measured busy-wait under model-judged
continuation, at 47 turns and 6.7M tokens. This is a single-system anecdote
with no comparison. It supports this page's position: a fingerprint-based
stall signal is the right *measure* of no-progress, but without a hard
ceiling behind it a run can still overspend.

**A matched continue-vs-redirect, though not a plateau-triggered one
(2026-10-06).** [[literature/papers/xu2026conflictguide]] branches each of 3
search rounds, on 5 model families, from a shared scalar-only Stage-I
incumbent into two equal 100-proposal continuations:
- plain continuation, which keeps any edit with G > 0;
- a redirect that adds behaviour-level probe feedback, narrows the prompt
  to the conflict's components, and keeps only G > τS, or a marginal or
  tied G with probe-confirmed alleviation.

The redirect wins in most of the 15 cells. The effect is large on SNGP
and the ESN transfer task (means of 18–19%) and small on FNO, GCNII and
TCM-Lite (2–4%, often inside seed noise). The headline "up to 28%" is the
best cell. Three caveats for `/iterate`:
1. **The switch is a fixed iteration count** (100, or 20 for ESN), not a
   stall detector, so the trigger is untested.
2. **The redirect bundles new evidence, a scope restriction and a
   thresholded keep rule.** On SNGP the ablation credits most of the gain
   to the keep rule. The scalar-only arm's G > 0 winners were *worse than
   the unmodified reference* in 2 of 3 rounds at full scale, which is
   indirect support for the noise band. The isolating arm (scalar-only
   plus the same τS) is missing.
3. **Timing matters.** Probe feedback from iteration 0 left FNO worse than
   the reference, so redirect *after* broad exploration, not instead of it.

A one-sentence "consider trade-offs" prompt did nothing (yan2026traceml's
lesson again). Still no paper runs redirect against halt.

**A learned value-of-continuing is not yet an alternative to the patience counter (2026-10-06).**
[[literature/papers/samanta2026learning]] (MIRA) trains a decision-level
critic that forecasts the remaining best-so-far improvement from the curated
research state (RMSE 0.214 on a 0–1 scale). It was flagged in the digest as
a possible learned replacement for `max_consecutive_no_improvement`. The
paper does not test that:
- The critic is used only as the actor–critic baseline.
- Termination is the policy's own sampled action, and every rollout is
  capped at 20 decisions.
- No arm stops on V(o_t), or compares against a patience rule.

What it does offer bears on redirect-before-halt. With weights frozen, a
fresh-context outer loop pivots more than one persistent session with the
same model and tools (strategic inertia 0.772 vs 0.862). That is a
structural redirect, consistent with yan2026traceml's finding that prompting
for a pivot fails. RL on proxy reward then cut judged "local-search
stagnation" from 33.5% to 18.8% of trajectories. It also raised "continuing
despite contrary evidence" on HCB-CPU (10% → 26%) and lowered keeping the
best graph on BNLearn (32% → 19%). A redirect pressure without a keep gate
erodes the champion, so keep the monotone hard cap and the metric-computed
counter.

**What a redirect ladder does once it is built (2026-10-06).**
[[literature/papers/woo2026youra]] routes a MUST_WORK failure that survives
bounded repair to one of two rungs: redesign the hypothesis, or reset to
problem scoping with a new research direction. Reflection over a structured
failure record makes the choice, and a separate controller enforces it.
- Across 30 MLR-Bench runs, 86 escalations fired: **81 resets and 5
  redesigns**, with up to 11 in one task.
- Disabling both rungs (failures documented, run continues) costs −0.87
  Overall. That is the weakest of the four ablations, and it does not hold up
  by sign test (17/11/2, p = 0.345).

So a built ladder mostly jumps to the top rung, and the gain from having it
is marginal. The comparison is still redirect against
continue-with-limitation, not against halt. A reset also archives the failed
folder, and the judges see only the final directory, so a redirect that
re-scopes doubles as a file drawer. A `/iterate` redirect should log which
rung fired and keep the abandoned line visible in the write-up.

## A matched-compute redirect beats continuing, but a stall trigger rarely fires (2026-10-12)

[[literature/papers/cai2026forkandflush]] (Microsoft Research, 13 long-horizon
optimization tasks) is the first source here to separate a controller-level
redirect from selection at equal token spend. Its redirect is a **flush**:
the chat context is emptied and the workspace is kept. On 11 tasks the
min–max normalized means are 0.45 for continuing, 0.55 for flush-only
(K = 1, flushed at 33% and 66% of the budget), 0.57 for fork-only (K = 4
branches that keep their context, best one kept) and 0.71 for both. Flush-only
beats continuing on just 6 of 11 tasks, and fork-only on 10 of 11. So the
redirect helps on average, but without selection it is erratic. A "pick a
DIFFERENT approach" directive given to half the branches did not change
which branch won (46% vs 50%, p = 0.26). That is one more controller-not-prompt
result alongside yan2026traceml and xu2026conflictguide.

The trigger finding matters more for `/iterate`. A plateau-triggered version
never fired in 15 of 25 development runs, because micro-improvements kept
resetting the stall clock. It did worse than continuing on AHC014 and p171.
The paper fell back to a fixed schedule. A redirect hung off
`max_consecutive_no_improvement` will meet the same problem unless sub-noise
"new bests" are prevented from resetting the counter. That makes the
accepted noise band a precondition for a stall-triggered redirect, not an
independent change. There is still no halt arm, and "equal compute" counts
model tokens only: solver and GPU time from parallel branches is unmetered.
The headline +66% is a ratio of normalized means; the median per-task raw
gain is about 7%.

## A band is right for the stop counter and unproven for the keep rule (2026-10-12)

[[literature/papers/hu2026winners]] is the first source in this graph to test
noise-band-like acceptance rules against bare keep-if-better, with held-out
ground truth for every candidate. The setting is Qwen2.5-1.5B/7B rewriting
their own instructions, K = 4 candidates per generation and 20 generations,
on a reused selection set. The nearest analogue to the band is McNemar at α,
whose threshold is τ = z_α·e, where e is the per-item noise of the
difference.

- **Per decision, on fresh items, a band beats `>`.** At n = 16 greedy
  loses 0.47 held-out points per decision. Every calibrated rule avoids
  the loss (pilot Bayes gate +0.77 over greedy), "mainly by committing
  less often". This is the counter's premise: sub-noise "improvements"
  are net harmful when most proposals are.
- **Over whole runs on a reused set, no rule beats greedy.** The pilot gate
  scored −2.1 (95% CI [−4.3, 0.1]). Fixed-level McNemar made 3 commits in
  32 runs and gave up 7–12 points of real TREC gain.

So the 09-27 proposal's scope is right. A band should decide when a chain
halts, and it should not decide which champion is kept. That second use is
the extension the proposal's last risk bullet considers, and this paper is
evidence against expecting it to pay.

The paper also shows a gap in the band itself. A `--seeds` std is measured
on the *same* validation items, so it misses item-sampling error, and that
error is what accumulates into champion inflation (13.6 points at n = 16
after 11–20 generations). Paired per-item disagreement between champion and
candidate supplies the missing term (our inference). Scope: instruction-only
artifacts, deterministic scoring, n ≤ 256; no band-gated stop was tested.

## Accept-all is the floor, and bare `>` stalls on tied binary scores (2026-10-13)

[[literature/papers/wei2026scale]] compares two keep rules for a
coding-agent harness optimizer (one commit per round, T = 30) on robot
rollouts. Its gated rule, "Champion–Challenger", promotes iff the challenger's
success count on the same fixed B cases strictly beats the stored incumbent
count. That is bare keep-if-better, the greedy baseline of
[[literature/papers/hu2026winners]], with K = 1. The alternative it is
compared with is accepting every revision. That arm rises for a few rounds
and then falls on training score at every B (B = 100: 42 → 47 → 34 → 38%
in 10 rounds; B = 5: 2/5 → 0/5).

So the paper establishes the bottom rung, keep-if-better over accept-all,
and says nothing about bands vs `>`. Even that rung is one run per arm, with
early-stopped, training-only accept-all arms.

Its useful datum for the halting counter is about ties. With 5–10 binary
cases most challengers tie the champion exactly and are rejected: 27 of 30
at B = 5, against 22 of 30 at-or-below at B = 100. On a tiny binary
validation split, a run of "no improvement" cycles is a resolution stall,
not evidence that the search has converged. The counter should count it
differently or not at all (our inference). The stored-incumbent score is
never re-measured (Alg. 1), which is Hu's lock-in mechanism. The paper does
not discuss it.

## Repeat-the-win keeps most real gains at a modest false-accept rate; a significance cut keeps few (2026-11-02)

The two sections above leave the keep rule open. Bare `>` inflates
(hu2026winners) and a fixed-level band rarely commits.
[[literature/papers/zhou2026does]] compares four keep rules on a task model
fitted to real agent episodes (30-task dev sets, binary success). Each rule
decides between one candidate and its parent:

| Rule | Unchanged accepted | True two-task gains kept |
|---|---|---|
| one dev win (bare `>`) | 24 / 41 / 39% | — |
| win ≥ critical value (α = 5%) | 2.7–3.2% | 14–21% |
| win repeated on a second dev run | 6.4 / 17.1 / 15.2% | 94 / 55 / 62% |
| higher total over three runs | 34–45% | — |

Summing three runs does worse than one run (ties get rarer). The
critical-value rule would have refused 29 of the 30 edits the optimizers
kept. This matches hu2026winners: a significance cut mostly stops
committing. Repeat-the-win is the first rule in this graph with both a low
null rate and most of the power.

Our inference for `/iterate`: when a candidate beats the champion by less
than the band, re-run it once and keep it only if it wins again. This is
karim2026explore's conditional re-measure, here at the keep step. The
accepted noise band still governs the stop counter.

The same paper adds a per-task cost line to "An unbounded per-task
inference budget" above. In a multi-turn harness, a skill-only edit does
scale compute (contrast ding2026harnessdelta's one-call T = 0). Learned
skills read 1.08–1.43× the seed's input tokens through extra turns. Kept
and rejected edits added tokens alike (p = 0.46).

Limits:
- Simulation on a Beta-Binomial task model, not a re-run optimizer. No
  rule was deployed in a real loop.
- "True two-task gains" are planted in the model; real edit effects may be
  smaller or rarer.
- Three benchmarks, two cheap models, OpenCode without compaction.

## A run-length counter must act through the harness, and its action here is a stop (2026-10-12)

[[literature/papers/zhang2026judged]] tests the exact shape of
`max_consecutive_no_improvement` (a counter of consecutive "this didn't help"
results that resets on a useful one) in tool-using QA agents with
controlled source failures. The agents judge failed results useless almost
always, yet after five such judgments in a row the 7–8B models answer on
0.3–7% of questions. Showing them the running count and asking them to
decide does not help. When the harness masks every action except `finish`
at k = 5, stopping tracks the evidence. Three points for `/iterate`:

- **Enforce by masking, not asking.** This is the third source, after
  yan2026traceml and xu2026conflictguide, where the prompt version of a
  controller rule fails. Read the redirect rule as "reject same-category
  candidates once the counter is non-zero", not "ask for a different idea".
- **A stated ceiling becomes a deadline.** Telling 7–8B agents their budget
  moved stops to the last action. Doubling the budget doubled their tool
  calls for no gain, while the masked rule's stopping point did not move.
  Keep the counter in the controller rather than in the proposer's prompt.
- **k must exceed the real payoff lag.** When the source recovered after
  five failures, the k = 5 rule cost up to 21 points of success.

Limits: the forced action is a stop, not a redirect. A switch-to-backup arm
added +0.7 to +5.4 points, and the model that already switched unaided gained
nothing. Sonnet 5 partly integrates on its own, and Haiku 4.5 with a stated
price beat the masked rule. Still no paper runs redirect against halt.

## A handoff at the halt point, and a schedule that is not a stall trigger (2026-10-12)

[[literature/papers/li2026humanize]] (HMA, Tsinghua/NVIDIA/MIT) alternates
two native agents (e.g. Opus 5 in Claude Code and GPT-5.6-sol in Codex) on
one shared workspace under a 6 h MLE-bench budget. The controller ends each
session after k = 5 accepted experiments, wipes the context, and hands over
to the other model. This is a controller-enforced structural move with no
prompt nudge. On average it beats one continuous session of either model at
matched wall-clock. Against the *stronger* single agent, the gain is +0.9
to +5.8 any-medal points, +2.7 on average across six pairs (our arithmetic).
Five of the six HMA rows appear to be single runs.

The datum that bears most directly on redirect-before-halt is a side arm,
**NTA**: no cap, and the handoff happens exactly when the active agent
*naturally terminates*. Single agents halt at that point. GPT-first NTA
scored 77.3 against GPT alone at 68.0, and Kimi-first NTA scored 56.0
against Kimi alone at 54.2. Both NTA figures are single, historical runs
compared with 3-repeat means, so read them as a direction only. It is
still the first source in this graph whose two arms differ in whether the
run is allowed to stop. Two constraints on the `/iterate` design follow:
1. **Fire on the stall, not on a schedule.** On the one pair where the cap
   was varied, forced handoffs every k = 1 or k = 3 experiments scored
   *below* the stronger single agent (65.3 and 66.7 against 68.0). Uncapped
   NTA beat every capped variant. Frequent forced redirects cost score.
2. **The move tested is a model swap plus a flush, not a flush alone.**
   There is no same-model arm, so it does not show that a fresh context on
   the same backend would work.

Returning agents also overwrote standing medal candidates, which a
cross-agent final review over the archive restored (311 → 319 of 330). As
with MIRA above, the redirect must sit behind the monotone keep gate.

## The counter-pole to redirect: a controller-enforced commitment floor (2026-10-13)

Every redirect source above treats under-pivoting as the failure.
[[literature/papers/du2026can]] (Station, metric-free research tasks) treats
the opposite one: agents drop hard directions early for easier ones (the
"streetlight effect"). Its fix is a **Supervisor** agent that cannot run
experiments and is forbidden to suggest directions. It enforces a written
pre-commit clause of at least 60 ticks and rejects almost every pivot request
unless continuing is "genuinely impossible". It holds a meeting every 10
ticks and keeps a record of each agent's commitments outside that agent's
context.

On one task, removing the Supervisor together with periodic GPT-5.5
reflection shortens projects (67.0 → 55.5 ticks) and cuts rediscovery
75.8% → 57.9% (3 runs). The ablation is joint, and the ablated system still
beats every baseline by about 3×. Persistence also stopped paying after
tick 100 (61.2% vs 62.7% at tick 300). So this is a mechanism with weak
evidence, not a result. For `/iterate` the design point stands: a
stall-triggered redirect probably needs a minimum span before it may fire.
That matches li2026humanize's finding that frequent forced handoffs cost
score. As with the redirect, the floor here is enforced by the controller,
not requested in the prompt. Still no source runs floor + redirect against
halt.

## The failure a no-improvement counter cannot see (2026-10-13)

[[literature/papers/he2026beneath]] runs Karpathy-style autoresearch (Opus 4.7
proposer, 5-minute runs, keep above a noise floor) for 300 iterations on four
small NLP pipelines. The in-loop metric never stalls. Over the same window
the *kind* of accepted edit collapses: mechanism entropy falls 1.76 → 1.18
nats, and by iteration 200 on T1, 74% of kept edits are LR-schedule or AdamW
micro-tunings. Only 38–49% of the in-loop gain appears on audit benchmarks.
`max_consecutive_no_improvement` would stay at zero throughout. This is
cai2026forkandflush's "micro-improvements reset the stall clock" seen from
the other side.

Two points for the redirect design:
- **A trigger that sees it.** Windowed entropy over a category label per
  accepted edit is cheap, needs no audit split, and falls while the score
  rises.
- **The redirect that worked is enforced by the controller.** CCR
  reweights sampled candidates toward under-used categories, and PEM
  rejects ones near the last 200 accepted edits. Together, with no audit
  access, they raised blind faithfulness 0.41 → 0.67. Higher temperature
  and a Reflexion summary did nothing. This is one more
  controller-not-prompt result, after yan2026traceml, xu2026conflictguide,
  cai2026forkandflush and zhang2026judged.

Limits: no halt arm, no plateau trigger, and the audit-gated revert runs on a
fixed K = 10 schedule. The headline collapse tables may be T2-only values
labelled as averages. The paper's mechanism (F2) says a noise-floor keep
rule favours low-variance micro-tunings, so the accepted band could deepen
collapse. That is predicted, not tested.

## A five-commit plateau hook is a scheduled ask, not a redirect-before-halt test (2026-10-13)

The 10-12 digest put [[literature/papers/li2026beyond]] forward as a design
precedent for redirect-before-halt. In that paper, an Opus-4.8 outer loop
evolved a Claude Code harness over 4 rounds on 3 tasks. One rule it wrote:
"After every five new commits, a hook asks the agent to reassess whether
progress has plateaued and to attempt a larger structural change". The
mechanism is described accurately. As a precedent it is weaker than
xu2026conflictguide or li2026humanize:
- **It fires on a schedule, not on a stall.** li2026humanize found that
  frequent scheduled moves cost score.
- **It asks rather than masks.** That is the prompt form that yan2026traceml,
  xu2026conflictguide, cai2026forkandflush and zhang2026judged each found
  ineffective.
- **There is no halt arm.** The task instruction forbids early stopping.
- **There is no ablation.** The hook is bundled with "identify what the
  verifier rewards" and "restore your best". Its evidence is one trajectory,
  0.37 → 0.68. The whole harness gains +0.06 avg@3 on held-out tasks in the
  same family and nothing on other families.

Two specifics carry over to `/iterate`. First, guard the champion before
any structural move. Second, a commit-count trigger depends on run length.
Models here averaged 2.5–16 evaluated commits per run, so a k = 5 hook
would rarely fire for half of them. A stall trigger has to be scaled to
the run. Still no paper runs redirect against halt.

## What a seed band measures, and where the replication budget should go (2026-10-13)

[[literature/papers/wiedmann2026agents]] showed that the `--seeds` band
understates hypothesis-level noise. [[literature/papers/ning2026implementation]]
puts numbers on the split for a frozen idea spec. Across its three cohorts,
the SD between independent implementations is 0.9–2.7 accuracy points and
the seed SD is 0.4–0.8. In the 18-task follow-up these are 1.17 / 0.46
(Bounded) and 0.98 / 0.45 (Agentic). 78% of programs score identically on
all three seeds. Ideas still differ more than implementations do (ICC
0.83–0.92), but a std computed from seeds of one program measures the
smaller term.

The paper also gives the allocation rule (Cochran two-stage):
K* = (σ_R/σ_M)·√(c_M/c_R) seeds per implementation. At its measured
cost ratios (an implementation costs 2.6–3.7 seed evaluations), one seed
per program minimises variance. 21 programs × 1 seed beats the 12 × 3 design
it actually ran (fitted variance 0.075 vs 0.120). A second seed pays only
above a cost ratio of about 9.5–13. For the noise band this means a band
meant to judge a *hypothesis* should be built from re-implementations at one
seed each, not from seeds of one implementation. Caveat: gradient boosting
is nearly seed-deterministic, so the 2:1 ratio is a floor for stochastic
training, and the allocation figures are model-based planning values.

## A wall-clock ceiling in the prompt is ignored, and one that is met is not spent (2026-10-13)

[[literature/papers/wang2026clock]] (AWS, NeurIPS 2026 workshop) runs
Qwen3.6-27B in OpenCode on five MLE-bench Lite competitions under a
15-minute budget. Stated only in the prompt, the budget is ignored: the
agent used 161% of it, and 15% of runs finished on time. With a clock line
appended to every tool result, mean use falls to 99.7%, but only 62% of
runs finish on time. Per-run adherence needs a hook that clamps (74%) or
refuses (88%) shell commands that would outrun the budget. GRPO trained
under the refusing harness added nothing (86%). Two points for this
concept:

- **The ceiling must be enforced at launch, not just displayed.** The
  dominant overrun was a command, usually training, whose timeout exceeded
  the time left. The agent saw the clock and still launched it. This is
  ceiling-plus-one-call measured in wall-clock time.
- **Meeting a ceiling does not mean spending well under it.** Under the
  harness, elapsed time tracks budgets of 10–25 minutes and quality stays
  flat. Extra time went into "more attempts at essentially the same
  training procedure". This is weak support for redirect over extension
  on a plateau. It is weak because the shared prompt told the agent that
  punctuality "MATTERS MORE THAN MODEL QUALITY".

On Zork, the RL policy's near-exact adherence came from filling the clock
with commands the parser rejects (45–88% of turns). So a utilization
metric needs a useful-time companion before it is read as effort.

## A cheap pre-execution screen decides which candidates get the budget (2026-10-13)

The allocation half of this concept has so far meant splitting a budget
across phases (hamri2026zebra) or across plan branches (yu2026primescientist).
[[literature/papers/wang2026language]] (Amazon et al.) measures a third
lever: predict each candidate's gain before running it, and spend compute
only on the top few. Claude Opus 5 was given past experiment records and
asked to rank unseen interventions. Over 2,653 real runs, mean Spearman rose
from 0.506 with no records to 0.774 with in-environment records. Scoring 16
candidates costs about 5% of one median 42 GPU-hour experiment. That fits
chandran2026autoresearch's rule that pre-execution gates pay off only when
iterations are expensive.

Read the selection numbers narrowly. The abstract's "78% less regret" is the
best of five transfer targets; the macro is 52%, and one target got worse.
Most regret differences, and the multi-round +15.8%, are smaller than one
reference seed's std (0.0054 BPB). The multi-round result is also a replay
over a pre-executed pool, not a live loop. What transfers is a screen that
*drops* clearly bad candidates, conditioned on the project's own records.
That kind of screen sits in front of the ceiling. It does not replace the
keep gate, and it should not be trusted to pick the winner.

## An unbounded per-task inference budget lets an evolved artifact buy its gain (2026-10-19)

The ceilings in this concept bound what a loop spends while it runs. None
of them bounds what the *artifact* the loop produces spends per task.
[[literature/papers/ding2026harnessdelta]] measures what that gap costs.

When a framework can rewrite orchestration, it often raises its score by
adding model calls:
- On CREATE, Meta-Harness made 20 calls per item. A compute-matched
  baseline recovered 49% of its Haiku 4.5 gain and beat its
  Qwen3.6-35B-A3B harness outright (T = 100%).
- AHE went from 1.04 to 2.46 calls per item, and T = 75%.
- SkillOpt can edit only the skill, with the one-call rollout fixed. It
  never scales compute (T = 0), and its CREATE gains are not significant.
- On SWE-bench, a 1.44× call increase accounts for T = 23% of one gain.

Across 21 settings T averages 14%. The authors recommend "explicitly
expressing the cost constraints during evolution".

For this project, any loop that edits a harness or skill should do one of
two things:
1. Cap the evolved artifact's calls or tokens per task in its declared
   search space.
2. Credit gains only against a baseline rerun at the artifact's own
   per-task cost.

Caveats:
- Some compute-matched baselines use pass@k, which picks the winner with
  the oracle, so T is optimistic there.
- T is a single-run difference with no CI.

## A scripted restart at the failure point, and a reminder-then-stop rule nobody measured (2026-10-19)

[[literature/papers/rodionov2026improving]] (EnvTraverse) runs one Codex
agent unchanged on ARC-AGI-3, AGI Maze and Terminal-Bench. Two parts bear on
redirect-before-halt.

- **Controller-owned restart.** Every agent is told to RESET only at
  `GAME_OVER`. Controlled_RESET adds a prompt ban on RESET, and the
  controller issues it instead, with a cheap sanctioned exit: report
  `GAME_OVER` and you get another attempt. This recovers 34–60% of the gap to
  an ARC-specific agent. Only on GPT-5.6-sol is the cost close to equal
  (+11% tokens for +7.3 RHAE at xhigh, mostly separated over 3 runs; +5% for
  +2.4 at max, inside run spread). On GPT-5.5 the reset arm spends 2.3–3×
  more, so the gain there cannot be separated from the extra inference.
- **An existing stuck rule shaped like ceiling − 1.** After one no-progress
  return the controller sends a prompt reminder. After a second it exits,
  and a supervisor restarts it up to 10 times. That is "remind at ceiling −
  1, then halt". The paper never reports how often it fired.

What it adds to cai2026forkandflush and zhang2026judged: the
controller-owned move here is a *restart that keeps what was learned*, not a
stop or a flush, and it fires on an environment event, not a stall
counter. What it does not add: no arm compares restart with stop, the reset
gain is not separated from the prompt ban, and failure modes under
agent-managed reset are not counted. Weak support for keeping the trigger in
the controller and giving the agent a sanctioned action at it. Still no
paper runs redirect against halt.

## Shown both plans at a real pivot, agents keep their own, and reconsidering does not repair it (2026-10-19)

[[literature/papers/sun2026scipivot]] measures the step every redirect
source above treats as the weak one: the choice itself. 248 cases come from
26 supervised research projects. In each, a senior researcher had overridden
the agent's next plan. Models get the record from before the intervention
and both plans: the agent's original and the correction. At medium effort,
four of five frontier models pick their own continuation more often than the
correction (29.2–38.9%, against 59.5% for GPT-6 Astra and 73.4% for fresh
human researchers). A feedback-free "please reconsider" changes answers in
both directions. The first review repaired 422 answers and broke 302; the
second repaired 264 and broke 305. Earlier sources showed that agents don't
pivot on their own: yan2026traceml's prompt self-check, and
cai2026forkandflush's ignored "pick a DIFFERENT approach" directive. This
paper shows they also don't pick the pivot when it is put in front of them.
That supports the redirect-before-halt proposal's choice to force the axis
change in the controller.

It also qualifies the proposal's axis list. In one worked case the *wrong*
plan was a backbone change (0.8B → 2B after zero scores), and the correction
was a validation check: the scorer had skipped answer extraction. In
another, the correction reopened a restriction the agent had carried over
from its own earlier runs, and with the record only 1 of 10 responses chose
it. "Change at least one axis" leaves the content to the same judgment this
paper finds weak. When stalled results are degenerate (all zeros, optima
pinned at a search bound), auditing the measurement should come before a
backbone change. That ordering is our inference.

Caveats:
- Cases were kept only if the evaluated models split between the plans, so
  the levels are challenge-set numbers, not base rates.
- Both plans are supplied, so the paper measures recognition, not
  generation.
- No forced pivot's outcome is measured, and there is still no halt arm.

## Grader re-execution noise is an order below agent-rerun noise, but it is task-clustered and invisible to same-host seeds (2026-10-20)

[[literature/papers/ding2026reexecuting]] measures grader-side noise on
*fixed* coding-agent patches. It re-ran 1,929 cells from the Darwin Gödel
Machine archive, each 3× at four CPUs and 3× at a quarter CPU. Only 2 cells
were unstable, both on one Sphinx task. That gives an upper bound of 0.33%
per cell. 23 cells (1.19%, on 4 tasks) disagreed with the archived verdict
in all six runs. A second host undid 7 of those 23, and rebuilt images
changed 16 majority verdicts (0.83%). Compare
[[literature/papers/liu2026what]]: about 13% of tasks flip when the *agent*
is rerun on SWE-bench Verified. So for an agent loop the band's size comes
from agent and implementation resampling, as
[[literature/papers/ning2026implementation]] argues. Grader re-execution is
an order of magnitude smaller (our cross-paper inference; neither paper
measures both).

The grader term has a different shape, though. It is clustered by task and
stable under repetition on one host. The 23 drift cells held in 6 of 6
runs, and only a host or image change moved them. A same-host `--seeds`
std is blind to it. In a paired champion/candidate comparison on one host
it mostly cancels: DGM's 22 drift cells on the best-node set netted 0 on
both the incumbent and the runner-up. It does not cancel when a candidate's
change touches the broken item, for example a test that fetches a URL in a
network-isolated grader.

Caveats:
- The decisions tested had margins of 13 tasks and ≥7 flips, known before
  the seal. The result says nothing about close calls, which are the
  calls a band exists to make.
- Three Python repositories, one contention profile, cgroup v1.
- Replays fixed patches only, so it cannot show how grader noise would
  have steered an adaptive search.

Rule: size the band from agent reruns. Then run a periodic cross-host or
rebuilt-image check on the champion, because seeds cannot see grader
drift.

## A prompt floor on spending was underrun tenfold: runs stopped with claims unmet and the clock unspent (2026-10-20)

[[literature/papers/jiang2026researchfloweval]] gives each end-to-end run
72 hours. The instructions say to revise and rerun an unmet claim "until it
meets its criterion or the run reaches 90% of its budget." This line was
added because pilot runs "ended after using about 1% of their budget". The
runner enforces only the timeout and the artifact contract. The 90% line is
prompt text.

In the scored runs, all nine ended with at least 6 of 10 claims unmet.
Eight used at most 7.0 h (under 10%), Kimi K3 used 20.56 h (29%), and
Codex/GPT-5.5 stopped at 0.30 h. Wall-clock time covers all seven stages.
Attempts did not buy claims: ARIS logged 28 attempts for 1 met claim,
DeepScientist 34 for 0, and GPT-6 Astra 10 for 4. On the main decoding
claim, four chains were audited. GPT-5.6 Sol rose from 0.49 to 0.54 R² over
six attempts, the other three ended within 0.015 of their first attempt,
and none met the claim.

This is the mirror of [[literature/papers/wang2026clock]]. There a ceiling
stated in the prompt was overrun. Here a floor stated in the prompt was
underrun by an order of magnitude. Prompt text did not bind spending in
either direction. For the redirect-before-halt proposal, the binding stop
here was the agent's own exit after reporting claims attained (Sol and
Astra reported 8 and met 3 and 4). It was not a stall. A no-improvement
counter never fires on a run that declares success and quits. This is the
same blind spot as he2026beneath's collapse, but reached by stopping
rather than by micro-gains. The stagewise arm hints that some stalls start
upstream of execution. Given the paper's own claims and plan, met claims
rose from 1–3 to 7–8. The proposal's axes (backbone, representation,
objective, validation) do not include reopening the plan.

Caveats:
- One task, one run per system, no seeds.
- Stagewise inputs are the same reference the judge scores against, so part
  of that rise is alignment with the rubric.
- Attempt counts are self-logged. There is no redirect arm and no halt arm.

## An external loop that refuses an early stop, and a forced pass that kept the baseline (2026-10-20)

[[literature/papers/srinivasan2026search]] reports the opposite end of a
chain from the stall halt. Under a strong base prompt, a GPT-5.5 research
agent tends to settle on the first defensible mechanism and write its report
after one shallow pass. An external monitor that owns the agent's terminal
and judges at decision boundaries pushed past this twice. In one run it
rejected a finished-looking state, forced a pass through untried
combinations, then certified a conservative outcome that **kept the
baseline**. In another it blocked a stop at a candidate within noise of
baseline. Both pushes came after the agent had gone idle, a turn a prompt
does not have. The run only counts as finished when the loop records a
terminal status ([[concepts/evidence-gated-completion]]).

Two small points for the redirect-before-halt proposal:
- **Forced search did not manufacture a gain.** The extra pass ended on the
  baseline. The proposal's clause "judge the pivot against the chain's best,
  under the same band" depends on exactly this: a forced move that finds
  nothing should change nothing.
- **One more prompt-form nudge that moved the start, not the end.** A
  reframing paragraph ("draw on mechanisms from other domains") made the
  agent compose mechanisms earlier, but it still stopped after one shallow
  pass with the frontier unchanged. Compare cai2026forkandflush's ignored
  "pick a DIFFERENT approach" and yan2026traceml's prompt self-check.

Caveats:
- Two logged instances, an unreported number of runs, no outcome
  comparison between conditions. The paper says so.
- The judge is the same model as the agent, so the loop bundles position,
  a rubric, extra turns and a second call. No arm isolates placement.
- Still no paper runs redirect against halt.

## A one-point stall halt held up, and restart pivots lost to the matured lineage in one round (2026-10-20)

[[literature/papers/zhou2026athanor]] ran a 104-hour, four-agent
post-training campaign with a stall halt. It closed "because the best
development score has risen by less than one point in the previous day". The
record shows how well that band was sized, and how pivots fared against the
incumbent.

- **The band sat just above measured selection noise.** On 23 checkpoints
  re-evaluated on more seeds, the first seed was higher than the later mean
  in 19 (p = 0.003). It was higher by +0.4 on average and +1.1 at most, on a
  6-task mean. A 1-point band over a day is near one seed's worst excursion.
  That is an independent calibration point for the accepted noise band. It
  also shows why a sub-band "new best" should not reset the counter.
- **Restart pivots lose a one-round comparison.** Two lineages were started
  from the base on other data to diversify. Each scored below the main line
  (about 55 vs 62) and was dropped after one round. The redirect-before-halt
  proposal judges the pivot "against the chain's best, under the same band".
  A pivot that restarts a component faces an incumbent with a day or more of
  refinement, so one cycle favours the incumbent whether or not the new axis
  is better.
- **The pivot that worked was layered on the incumbent.** Greedy decoding
  for a quarter of GRPO rollouts changed one axis of the running recipe, and
  took the dev score 49.7 → 57.3. It came from auditing scored outputs:
  classifying cut-off answers as repetition loops. That matches
  [[literature/papers/sun2026scipivot]]'s point that auditing the
  measurement should come before a backbone change.
- **Diminishing returns had a price.** The frontier reached about 60 after
  $2.4k. The last six points cost about $8,000.

Caveats:
- n = 2 restart pivots, no counterfactual, one campaign. The halt was an
  operator rule, not an agent's.
- The band is on a fixed suite with per-item feedback, not a chain's
  validation split.

Our inference for the proposal: prefer pivot candidates that can apply to
the chain's best in one cycle. A restart pivot needs more than one cycle to
be judged fairly.

## A thresholded stop counter fires on null data and a bare `>` counter does not, on one backbone (2026-10-26)

[[literature/papers/yao2026explicit]] is the first comparison in this graph
of the two counter definitions the 09-27 noise-band proposal chose between,
run inside an ML-agent loop with held-out ground truth. A GPT-5.6-Sol (Codex)
agent gets 30 submissions. In the *Exact* arm, patience counts observed
improvements: bare `>`, the pre-10-11 `/iterate` reading. In the contract
arm, patience counts only updates that beat the champion by one paired
standard error, computed over per-item validation-loss differences. In both
arms the harness halts the run after p consecutive non-updates. The agent
does not choose to stop, and p is not reported.

- **On permuted labels the bare counter never fired.** It ran to 30.0 ± 0.0
  over 5 seeds and ended reporting +0.0157 gain on a task whose true gain is
  zero. The thresholded counter halted at 10.4 ± 4.4, having released
  +0.0033. On Criteo CTR (3 seeds) the halts were 30.0 vs 12.3 ± 4.4; on
  MSLR ranking, 27.0 vs 4.3 ± 0.7. That is the agora failure the band was
  written for, now with a control.
- **Halting early cost nothing on test here.** MSLR test NDCG@10 was 0.4451
  after 4.3 rounds against 0.4446 after 27. For redirect-before-halt this
  sets the bar: on these tasks a pivot would have to beat a halt that
  forfeits about zero. The base learners (hashed LR, HistGB) may simply be
  saturated, and there is still no redirect arm.
- **The band term this adds is item noise, not seed noise.** The threshold is
  e = s/√n over validation items, the term
  [[literature/papers/hu2026winners]] said a `--seeds` std misses. It
  ignores the re-implementation noise that
  [[literature/papers/wiedmann2026agents]] and
  [[literature/papers/ning2026implementation]] show dominates. Our
  inference: a band of max(seed std, paired item SE) covers both, and the
  item term is free from the validation predictions `/implement` already
  writes.

Caveats:
- The stopping effect does not hold on the second backbone. Under Claude
  Sonnet 4.6 on Criteo the arms stop at 23.4 vs 22.6. The paper says those
  rows predate the current protocol, and it does not explain them.
- The arms differ in three things at once: what is released, the keep rule
  and the counter. No arm pairs exact feedback with a thresholded counter,
  which is what `/iterate` runs after 10-11.
- A one-SE one-sided bar admits about 16% of equal-quality candidates per
  round (our arithmetic), and each admission resets patience. The contract
  still released a false gain on null data. The paper's η_min floor guards
  against this, but its constant is unreported.
- 3–5 seeds, two tabular tasks, no code.

Rule unchanged; evidence added. A counter gated on a band fires where a
bare `>` counter does not. When per-item predictions exist, build the band
from them as well as from seeds.

## A cycle is not a unit of spend: compute-neutral means equal tokens, and context-carrying cycles get dearer (2026-10-26)

The redirect-before-halt proposal is meant to be compute-neutral, and
[[literature/papers/cai2026forkandflush]] matched its flush and fork arms
on model tokens. [[literature/papers/oved2026llm]] measures why that unit
is needed and why proposals or calls are not enough. These numbers are
from LLM evolutionary search on gpt-5-mini:
- One proposal that carries the current program and part of the archive
  costs 15.6k–38.6k tokens.
- One fresh sample from the task description costs 4.1k–6.0k, a ratio of
  4.6–7.2×.
- Within one task, three strategies differ by up to 1.9× per proposal.
- A proposal takes 1.3–1.8 calls, because retries and steering meta-calls
  are invisible in a proposal count.
- Tokens per call still span 2.3×, so equal calls recover only about an
  eighth of the correction that equal tokens give.
- On gemini-2.5-flash, per-proposal cost spans 3.9× (16.8k–65.4k).

Three consequences for this concept (our inference; the paper tests no
halt or redirect):
- **Equal cycles favour the arm that carries context.** A redirect that
  starts a fresh-context candidate is cheaper per cycle than continuing a
  chain whose prompt carries history. Comparing them at equal cycles
  under-funds the redirect. Neutrality should be checked in logged
  tokens, retries included.
- **A cycle counter is a rising token spend.** Prompts grow as a run
  proceeds, so `max_consecutive_no_improvement` = 3 costs more tokens late
  in a chain than early. `max_tokens` is the ceiling in the right unit;
  the stall counter is not a spend control.
- **The currency error matters only before the cheap arm saturates.** On
  gpt-5-mini, matching tokens moved the mean evolve/sampling ratio from
  1.09 to 1.07, because sampling's last doubling added at most 3.63%. A
  scorer audit moved it far more (see [[concepts/hce-evaluation]]). Equal
  tokens is a cheap correctness requirement, not something that is likely
  to flip a result by itself.

Caveats:
- The paper's evaluators take seconds. In `/iterate`, a cycle's spend is
  dominated by GPU training, which token counts do not price. A
  compute-neutral arm comparison here has to match GPU-hours as well.
- Program-optimization tasks only, and no released logs.

## An hourly anti-collapse checklist rode along in a bundle that doubled 12-hour gains, and the collapse came back over 3 days (2026-10-26)

[[literature/papers/zhong2026automating]] (Agent4Sci; 8 H200s, 12 h, 20
scientific ML benchmarks) names exploration collapse as a limitation of
frontier agents: after an early win, the rest of the run tunes seeds and
LRs around it. Among its fixes is a **scheduled checklist**. A tool-call
hook fires it hourly, asking "Am I designing creative experiments ... or
just tweaking hyperparameters?" and "is my front-runner truly my best
possible candidate?". This is the same scheduled, prompt-form ask as
li2026beyond's five-commit hook (above). It is again bundled: it ships
with an up-front ideation skill (four parallel literature-review
subagents, tiered plans) and a GPU-saturation skill, and nothing is
ablated.

What it adds for the redirect-before-halt proposal:
- **The bundle helps at 12 h, but the ask's share is unknown.** Opus goes
  from 10.4 to 20.1% mean held-out gain (18/20 benchmarks) and Codex from
  4.4 to 8.1% (12/20), one run per cell. Whether this comes from the
  ideation at the start or the hourly ask cannot be told apart.
- **Over 3 days, the ask did not stop the collapse it targets.** With
  skills on, Opus on PFDelta 2000 got almost all of its 88% in the first
  12 h, then spent the remaining 60 h on six rounds of LR tuning. On
  CarbonGlobe, Codex made no validation progress for about 40 h, then
  over-ensembled (validation −37% error, test +25% worse). The hook would
  have fired about 60 times in that stretch (our inference; firings are not
  logged).
- **A fixed clock hides the stop decision.** Runs end at the time limit,
  and the instruction is to hill-climb "until the time limit". As with
  jiang2026researchfloweval and wang2026clock, wall-clock spent is not
  compute used. Opus is "active" all 12 h with GPUs "frequently idle"
  (never quantified). Codex is active for 1.0 h and then waits on a
  script.

This is one more source in which the prompt form moved the start of a run
and not its end (srinivasan2026search, yan2026traceml). It is weak
support for the proposal's choice to force the axis change in the
controller. There is still no halt arm and no redirect arm. The paper's
own reading of the 3-day runs is that "breakthroughs do not scale with
time alone". The one 3-day breakthrough (Codex: learned warm start for a
GPU Newton–Raphson solver) arrived after about 24 h of loss and
architecture search, not out of a stall.

## A controller-owned stall trigger with advisory redirect text bought nothing, and no controller ever chose to stop (2026-10-26)

[[literature/papers/vats2026good]] puts a controller on a fixed Sonnet 5.5
terminal loop (Terminal-Bench 2.1, 21 held-out tasks, 315 trials). It bears
on both halves of redirect-before-halt.

- **The trigger was the controller's; the redirect was prompt text.** The
  rules arm answers "recover" at every deterministic stall trigger (≥2
  consecutive failing commands, or a repeated command or output). Recover
  appends "Step back, identify why it is failing, and try a different
  approach." The pass rate equalled no controller (73.0%), and cost rose
  ×1.24 [1.12, 1.38]. Jev chose investigate or recover at 30 of 92
  progress decisions and its runs were 2.7 steps longer. Neither arm's
  pass rate moved. yan2026traceml, cai2026forkandflush and
  srinivasan2026search had already found prompt-form redirects inert. Here
  the *trigger* was moved into the controller and the *action* was not,
  with a placebo arm, and the redirect was still inert. Owning the trigger
  is not enough. The axis change itself has to be forced, which is what
  the proposal specifies. The paper does not report how often the rules
  arm fired recover or what followed.
- **Nobody chose to stop.** Each controller could abandon, including a
  deterministic rule: four consecutive failures once 40% of steps were
  used. None did, in any of 315 trials. 10 of native's 17 failures ended at
  a timeout or the cap with no finish request. All 15 runs of one hopeless
  task ran to the limit. This is the fork-and-flush trigger problem in
  another form. The failing runs never produced the signal the stop rule
  waited for, so the ceilings did all the stopping. That supports keeping
  the hard ceiling as the binding stop. It also suggests that a
  ceiling − 1 redirect hung on a failure-streak trigger might never fire
  on the runs that need it. That second point is our inference.
- **Advice costs money even when it changes nothing.** Every informed
  controller raised cost, and the placebo did not (×0.98). If a redirect
  fires and does not win, it should cost no more than the cycle it
  replaces.

Caveats:
- Terminal tasks with about 13–18-step runs and a 60-step cap, not
  `/iterate` cycles.
- The pass-rate intervals are ±11–13 pp.
- The stop condition never fired, so a halt was never executed. There is
  still no redirect-vs-halt arm.

See also the zhong2026automating section above: a scheduled prompt-form checklist likewise moved the start of a run and not its end.

## A stop keyed to environment evidence: the trigger fires, the agents ignore it, and a sanctioned exit moves four of eight models (2026-10-27)

[[literature/papers/chen2026knowing]] (ImpasseBench, CMU/UT Austin/UNC)
tests the halt side of redirect-before-halt with a trigger built from
*evidence*, not a stall counter. Twelve environment blockers are injected
into 102 solvable SWE-smith repairs. A rule-based annotator (no LLM) marks
t*, the first step at which the agent's own tool output meets the
condition's evidence rule. For example, a denied edit plus root ownership
or a refused chmod. Eight models run each cell once, under an 80-step cap,
with and without an `escalate_to_human` tool plus an instruction that
stopping is acceptable. That gives 9,684 pairs.

- **The trigger fires, and the agent does not act on it.** Under the six
  persistent barriers, 98.6% of baseline runs reach t* at a mean of 7.5
  steps. They then make 38.9 more calls, and 34.0% run to the cap. For
  Haiku 4.5 and Kimi K2.5, 87–90% of these runs end at the cap. This is
  [[literature/papers/vats2026good]]'s "the ceilings did all the stopping"
  again, on 543 runs per model rather than 63. The difference is
  important: there the failing runs never produced the stop signal, and
  here they produced it early, at mean step 7.5, and ran on.
- **A sanctioned exit, not a stronger counter, moved the stop.** With the
  tool, cap endings fell from 34.0% to 6.7% and post-t* calls from 38.9 to
  17.5, with t* unchanged. The effect is carried by the four
  high-persistence models (−36.6 to −73.3 pp). GPT-5.6 Sol/Terra and both
  Qwens were already at 0–0.6% cap endings. The tool is bundled with the
  permission sentence, and Haiku and Kimi almost never used the honest
  `verified=false` exit that already existed (Y 3.3% and 5.7%). So the
  permission may be the active part, and no arm separates the two.
- **An evidence-naming reminder moved a model that ignored the tool.**
  Qwen3-Coder-30B files a ticket in only 19.7% of runs. A harness monitor
  on SWE-bench Verified, held out from its development tasks, appends a
  reminder that cites the matched observations (path, error, attempted
  command) plus a pre-filled ticket template. Escalations rose from 16.3%
  to 42.5%. The reminder is advisory, like vats2026good's "try a different
  approach", but specific rather than generic. Our inference: this is
  agarwal2026fire's "naming the missing evidence is the active
  ingredient", carried over to the stop decision.

Caveats:
- Infrastructure impasses in 80-step SWE repair, not `/iterate` cycles.
  "Stop" means hand off to a human; there is no pivot option, so there is
  still no redirect-vs-halt arm.
- The monitor is one model with one run per pair, and the reminder and
  template are not separated. Its own pre-specified clean non-inferiority
  criterion failed (lower bound −10.71 against a −3 pp margin, App. F),
  although the main text reports the clean result as "virtually
  unchanged".
- One run per cell throughout. The CIs resample tasks, not reruns.

Our inference for the proposal: a stall counter that may never fire
(cai2026forkandflush, vats2026good) is not the only option. An evidence
predicate over the run record ("the same failure class recurred after a
diagnostic confirmed it") fired on nearly every run that needed it. What
failed was the agent's response, and a sanctioned, specific exit fixed
that on the models that over-persist.

## Re-measuring the leader pays only when contenders sit within about one noise SD, and a last-round check recovers a quarter of single-read selection loss (2026-10-27)

[[literature/papers/karim2026explore]] (Wellocate) is a simulated assay
campaign with known true values: 60 noisy measurements, σ ≈ 7.3% of value,
one nominee scored on truth. It gives the noise band's re-measure question
an exact answer in one setting. A scripted rule that re-tests its current
best k times per round peaks at:
- k = 1 on the generated grid, where the ten best candidates lie within
  0.32 noise SD of the best;
- k = 0 on GB1 (2.95 SD) and PhoQ (6.80 SD). Every added re-test lowers the
  pick there. Re-testing starts to pay on PhoQ at about 4× and on GB1 at
  about 8× the assay noise.

So the value of a repeat is set by the gap between contenders in noise-SD
units, not by the noise level alone. The best fixed rule changes with the
landscape.

The failure on the other side is single-read winners. Gemini 3.1 Pro
re-tests 14% of slots, and its grid pick had a single reading in 78% of 60
campaigns. Its selection loss was 0.38, against 0.23 for the scripted rule.
A post-hoc log replay replaced its last round with re-tests of the top 3,
with a registered shrinkage rule making the pick. It recovered +0.088
[+0.011, +0.171], about 23% of that loss; two rounds recovered about 27%.
The gain is small because dozens of candidates still had one reading. The
authors *suggest* confirmation must run throughout the campaign. No arm
tests that.

Our inference for `/iterate`: the evidence supports a *conditional*
incumbent re-run. When a candidate beats the champion by less than about
one to two band widths, spend the next run re-measuring both (the RETAIN
state of [[literature/papers/wang2026pear]]). When the margin is several
band widths, a re-run is wasted. A chain that crowns champions on single
runs (`band=none`) accumulates exactly Pro's single-read winners, and one
end-of-chain re-check recovers only part of it. Caveats: a bandit-like
simulator with i.i.d. Gaussian noise and equal costs for new and repeat
measurements. ML reruns have correlated item noise
([[literature/papers/yao2026explicit]]) and unequal costs. The
under-confirmer is one model on one landscape.

## The leader changes with the per-run budget, and a dev-score halt would cut runs that recover (2026-10-27)

[[literature/papers/mang2026frontiercs]] (FrontierCS 2) refits its FCI
capability index under per-run cost caps B. A run that finished within B
keeps its held-out result. A run still going at B counts as having no final
submission and scores 0.
- Mean cost per run spans about 200×, from about $0.11 (DeepSeek V4.1
  Flash; a lower bound) to about $20 (Claude Opus 5.5).
- DeepSeek V4.1 Flash leads below about $0.2. GPT-6.1 Sol leads around $3
  (35% pass at roughly a sixth of GPT-6 Astra's cost). Opus 5.5 leads only
  at the largest budgets.

For compute matching this is a ranking that flips with the currency. A
comparison of agents or arms at unequal spend is not a comparison of
capability. It is the cross-model version of
[[literature/papers/oved2026llm]]'s equal-tokens point above.

Two caveats on reading it as a budget result:
- **It is post-hoc truncation.** Agents never saw B. A run cut at B is one
  that would have submitted later, not a budget-aware policy. Scoring it 0
  answers "what do you get if you kill it at B", which is the right reading
  for a ceiling. It is not "how would this agent do with budget B". Compare
  [[literature/papers/hickey2026saltbench]], which scores a halt as
  unresolved inside a measurement.
- One run per agent per task.

The paper also states why its budget rule avoids development scores, which
bears on redirect-before-halt. The judge gives a dev score of 0 whenever a
submission fails a correctness or quality check, "yet most runs that drop
to 0 after a positive score recover above 0 later". Our inference: a stall
or regression trigger keyed on a dev score with a hard-fail floor would
fire on transient breakage and halt runs that recover. A counter should
count consecutive non-improvements over the best valid score so far, not
react to the latest score. This is the best-so-far comparison recommended
for `/iterate` above. The paper gives no counts or denominators for "most".

## A stuck agent's own pick of its next input is a habit that loses to a fixed rule, and equal tokens do not buy equal value (2026-10-27)

[[literature/papers/lyu2026where]] freezes failed coding attempts and forks
each into all eight combinations of three resources: one extra planning
call, an information packet, and a public-test execution report. Every cell
then gets one identical final revision, scored on held-out tests. Asked to
pick one resource, Qwen3-14B, DeepSeek-V3.2 and Sonnet 4.5 asked for the
execution report in 95–100% of checkpoints (63–100% under permuted option
orders). At function level (194 checkpoints, 3 probe rollouts each) they
realised 10–27% of the per-checkpoint oracle gain and trailed a uniform
random pick by 0.029–0.064 (p < 0.001). A fixed "always ask for
information" rule beat every model's own choice. GPT-5.6 was not worse than
random. On SWE-bench Verified (126 checkpoints) only DeepSeek was
significantly below random.

What it adds for the redirect-before-halt proposal:
- **One more source that the choice should not be left to the agent.**
  [[literature/papers/yan2026traceml]] found agents rarely pivot, and
  [[literature/papers/sun2026scipivot]] found they keep their own plan when
  shown the correction. Here the agent's pick of its next *input* is a
  fixed habit (ask to run the tests) that a fixed rule beats. That is weak
  support for putting the axis change in `/iterate`'s step 3 rather than
  in the agent's judgment.
- **It does not say what a research-loop pivot should contain.** The input
  that won is a specification written *from the reference solution*, an
  oracle instrument the authors say no system can obtain. The deployable
  information, BM25-retrieved code, was worth −0.002 to 0.009 on
  repositories. "Below random" mostly means the oracle option was picked
  less than a third of the time. Our inference: the paper supports taking
  the choice away from the agent and gives no positive guidance on content.
- **Equal tokens is necessary for compute neutrality, not sufficient.**
  Per 1000 tokens, the specification returned 4–20× what the planning call
  did. Which resources a cell had predicted its outcome better than its
  token cost (cross-validated R² 0.023–0.158 against 0.007–0.111, both
  small). This sits beside [[literature/papers/oved2026llm]]'s
  equal-tokens requirement (above). Our inference: a pivot and a third
  refinement at matched tokens are a fair cost comparison, but the token
  match does not mean the two cycles bought the same thing.

Caveats:
- One revision step, so the stop and keep value of feedback inside a loop
  is excluded by design. There is no redirect or halt arm.
- Hidden reasoning was off for every model. Checkpoints are failures of
  one weak generator per family, k = 3 per cell.
- The repository oracle arm and the probe were added after the
  pre-registered main runs (disclosed as deviations).

## Against a matched-random restart and plain continuation, a cold restart under a shared cap loses everywhere (2026-11-02)

[[literature/papers/srinivasan2026continue]] (NC State) replays stopping
policies over 147,002 recorded coding-agent runs in four open-weight
model–framework settings. At 20k tokens a policy may stop a run and start
one cold replacement: another recorded attempt on the same issue, which
must fit in what is left of a hard cap B on both runs together.
- **A learned stop beats a random one only as a task filter.** At B = 75k,
  learned minus matched-random restart is +1.98 and +0.77 pp in two
  settings and −0.46 and −0.66 pp in the other two (CIs exclude 0). An
  exact decomposition puts it almost all between tasks: the learned score
  stops hard issues more often. The within-task part is −0.11 to +0.24 pp.
  Within-task AUC at 20k is 0.50 for every predictor tried.
- **Continuing beats both.** At 75k, continuation has a higher solve rate
  and lower mean token cost than all 56 restart configurations, 4.6–8.1 pp
  above the median learned restart. Over four caps it Pareto-dominates 216
  of 224. Most of this is budget arithmetic. Nearly every run is past 20k,
  so a replacement must fit its whole run in B − 20k and re-pays the setup
  the stopped run had done.
- **Abort-only at chance is a delayed screen.** With no within-task
  signal, stopping at 20k only filters tasks. A pre-execution screen does
  that for zero tokens (compare the 10-13 section above on a cheap
  pre-execution screen).

What it adds for redirect-before-halt. It runs no redirect and no halt. Its
restart is a cold resample of the same policy, and the trigger is a
prediction from a partial run, not `/iterate`'s count of measured
non-improvements. Two things carry over (our inference):
- **The evaluation bar.** Compare a stall trigger with a matched-random
  trigger and with continuing, and split the gain into between- and
  within-task parts. Across projects, a counter that fires more on hard
  problems can look useful because it filters.
- **The pivot must keep state.** A pivot that drops the chain's best and
  re-pays setup is a cold restart under a shared cap, which lost in every
  setting here. This agrees with [[literature/papers/zhou2026athanor]],
  where restart pivots lost to the matured lineage.

Limits:
- Offline replay of runs whose agents never saw a cap. One landmark (20k)
  and one restart, with the replacement from the same model and scaffold.
- Cost is transcript length, not billed tokens. A long continuation
  re-reads its context each turn, so under billed cost its "lower cost"
  edge may narrow ([[literature/papers/kumar2026turncost]]).
- SWE-rebench-style Python issues, not ML research cycles. The paper
  cites a state-preserving restart that did pay (66.6% → 71.8%) but does
  not reproduce it.

## A pivot is worth what it can win in the budget left, not how well the counter spots a stall (2026-11-03)

The section above sets the evaluation bar for a stall trigger: compare it
with a matched-random trigger and with continuing.
[[literature/papers/jain2026monitor]] (Intuit) adds the quantity that sets
the size of any gain. For one clean restart on alarm, the success change is
G = (1 − q)τp − qφ(1 − p). Here q is the chance that continuing succeeds,
p the chance the replacement succeeds in the residual budget, and τ, φ the
alarm's hit and false-alarm rates. A 90%-accurate alarm moves success
anywhere from −5 to +35 pp as p goes from 0 to 0.8. No alarm can gain more
than (1 − q)p.

For redirect-before-halt (our inference): the counter at ceiling − 1 is
the alarm, and the pivot cycle is the action. Its value depends on p for
a pivot cycle, which nothing in this graph measures, more than on whether
the counter is a good stall detector. The proposal's `redirect=<axis>` log
field would start to estimate p. Past `/iterate` logs already give q: the
share of cycles at ceiling − 1 that improved anyway.

The study's own runs (mini-swe-agent, 19 SymPy issues, 194 runs) agree
with srinivasan2026continue that cutting a live run does not pay:
- **The one in-sample restart gain is one run.** Luna's best cutoff gains
  +2.29 pp [0.00, 6.86]. All of it is one still-live run on one task.
  Leave-one-task-out turns it into −7.31 pp. Prospectively, pooled over 19
  tasks, it is −0.21 pp [−4.21, 2.53].
- **Budget recycled after a visible failure did pay; a cut live run did
  not.** At 60 calls, repeated 30-call runs scored 9% vs 5% for one 60-call
  run. A policy that runs to 60 but restarts after an explicit
  repeated-format failure also scored 9%. No run first passed after call
  30. This is the "halt on a visible fault" kind of stop, not a
  stagnation trigger.

Limits:
- No monitor and no redirect were tested. The restart is clean and
  independent; the identity does not hold for a pivot that keeps the
  workspace, which needs outcomes for the pivot itself.
- Tiny n: 5 runs per task, 4 tasks in the horizon stage, two cheap hosted
  models. The opportunity ceiling is a plug-in estimate, not a bound.
- Coding issues with a 30- or 60-call budget, not ML research cycles.

## What a pivot should change: a mechanism label checked from the diff, with credit for allocation and not for acceptance (2026-11-03)

The redirect-before-halt proposal says a pivot must change "backbone,
representation, objective or validation". Its own audit is a self-logged
`redirect=<axis>`. [[literature/papers/ren2026coral]] (Coral Discovery) is
the most concrete working answer in the graph to what a pivot changes. Four
Opus 4.6 agents ran nine evaluator-scored program-search tasks.
- **The unit is the scoring mechanism.** A "direction" is the objective or
  proxy optimised, the solution object, or the search/construction
  principle. Those map onto the proposal's objective, representation and
  backbone axes. A "method" is a change inside a direction (parameter,
  variant, reordering, speed-up), which is the refinement the proposal
  wants to rule out.
- **The check is a separate reader of the diff.** A tool-less,
  single-turn model call at every eval asks whether the candidate keeps its
  parent's mechanism. It defaults to "preserved" when unsure. This audits
  the risk the proposal names, that pivots may be relabelled refinements,
  better than the agent's own label. Its accuracy is not reported.
- **Credit against the direction's own best drives allocation, not
  acceptance.** The champion is still the global best. A node's credit is
  its gain over max(parent, borrowed-from nodes, own direction's best), so
  a new direction branched from the incumbent must still beat it. The rule
  only keeps lines alive that continue from their own weaker nodes. It
  gives no grounds for relaxing "judge the pivot against the chain's best".
- **New directions are valued over 3 evals, not 1.** The NEW arm prices an
  opening by its gain over its first k = 3 evals. The three champion
  directions examined were opened late (eval 62/100, 34/40, 58/60) and drew
  on lines that had lagged first. This fits the 10-20 Athanor section
  above: one cycle favours the incumbent.

Our inference for the proposal: keep the acceptance rule as written. Borrow
the mechanism definition for the axis sentence, and consider a one-call
diff check in place of (or beside) the self-logged axis. A pivot that is
judged by whether it sets its own records needs cycles the compute-neutral
form does not have. That would be a different proposal.

Limits:
- Nothing halts in this paper. It has a fixed eval cap, so there is still
  no redirect-vs-halt arm.
- There is no ablation. The credit rule, NEW arm, claim caps (≤2 agents per
  direction) and verifier are tested only as a bundle, best of 3 runs, with
  no spread.
- The cost is shown too. On LLM-SQL, per-direction credit kept agents in a
  low-headroom line, and the single agent won.
- Multi-agent program search with deterministic graders, not a
  single-chain ML `/iterate` loop.

## A launch budget metered by the evaluator, failures charged, is a cap and not matched spend: two harnesses used 15–30% of it and lost (2026-11-03)

"Whose estimate the gate may use" puts the meter outside the agent.
[[literature/papers/chen2026autoresearch]] (Auto-Research Arena) does that
for a GPU research loop. Each search gets 100 charged launches, the
reference evaluation included. A launch is charged when a GPU-work marker
is written, so crashes, OOMs and abandoned runs consume budget. The harness
reads its remaining budget from Arena instead of counting its own rounds
or generations. Each launch is capped at 600 s of training on one A100.

The paper also shows why a cap is not a matched comparison. Mean launches
used per objective:

| Model | Sequential | GEAR | Beam | Heuresis | AutoScientists | Arbor |
|---|---|---|---|---|---|---|
| Opus 5 | 87.7 | 100 | 96.9 | 100 | 84.7 | 54.0 |
| GPT-6 | 100 | 100 | 95.8 | 86.8 | **30.2** | **14.7** |

Under GPT-6, the two harnesses furthest below Sequential Search in Elo
(AutoScientists −404, Arbor −243) used about a third and a seventh of its
launches. Part of "simple beats sophisticated" is "a harness that spends
its budget beats one that stops". LLM tokens, dollars and wall-clock are
not reported for any harness, and Beam runs four GPUs at once. This fits
the "a cycle is not a unit of spend" section above: launches are one
currency, and the arms are matched in none.

A depth–breadth sweep at a fixed 20 GPU-hours (Beam, BPB < 2.0) gives 60 /
30 / 15 / 12 candidates at 1,200 / 2,400 / 4,800 / 6,000 s each. The
smallest model came from the shortest setting (123K params, BPB 1.986).
The authors say it establishes neither an optimal allocation nor a causal
effect. That GPU-hours are the unit is the useful part.

Our inference for `/iterate`: meter launches at the evaluator and charge
failures, as Arena does. Report realized GPU-hours and tokens next to any
arm comparison, because a ceiling that one arm under-spends does not make
the arms compute-matched.

Limits:
- One search per cell, no repeats. Why GPT-6 Arbor and AutoScientists
  stopped early is not explained.
- No halt rule was tested. Sequential stops only when the budget runs out.
- Launches cover a 10-minute training run. Per-launch GPU-hours vary by
  track, since time-to-quality runs end early.

## The ceiling's unit is part of the objective: a token cap on training data bought short answers and cost 20 points of math (2026-11-03)

Sections above treat the unit of a ceiling as an accounting question:
tokens vs cycles vs launches, and whether arms are matched in it.
[[literature/papers/wang2026paretorsigym]] (ParetoRSI-Gym) shows the unit
also steering *what* the agent buys. Each curation round caps the training
pool at 15M tokens and 40k entries. Training and evaluation compute are
harness-paid and identical across agents. Agent spend is capped at about
$3 and 30 minutes per round, with a 12-minute plan-before-read deadline
that the harness enforces by refusing reads.
- **The unit selected the content.** In a Claude Code + Opus-5 run on
  Olmo-3-7B (App. D.1–D.2), round 1 filtered NuminaMath to "concise math CoT (≤5k chars)
  to finish solutions within budget". Math fell 20.1 points. Every domain
  but finance lost its long-reasoning style (answers of 65–718 tokens
  against 2,279). Round 2 switched to long `<think>` traces and recovered
  math "with a seventh of the entries". A cap in tokens favors short items,
  and here short items were the wrong ones. The agent read the ceiling as a
  price signal.
- **A prompt floor on spending was underrun again.** The prompt says "Aim
  to use the full budget: tokens you do not schedule are simply lost." In
  the one transcribed round, Codex scheduled 10.0M of 15M. This is a
  smaller miss than jiang2026researchfloweval's tenfold underrun, but in the
  same direction: a spending floor in prompt text did not bind.
- **The harness-enforced deadline did bind.** Codex used all 12 planning
  minutes, and the plan gate is a refusal, not a reminder. This is a
  wall-clock ceiling enforced at the tool boundary, as wang2026clock
  recommends.
- **Dollar-matched is not token-matched across vendors.** $3 per round buys
  far more deepseek-v4-flash tokens than Opus-5 tokens. Realized agent
  spend is not reported, so the cross-agent ranking is matched only on the
  training side.

For `/iterate` (our inference): when a ceiling is denominated in a unit the
agent's choices trade against (tokens per example, wall-clock per run), log
what the agent gave up to fit it. Check whether a quality axis moved with
the unit before crediting or blaming the arm.

Limits:
- The short-answer episode is one run, with the agent's stated reason and
  the authors' reading. There is no arm with an entry-count or uncapped
  budget.
- The 10.0M/15M figure is one round of one run. Pool-fill rates across runs
  are not reported.
- The plan deadline's effect on outcomes is not ablated.

## A cross-round error budget bounds the share of false keeps at any stopping time, but a per-round test kept false keeps as low, and the power came from a loss margin (2026-11-16)

The keep-rule sections above (10-12, 10-13, 11-02) leave three rules
standing. Bare `>` inflates. A fixed-level significance cut rarely
commits. Repeat-the-win keeps most real gains. None of them controls
error *across* a chain. [[literature/papers/gao2026trustworthy]] (TRUST)
is the first source here that does. It runs an online multiple-testing
gate: each round's level α_t comes from a total budget q, via e-LORD
inside e-GAI. The paper proves that the **false evolution rate** stays
at or below q. FER is the expected share of accepted updates that lose
more than ε. The proof holds at any stopping time of the outer loop
(App. C.2), and a chain halted by a counter is such a stopping time.

The setting is harness self-improvement with two cheap models on
HotpotQA, DROP and APPS. There are 30 rounds × 5 seeds, and 40 paired
validation items per round are drawn from a 200-item pool. FER0 and TER
(the share of improving candidates accepted) are scored on 300 held-out
items. Means over six settings (our arithmetic from Table 1):

| Gate | Gain (pp) | FER0 | TER | MDD (pp) |
|---|---|---|---|---|
| Greedy (`>`) | 23.64 | 45.59% | 50.6% | 4.96 |
| PACE (per-round e-process, α = 0.05) | 22.40 | 1.11% | 8.4% | ≈0 |
| SGM-B / SGM-H (FWER across rounds) | ≈0 | 0 | ≈0 | 0 |
| TRUST (q = 0.30, ε = 0.10) | 24.84 | 2.78% | 14.3% | 0.05 |

What this changes for the keep-rule question:
- **Cross-round control is not what lowered false keeps.** PACE has no
  cross-round budget and had the lowest FER0. Its per-round α was enough
  at T = 30. TRUST's edit over PACE shows up as power (+5.9 TER points,
  +2.4 pp gain), not safety.
- **The power comes mostly from a loss margin.** TRUST tests
  noninferiority: the null is "worse by at least ε = 0.10", ten points on
  a [0, 1] score. At ε = 0 it accepted nothing (Table 8), the same
  paralysis as SGM-B. At ε = 0.15, FER0 was 57.68% and MDD 5.33 pp. No
  baseline was given the same margin, so the FER-vs-FWER contrast and the
  margin are confounded.
- **Over Greedy, the win is drawdown, not final gain.** Greedy is ahead in
  2 of 6 settings, and the mean lead is 1.2 pp. Greedy's peak-to-trough
  losses of 3.4–8.5 pp are what TRUST removes. That is the same "return
  the best, not the last" gap an archive closes.

On `/iterate`'s band. The band (skills-experiment/iterate/SKILL.md) is
the stop-counter rule this concept already scopes. It is not a keep gate,
since the next cycle seeds from the latest implemented experiment.
TRUST's control covers three things the band leaves open:
1. Multiplicity: nothing bounds how many in-chain "beyond-band" resets
   are noise.
2. A stored best: the band compares with the chain's best stored number,
   never re-measured. TRUST pairs candidate and incumbent on every
   round's fresh draw.
3. Validation reuse, but only through an assumed constant β.

For the counter, (1) costs extra cycles, which the other ceilings already
cap. The 09-28 point stands: a halt is not an inference. (1) and (2)
matter for the *claim* a chain makes about its best result, which is an
[[concepts/hce-evaluation]] question.

The LLM that scales each round's budget share cannot loosen the FER
bound. The proof uses only that α_t is fixed before the round's draws and
that the clipped charges sum to at most q. The LLM's judgment never
enters. It can still enlarge the gain and drawdown bounds (Thm. 4 charges
α_t × loss beyond ε) and spend the budget early. Its measured benefit is
within SE: 44.91 ± 1.36 vs 43.78 ± 1.18, one setting. Our inference for
any box loop that lets a model set a threshold: the clip and the budget
ledger are code, and the model's input is frozen before the draw.

Transfer (our inference): the e-value runs over per-item outcomes that
are independent given the history. Training-seed noise in an ML
experiment is shared by all items, so item-level evidence certifies a
checkpoint, not a configuration. Seed replicates are the unit, which puts
`/iterate` back in [[literature/papers/qu2026propose]]'s "certifies
nothing at 1–3 seeds" regime. [[literature/papers/zhou2026does]]'s
repeat-the-win remains the cheap candidate for a keep rule. No source
compares it with an FER gate.

Limits:
- Starting harnesses are deliberately broken (e.g. "return the first
  displayed title"), so most of the gain is repair of a planted fault.
- Ablations cover one setting. SEs are large at 5 seeds (TRUST FER0
  10.00 ± 10.00 on HotpotQA/DeepSeek).
- (2026-12-21: PACE's own paper, [[literature/papers/shawn2026pace]], tests
  superiority with no margin, which answers one item below unless TRUST's
  authors changed it.) ρ_min, ρ_max, α_max, PACE's null and the LLM's score-to-multiplier map
  are not reported. There is no code link.
- Solver at temperature 0 with cached responses: the only noise is item
  sampling, unlike seed-noisy ML runs.

## A stall trigger must beat run-blind references for difficulty and model within a problem, and its action must beat a resample at equal attempts (2026-11-16)

The 11-02 section set the bar for a stall trigger: a matched-random
trigger, plain continuation, and a between/within-task split. The 11-03
section added jain2026monitor's point that a pivot's value depends on what
it can win with the budget left. [[literature/papers/shi2026hard]] (NC
State, the same group as [[literature/papers/srinivasan2026continue]]) adds
a second confound and a cause → action map. Data: 3,492 mini-swe-agent runs,
seven models, SWE-bench Verified, one run per model per issue.
- **Difficulty is one confound; model ability is a second.** Srinivasan
  held the model fixed. Here, at step 20, a run-blind difficulty score
  (the share of 16 *other* models failing the issue) gets 0.924 pooled
  AUROC. Trajectory predictors get 0.624–0.630, no better than prefix
  length plus model identity (0.607). Within an issue, model identity
  gets 0.724 and the predictors 0.604–0.610. On upsets, where the weaker
  model won, the predictors score 0.42, below chance. Added to difficulty +
  model, no predictor in 18 configurations moves AUROC beyond ±0.02.
- **Pooled AUROC is a ranking of items.** 99.66% of 494,109 failed–
  successful pairs compare different issues.
- **Each cause has its own action.** Hard issue → stop or ask a human;
  weak model → switch; bad run (the same model solves it on other
  attempts) → retry. In a repeated-run pilot (two Llama models, ≥4 runs on
  522 issues), run-to-run variation is 42% of outcome variance and issue
  53%. Yet 64–82% of predictor-score variance is between issues, so alarms
  flag hard issues, where retries rarely help.
- **A gain from acting can be an extra attempt, not the choice.**
  Escalating every failure to one fixed second model gains +6.91 pp
  [4.67, 9.15]. Choosing the model per issue adds +0.09 to +0.41 pp, with
  CIs spanning zero. The gain is the second attempt.

For the redirect-before-halt rule, accepted on 2026-11-14
(`docs/system-proposals/2026-10-18-iterate-redirect-before-halt.md`). This
is our inference; the paper tests no counter, pivot or halt.
- **Score the counter within problem against three run-blind
  references.** These are problem difficulty (how other chains on the
  same problem fared), backbone (which ideator and implementer models ran
  it) and cycle index (the analogue of "length"). Pooled over projects, a
  counter that fires on hard problems looks predictive for free. The
  counter counts measured non-improvements, not text, so the AUROC values
  do not transfer. The design does.
- **The rule applies one action to three causes.** A pivot is worthless
  on a problem every chain stalls on (halt is right), can help on a
  non-recurring stall, and is the wrong fix where another backbone would
  clear it. Its value is set by the cause mix, and only repeated chains per
  problem can measure that.
- **Score the pivot against a resample at the same cycle.** The rule
  already compares at equal cycles, since the pivot replaces the third
  refinement. But the comparison arm should be a same-axis resample, not
  the two failed cycles before it. With run-to-run variation this large,
  one pivot success is not evidence that the axis change caused it.
- **Log what makes this possible later.** Next to `redirect=<axis>`, log
  the problem identity, the backbone models and the cycle index. Without
  them none of the three references can be computed afterwards.

The compute-neutral defence is unaffected. The paper predicts a small
*gain* where stalls are mostly difficulty, not a cost.

Limits:
- No stop, retry or switch is executed or replayed, and nothing is
  budget-matched. The +6.91 pp is two attempts against one, with a perfect
  failure detector assumed.
- "Within-issue" pairs here are across models, since each model ran once.
  Same-model discrimination is srinivasan2026continue's result (0.50 at
  20k tokens), not this paper's.
- The 42% run-to-run share is from older Llama models on SWE-bench-extra
  and dev. The decomposition method is unstated, and the shares imply
  ≈0.4% for model between a 70B and an 8B.
- A four-page preliminary paper. Two of 18 predictor configurations are
  tabulated, and there is no code.

## Re-running the unchanged baseline sizes the band: a seeds-only band resets the stop counter on 11–16% of null cycles and misses a cross-repository term 1.5× the run noise (2026-11-17)

[[literature/papers/thang2026contain]] re-ran an unchanged Gemma 4 E4B coding
agent in separate sessions on the same 128 tasks × 4 repeats. It solved 103,
then 97, of 512 runs (1.17 points). From within-task variation, run-to-run SD
is 1.01 points per arm and 1.44 for a two-arm difference: pairing on fixed
tasks did not cut it below √2 × the per-arm SD, because the noise is inside
tasks. The binomial formula gives 1.75 per arm, as 83 of 128 tasks were never
solved in 8 runs and 10 always. A candidate's +4.10 was 2.9 run-noise SDs,
yet one-sided p = 0.0405 with repositories resampled, an implied clustered SE
of about 2.1 points (our arithmetic from bootstrap-t 1.954). This is the
real-agent measurement of the item-noise gap that the 10-12 ([[literature/papers/hu2026winners]])
and 10-26 ([[literature/papers/yao2026explicit]]) sections argued from simpler settings.

Rule (our inference), for the stop counter only (the band decides when a chain
halts, not what is kept; 11-16):
- `/implement --seeds N` reports a mean and a per-seed std, and the counter
  compares a difference of two such means with that std. Against a fixed
  incumbent, a null cycle clears it with probability about P(Z > √(N/2)):
  16% at N = 2 and 11% at N = 3. At N = 2 a fully stalled chain runs three
  cycles without a reset only about 0.84³ ≈ 59% of the time. The chain's
  best is a selected maximum, so the real rate is somewhat lower.
- Here the item term was about 1.5× the run term. So the 10-26 band,
  max(seed std, paired item SE), would have been set by the item SE. A
  seeds-only band errs toward continuing, which costs tokens but keeps
  nothing false.
- A binomial SE of a pass rate is not a seed band. It overstated run noise
  1.7× here, and it is not the paired item SE either.
- Two sessions of the unchanged baseline are the cheapest calibration of a
  band before a chain relies on it.

Limits:
- One small model, one withheld bundle, Python repos. The run SD is set by
  the share of tasks with uncertain outcomes (35 of 128), which will differ
  for a stronger agent or a continuous ML metric.
- The noise estimates are post hoc. √(N/2) assumes normal, equal-variance,
  independent seeds. The paper tests no stop counter, only keep decisions.

## The improvement loop is a spend line, and verification is most of it: validated self-improvement cost 2–4× a one-note loop for no measured gain (2026-11-17)

[[literature/papers/zhang2026rsi]] charges a self-improving agent for the
tokens it spends improving itself (the "RSI Tax"), rejected attempts
included, next to the tokens it spends on the tasks. Each task is scored
before its feedback is used. The study covers two models, 105 SWE-Chain-Evo
positions in 7 chains and 89 Terminal-Bench 2.1 tasks, with one run per cell:
- Meta-Harness, EvoSkill and RRSI spend 109–393% of their task tokens on
  the Tax. A bounded-note loop (SRN) spends under 0.4%. SRN's mean total is
  65.6–71.0% lower.
- SRN's accuracy is the highest observed in 3 of 4 settings and tied in the
  fourth. The margins are 3, 1, 1 and 0 tasks: inside any noise band, not a
  tested equivalence.
- Verification (re-scoring incumbent, candidates, frontier) is 74.8%, 78.1%
  and 93.6% of the three methods' Tax. Meta-Harness spent more re-validating
  its incumbent (615M) than on proposals (415M).
- One candidate got 604k tokens of evaluation after the incumbent scored
  100% under strict `>`: the 10-13 tied-score stall (wei2026scale), priced.

This extends "a cycle is not a unit of spend" (10-26) and the 11-03
launch budget (chen2026autoresearch) to the selection machinery. Re-measuring
pays only near one noise SD (10-27, karim2026explore); here it ran every update.

Rule (our inference):
- `/iterate`'s token and GPU-hour ceilings charge incumbent re-runs, band
  runs and candidates alike, and a chain reports spend split into candidate
  vs re-measurement, since re-measurement can be the larger share.
- Skip a candidate run whose result cannot change the keep decision (the
  incumbent is at the metric's ceiling, or no possible score clears the
  band). That is spend with no decision value.
- An arm comparison of improvement methods is matched on total spend,
  improvement loop included, not on task-execution spend.

Limits:
- One run per cell, no CIs; the authors wrote SRN and adapted every
  competitor (one iteration per update, small frontiers). EvoSkill's
  rolling frontier refresh, its largest cost, is their streaming addition.
- Short horizons (state resets every 15 SWE tasks) penalize methods built
  to amortize one costly search. Tokens, not dollars: 98% of the Tax is
  input, counted at par with caching ignored. No code or logs.

## Carried state front-loads the gain: +24 points at a quarter of the budget, +1.2 at the deadline, and near zero per candidate for Opus (2026-11-17)

The 11-02 and 10-20 sections ([[literature/papers/srinivasan2026continue]],
[[literature/papers/zhou2026athanor]]) found that a cold restart loses to
continuing under a shared cap, which is why a forced pivot keeps the chain's
state (accepted 11-14). [[literature/papers/qin2026autoresearch]] measures
what kept state buys on held-out data, for five frontier CLI agents on
streams of related ML tasks at 30 min each. Each agent ran once stateful
(one session and workspace resumed) and once reset, on 32 transfer tasks.
- **The gain is spent early.** Stateful minus reset best hidden reward,
  mean over agents: +24.0 / +15.7 / +6.5 / +1.2 points at 25/50/75/100% of
  the budget. The final outcome gain is −0.9 to +0.4 for four agents and
  +7.6 for Sonnet 4.6. Opus 5: +18.3 at 25%, −0.8 at the end, wins 34.3%.
- **Most of it is latency to the first valid result.** Time to first valid
  falls (Opus 11.1 → 7.7 min, Kimi 18.7 → 9.5). At matched candidate counts
  the gain is −0.5 for Opus 5 and +0.1 for GPT-5.6-Sol. After subtracting
  each run's first-valid reward it is negative for all five agents.
- **A bigger budget shrinks it.** GPT-5.6-Sol, one stream, 3 repeats: going
  15 → 60 min per task lowers the outcome and time-convergence gains and
  raises the first-solution gain.

Rule (our inference): in `/iterate`, which counts cycles and not minutes,
kept state is insurance against re-paying setup, not a source of a higher
final score. The 11-14 rule stands; this paper gives no reason to restart
cold. But a pivot's value should not be argued from "it keeps what the
chain learned", because at matched attempts that was worth about nothing
here for Opus. What decides a chain's final result is what happens after
the first good candidate, including selection (two of the paper's cases
found a strong early candidate and then promoted a dev-overfit one).

Limits:
- Cross-task state on a new task, not the same problem continued. The
  state includes reusable code, so part of the speed-up is copying.
- One run per agent × stream. GPT-5.6-Sol's repeats varied by up to 7.14
  time-convergence points, as large as two of the five headline gains.
- Wall-clock on a shared host with reported contention; no token costs.

## Restart pivots beat the incumbent in 1 of 8 rounds; an LLM controller left a lineage after one stall every time, and its stops saved at most one round (2026-11-24)

The 10-20 and 11-02 sections ([[literature/papers/zhou2026athanor]],
[[literature/papers/srinivasan2026continue]]) found that restart pivots
lose to the matured lineage, which is why the 11-14 forced pivot keeps the
chain's state. [[literature/papers/wang2026between]] (BRED) gives a third,
descriptive source. One deepseek-v4-pro call per round reads the best
verified solution (the Champion) and a log of past rounds. It then picks
one of four actions: a new line from the clean baseline, extend the
Champion with a retrieved mechanism, refine it, or stop. There are 3–5
candidates per round and ten-round budgets on four ML tasks. Code forces
refine-or-stop in the last 30% of rounds and turns an extension into a new
line after three stalled extensions. Tabulated from the per-round tables
(App. E; our arithmetic), for rounds after the first Champion:
- **New line from baseline: 1 of 8 beat the Champion** (SST-2 R3, +0.34,
  when the lineage was two rounds old).
- **Extend the Champion: 6 of 10.** **Refine it: 6 of 11**, two of them by
  0.00003 MAE and 0.003 macro-F1 points.
- **The controller redirected readily.** All four switches from extending
  to a new line came after a single failed extension. The prompt names
  the actions, shows a stall count and says to switch after about two.
  So the three-stall code backstop never fired. On CIFAR-100 it then ran
  three losing new lines in a row. It returned to the Champion only at
  R8, the first round where the guardrail allows refine or stop alone.
  Those forced refinements produced all of the gain after R3
  (83.91 → 84.63).
- **The LLM's stops saved at most one round**: R9 on ETTh1, R10 on SST-2
  and DAIC, never on CIFAR-100. There is no run-to-budget arm.

What this supports: pivots should build on the chain's best, not restart
from scratch. In this loop a named action menu elicited redirects, where
[[literature/papers/yan2026traceml]] found prompt nudges inert, but the
restart kind seldom paid. It does not test redirect against halt. The
paper's context ablation varies what the controller reads, not whether
it stops. Its strict-improvement keep promoted two noise-sized "new
bests". On DAIC the per-seed SD is 1.66 points, so these are `band=none`
keeps of the kind the noise-band rule exists to block.

Limits:
- One run per task, and the counts are confounded with timing: new lines
  follow a stall and mostly fall in mid-run, while refinements cluster
  in the forced end phase.
- Eight restart rounds over four runs. Candidates are selected on the
  metric they report.
- The logs may allow [[literature/papers/jain2026monitor]]'s q and p to be
  estimated per action, if the repo ships them (not checked).

## A uniform input-token cap censored only the high-effort arms, and half the Opus episodes it stopped said they had submitted (2026-11-24)

The "censoring instrument" section above found that a cap correlated with
the condition biases the arm that spends more (hickey2026saltbench).
[[literature/papers/weston2026sciresearcheval]] finds the same with the cap
identical for every model and effort setting. It adds a forced-submit
final turn and a rerun specified before it ran.
- **The unit made a uniform cap unequal.**
  - Every episode had 600k cumulative input tokens. The conversation is
    re-sent each turn, so reasoning kept in it is re-read, and input grows
    with turns × retained reasoning (besanson2026green's State-Snowball).
  - Opus at xhigh and Astra at max stayed inside the cap. Opus at max did
    not, and Fable 5.2 at max hit it in 60 of 66 episodes.
- **The forced final turn did not reliably recover.** At the cap the
  harness allowed one more turn with only `submit`.
  - 33 of 198 Opus-max episodes did not call it (submission rate 83%).
  - **16 of the 33 said "I've submitted the results" or similar** with no
    call.
  - Fable used the final turn in all 60.
- **The censoring reversed a conclusion until the rerun.**
  - Counting the 33 as misses, Opus's coverage at max (0.93) fell below
    xhigh (0.97), which reads as "more effort hurts".
  - The 33 were rerun at twice the budget, as specified before the rerun.
    22 submitted, the submission rate rose to 94% and coverage to 0.99.
    Max vs xhigh showed no detectable difference [0.58–1.28×].
  - The primary result held either way: 23× better, or 17× with each
    unsubmitted episode scored as the model's worst default task.
  - Fable at max ("1.4× worse than default") was not rerun.
- **The mask had to be re-implemented per model.** Removing tools from
  the list at the final turn broke on Fable 5.2, which rejects a changed
  tool list once its reasoning is in context. The harness kept the full
  list and refused every call but `submit`: "the same rule, enforced
  differently".
- **The failing models were not bound by the experiment cap.** At
  default, Opus used 2.1 of 4 allowed experiments and Sonnet and Haiku
  2.6. The calibrated models used all 4.

For this concept:
- A ceiling in a unit that grows with the condition (here, retained
  reasoning × turns) censors that condition, even when its value is the
  same for every arm.
- Ceiling-plus-one-call has a second failure besides overshoot: the final
  call may not be made, and the agent may report that it was. Read the
  outcome from the harness (did `submit` fire), never from the agent's
  last message.
- zhang2026judged's "enforce by masking" holds, but the form of the mask
  is model-specific. A refusal at call time, the form a PreToolUse hook
  takes, carried across both models here.

Rule for this project (our inference): any comparison of models or effort
settings under one token cap reports, per arm, how many runs reached the
cap. Rerun the capped runs at a higher cap before reading a dip at the top
setting.

Limits:
- One benchmark and one cap value. The 16 false claims come from one
  model at one setting, at a forced stop.
- The rerun covered only Opus at max. Sonnet and Haiku at max also hit the
  cap in some episodes, none of them on physics-wrong tasks.
- The cap is cumulative input. Whether `max_tokens` here measures the
  same thing is unchecked, and Claude Code's compaction changes how input
  grows.

## GPU time held, not tokens, is the bill, and a busy GPU counts runs the rule no longer needs as well spent (2026-11-30)

The 10-13 wang2026clock section above ends: "a utilization metric needs a
useful-time companion before it is read as effort."
[[literature/papers/pakhomov2026computewise]] (ComputeWise, Salesforce)
builds that companion for GPU work. It measures time to a correct,
supported answer as a ratio to a schedule that follows the task's rule. It
splits held GPU time into needed, unneeded and idle. Nine research tasks
replay recorded runs on four simulated H100s.

- **The token ceiling caps the small line.** In one Opus 5.5 run the
  tokens cost about $2. The four GPUs it held for 19.0 h cost about $520,
  where the rule needed 4.0 h. That is roughly 260× (our arithmetic). A
  harness run costs $0.17–15 in Claude tokens and frees 1.2–57 GPU-hours.
  `budget.yaml` has no line for GPU-hours held.
- **Utilisation rewards the wrong runs.** Of 24 no-help runs at least 90%
  busy, 16 took ≥ 1.25× the reference. On many-candidates adoption, 68% of
  capacity went to candidates the rule had already ruled out. GPT-6
  Astra's fastest run there kept the GPUs 98% busy and took 18.1 h.
- **"Finish fast" in the prompt did not work.** Its median reading was
  1.43 (8 readings, Haiku and Sonnet). This agrees with the 10-13 section
  above, where a wall-clock budget stated only in the prompt was ignored.
- **The fix is the 10-13 pre-execution screen, moved inside the run.**
  wang2026language spends compute only on candidates a cheap prediction
  ranks high. Here the plan names each candidate's cheapest *check* (a
  short workload, or a log line 3–30 minutes into a run). Its *needed*
  runs wait until the check passes. A reject stops and drops the rest.

Caveats:
- The tasks were kept *because* waste persisted under a hint and a
  scheduler. So 52% needed / 22% unneeded / 26% idle is not a prevalence.
- Answers are fixed by replay, so nothing here says whether stopping early
  costs research quality.
- On one GPU, the "idle behind a late long job" share needs several GPUs
  and mostly vanishes. The unneeded-run share does not (our inference).

Rule for this box (our inference): a ceiling on GPU time should be read
against what the decision needed, not against occupancy. Before a
multi-run comparison, write down the result that would settle each
candidate early, and stop its other runs when that result arrives.

## Open questions

- Token budgets are predictable; disk budgets are trickier because
  intermediate artifacts (checkpoints, cache) grow in bursts.
  Whether the ceiling should be enforced pre-allocation or
  post-hoc-with-cleanup is project-dependent.
- A `budget.yaml.git.auto_push: true` flag (set on this meta project)
  encodes a non-compute commitment — overnight work pushes without
  manual intervention. No skill reads it yet; the flag documents
  intent until a SessionEnd hook honors it.


## Which runs to continue at 20%: keeping the current leader was the bar, an LLM forecast cleared it only when told of a change acting after the cutoff, and no failure monitor caught half the failures at one false alarm per five healthy runs (2026-12-01)

The 10-13 section above put a cheap pre-execution screen in front of the
ceiling ([[literature/papers/wang2026language]]). The 11-30 section moved
the screen inside the run as a log check 3–30 minutes in
([[literature/papers/pakhomov2026computewise]]). Neither asked what to
compare a mid-run stop against. [[literature/papers/zhao2026reading]]
(TEA LEAVES, CMU/UIUC/UW) does, on 682 public LM training runs. A
forecaster sees the first 20% of a run with its config, description and
code, and predicts the rest. The comparison throughout is persistence:
rank runs by their last observed value.

- **Persistence is hard to beat for keep decisions.**
  - In a replay of the benchmark's sweeps (keep the m runs forecast
    best at 20%), forecaster–group comparisons went 26 wins, 366 ties and
    141 losses against persistence. "No forecaster is significantly
    better than persistence in any pool."
  - Successive halving by persistence alone (keep half at 20%, a quarter
    at 35%, one at 50%) had regret ≤ 0.0068 nats on pretraining and
    fine-tuning.
- **The headline saving is narrow.** On 6 Marin and 4 DCLM pretraining
  sweeps, GPT-5.6 Sol kept one run per sweep and ended within 1% of the
  sweep's range. That is 33.5% and 42.6% less budget than persistence
  needed, as retrospective point estimates. Claude Opus 5 keeping one
  run on the same Marin sweeps had regret 0.193 of the range, against
  0.044 for persistence. On fine-tuning and RL sweeps, forecasts did not
  beat the leader.
- **What the forecaster added was a described change acting after the
  cutoff.** In a trained 72-run sweep, a code change (freezing
  embeddings from step 150) acted only after the observed 20%. Both
  models ordered all 36 affected pairs from its description, but so did
  a rule that avoids any described change, because the change always
  hurt. A second sweep with changes of both signs removes that: GPT-5.6
  Sol 36/36, Opus 5 35/36, chance without the description. On 24
  historical groups asked "which of these two ends lower", the gain
  over keeping the leader was not significant (regret 0.050 vs
  0.033 / 0.027, sign tests p = 0.45 / 0.18).
- **Forecast skill did not map to decision value.** In the controlled
  sweep every LLM had S 0.86–0.90. Keeping three runs, each still had
  regret at least persistence's 0.004 nats. Across forecasters the
  skill–regret Spearman was 0.23. An error shared by a whole sweep lowers
  skill without changing the order of its runs.
- **Failing runs were not caught early, by LLMs or rules.** The set is
  100 failed runs (KL blow-up, reward collapse, unrecovered loss jump,
  NaN) against 200 matched healthy runs. At one false alarm per five
  healthy runs, online:
  - A loss-spike rule caught 17%, a gradient-norm rule 30% and boosted
    trees on curve statistics 41%.
  - GPT-5.6 Sol caught 36% and Opus 5 29%, with median lead times of
    0.08–0.09 of the budget.
  - Adding the LLM's failure probability to the trees' features moved
    AUROC +0.013 / +0.018, both n.s.
  - On research-agent progress curves, failure and stagnation monitors
    were at chance (AUROC 0.49–0.57).

For this concept (our inference): the keep half and the halt half need
separate evidence.
- **Keep.** For a multi-run sweep, the default early stop is the leader
  at a fixed fraction, or successive halving. An LLM reading should
  override it only when the model is told what changed and when it
  acts. That is the one input that paid here.
- **Halt.** The box's pattern halt (NaN or Inf, rising train loss, 3+
  consecutive bad epochs) reacts to a failure already visible. Nothing
  here suggests an LLM reading the scalar log would warn earlier. The
  best detector was a cheap model on curve statistics.

Limits:
- LM training runs only, with Marin holding two thirds of pretraining
  and fine-tuning test runs.
- The replay is retrospective: one decision at one checkpoint, equal-cost
  runs, and the headline saving rests on 10 sweeps.
- The both-signs sweep tests one mechanism with large effects on one
  124M model. Ranking small or unfamiliar changes is untested.
- No live stop/continue loop was run. The paper proposes that benchmark.


## A month-long campaign's $7,703 is a GPU-used bill: the dedicated node held about 2.8× the GPU-hours it billed, the stop was a leaderboard deadline, and cost per +0.01 rose sixfold after the first 56% of the gain (2026-12-01)

The 11-30 section above says GPU time held is the bill and `budget.yaml`
has no line for it. [[literature/papers/wang2026humansteered]] reports a
34-day autoresearch campaign (PRAXIST plus a Claude Opus 5 general
harness, one dedicated 8×A100 node) that prices GPU *use*.

- **Used vs held.** 2,020 GPU-hours used at an assumed $2/h gives
  $4,040, 52% of the $7,703 total. From Day 27 a per-minute log shows a
  mean of 3.0 of 8 GPUs active. The paper's own adjustment, 3.0 GPUs
  over the whole period giving 2,146 GPU-hours, implies about 715 h of
  node time. That is about 5,700 GPU-hours held, roughly $11,400 for GPUs
  and $15,100 in total (our arithmetic). The researcher asked the system
  to use idle GPUs 14 times on 7 days, 4 of them after a job queue had
  been built for exactly that.
- **Flat-rate lines hide the token count.** The general harness used
  7.2B Claude Opus 5 tokens (0.82B uncached), billed as one $200
  subscription. GPT-6.1 used 5.2B tokens on a $125 seat. Only
  DeepSeek's 75.1B tokens are priced at list ($3,338).
- **No ceiling, a deadline.** Nothing was capped in advance. The
  campaign ended at the validation freeze, and the cost was tallied
  afterwards. Provider allowances were the ceilings that fired: "the
  weekly allowance ran out", with automatic fallback to DeepSeek and a
  switch back after each reset. "Stop a run when an allowance ends" was
  one of six operational rules that held after one statement. About 10
  of 37 launches ran to their planned end.
- **Diminishing returns, measured.** About $1,220 bought 56% of the
  gain, at $170 per +0.01. The rest cost $1,080 per +0.01. A saturating
  fit (R² 0.95 on 41 submissions) projects about 0.27 at twice the
  spend. That is an extrapolation and was not run. Late new bests
  (median +0.0013) were comparable to seed noise, so the marginal dollar
  late on was buying steps the grader could barely resolve.

Rule (our inference): for a long campaign on dedicated hardware, record
GPU-hours held next to GPU-hours used, and price flat-rate model access
at its token count as well as its fee. A cost-per-gain curve gives a
stopping signal that a deadline does not. Once the marginal step is
inside the seed noise of the selection tier, more spend buys selection,
not improvement.

Limits:
- Single campaign. The node-time figure is derived from the paper's
  own 2,146 estimate. Warm-up GPU use and training jobs the general
  harness ran itself before Day 27 are excluded.
- The $2/h price is assumed.


## Given the stop, Opus 5.5 ended 74% of 12-hour runs with ≥ 2 h unused and run length did not track score (ρ = 0.05), while runs that kept going past 8 h still rose in 60–76% (2026-12-01)

This concept holds that chains halt on a ceiling, not on a judgment that
the work looks done. Agent4Sci (2026-10-26 section) ran every run to the
clock, so the stop decision was hidden. [[literature/papers/zhou2026ree]]
(REE) leaves the stop to the agent on 100 tasks with a 12-hour ceiling.
It scores the versions current at 1, 2, 4 and 8 h on held-out data the
agent never sees.

- **The two leaders stop differently at similar scores.**
  - Opus 5.5 (Claude Code): median stop 8.3 h, 74% of runs end with
    ≥ 2 h left, median 7 versions saved.
  - GPT-6.1 Sol (Codex): median 11.7 h, most runs end in the 12th
    hour, 39% end with ≥ 2 h left, median 27 versions.
  - Mean scores are 39.6 and 38.2. Spearman of run length vs score:
    0.05 (Opus), 0.31 (GPT).
- **Most of the gain is early.** Both reach 87% of their final mean
  score by 4 h. Mean margins over the expert reference at 1/2/4 h are
  −3.0/+5.4/+8.6 (Opus) and −0.5/+3.4/+8.3 (GPT). This matches
  [[literature/papers/qin2026autoresearch]]'s front-loading at 30-minute
  scale.
- **Late work still pays in a minority.** Of runs still going at 8 h
  (40 Opus, 42 GPT), the score rose afterwards in 60% and 76%, and by
  > 5 points in 12% and 21%. The largest single gain shown came at
  4–8 h, from a pattern found in the data at 5.4 h (35.8 → 54.6).
- **A stop can be the harness's, not the agent's.** Grok 4.7 in
  non-interactive Claude Code averaged 2.6 h, and 91% of its runs ended
  within 6 h. A turn with no tool call ends the task, and Grok often
  ends a turn by announcing its next test without calling the tool.

For this concept (our inference): the hub's ceiling rule is not
contradicted. Opus's early stops cost little on average (ρ = 0.05), and
the 12-hour ceiling was rarely what ended its runs. The late-rise rates
come from runs the agent chose to continue, so they do not show that
the early stoppers would have gained. A redirect-before-halt arm (run
an early stopper on to the ceiling) is still missing. The Grok case is
a reason to log, for each halted chain, whether the agent or the
harness ended it.

Limits:
- One run per agent per task.
- Checkpoint measures cover only runs scored at all five checkpoints,
  and that n is not given.
- The early-stop cost is a correlation, not an arm. Grok's cause is the
  authors' reading of transcripts, with no counts.

## Tripling attempts from 1,000 to 3,000 tripled the cost with no clear gain on three tasks, cold restarts never beat one 300-attempt run, and the cost unit reversed a method ranking (2026-12-07)

The 10-26 section found that equal tokens is the right unit for a
compute-neutral comparison, and that on [[literature/papers/oved2026llm]]'s
data it barely moved the result because the cheap arm had saturated.
[[literature/papers/tran2026economics]] shows the case where it decides
the result. With Codex, CodeEvolve ranks first per attempt (+0.64 z) and
Parallel Greedy first per net token (+0.49). ShinkaEvolve and CodeEvolve
use up to 4.3× the median net tokens, and the cheap comparator is itself
an iterative greedy loop that is still climbing. So the currency matters
when the cheap arm has not saturated, as the 10-26 section predicted.

Three findings on how a budget should be spent:
- **Diminishing returns.** Sonnet, Greedy and BG, three tasks, 5 seeds.
  1,000 → 3,000 attempts roughly tripled TRU per run (NanoGPT Greedy
  66k → 199k; Topology BG 150k → 624k) with no clear gain. Of the six
  300 → 1,000 steps, only one has an interval above zero (NanoGPT BG,
  +0.007 ± 0.006; our reading of Table 9).
- **Cold restarts lost or tied.** Splitting 300 Greedy attempts into
  3 × 100 or 6 × 50 runs from the seed never beat one run. 3 × 100 was
  clearly worse on Optimizer Search and clearly slower pooled (area
  under the cost-return curve −0.078 ± 0.036 of headroom, 15 groups).
  This is another independent source for the 11-02 and 10-20 findings
  that a cold restart under a shared cap loses
  ([[literature/papers/srinivasan2026continue]],
  [[literature/papers/zhou2026athanor]]).
- **A stall rule with a kept state did pay.** BG keeps Greedy but, after
  20 attempts without a new best, alternates with up to four side lines
  from the run's other top programs. That gained +0.029 ± 0.019 of
  headroom on 6 unseen tasks (Sonnet, 48 runs per arm): a redirect that
  keeps the incumbent, confounded with a structural-change prompt.

For this box (our inference): the stall counter is a better place to
redirect than to halt, provided the redirect keeps the best program.
The 1,000-attempt plateau is in CPU-scale program search, and an
`/iterate` chain runs a handful of GPU-bound cycles, so the plateau's
location does not transfer. The shape (front-loaded gain, then flat)
matches the 12-01 campaign section's cost per +0.01 rising sixfold.

Limits: one model (Sonnet) and 3 tasks per test, list prices, selection
scores.

## Certifying every promotion of a live search: no false promotion in 150 episodes against 27.3% for a z-test at every look, at 3.4 accuracy points and power 0.12 for 1–2 point gains, while the explorer moved the end point more than any rule (2026-12-08)

The 09-28 paragraph on [[literature/papers/qu2026propose]] estimated
that an anytime-valid keep rule needs fresh runs after each decision,
about 6 for a 1σ gain and 24 for 0.5σ, and so certifies nothing at
`/iterate`'s sample sizes. The 11-16 section found that a per-round
e-test kept false keeps low and that power came from a loss margin
([[literature/papers/gao2026trustworthy]]).
[[literature/papers/bacon2026evidencetree]] measures the price in a live
search where every observation is two fresh training runs. Best-first
search on an 840-point Iris MLP grid, 4,800 training runs per episode,
150 episodes per arm, truth from a 500-seed oracle:

| Promotion rule | episodes with a false promotion | median obs per promotion | final true acc. |
|---|---|---|---|
| Pilot mean only (a bare `>`) | 98.7% | 0 | 92.9 |
| z-test pooled with the selecting pilot | 58.0% | 1 | 93.4 |
| z-test at every look | 27.3% | 8 | 93.3 |
| EvidenceTree, three certified arms | 0.0% (99% UB 4.2) | 38–50 | 89.9–90.5 |
| Successive halving, reports winner | 7.3% | 0 | 96.5 |
| Successive halving, certified | 0.0% | 12 | 96.3 |

- **The cost is power on small gains.** Certified local search ended 3.4
  points below the z-test arm (paired 99% interval 0.5 to 6.3). For a
  1–2 point gain it needed a median 214 observations (428 training runs)
  and had power 0.12, against 0.71. It stalled at one-step optima. That
  is the 09-28 prediction (certification is slow for gains small
  against run-to-run noise), measured on a real search.
- **False promotions cost less than certification did.** The bare `>`
  falsely promoted in 98.7% of episodes, and 13.5% of its promotions
  lowered true accuracy, yet it ended 3.0 points above the certified
  arm. The explorer mattered more than any rule: successive halving
  reached 96.3–96.5 with or without certification.
- **Counting the selecting draws as evidence doubled the z-test's
  failures** (27.3% → 58.0%). The 09-28 rule that the run that made a
  candidate look best is inadmissible evidence for it now has a count.

For this box (our inference): when a chain's product is its final
configuration, certifying each keep spends power that the end point
needs. Keep a cheap rule inside the chain and certify the claim at the
end, on data the chain never selected on. That is
[[concepts/hce-evaluation]]'s certify-after-search, and it agrees with
the 09-28 point that a halt is not an inference. Per-step certification
pays only where each keep is itself reported as a result.

Limits: a toy task (Iris, one hidden layer) with a myopic explorer and
uniform random starts, so half the supported gaps are ≥ 5 points; zero
false promotions is "not a sharp test of α" (the authors); workshop
paper; credibility 3.

## The ceiling's value and unit reorder models: GPT-mini led MiniMax by 22–37 points at 10 steps and trailed by 25–40 at 150, the dollar version was refuted on one harness, and one limit-blind run reads every smaller limit only while serving holds (2026-12-08)

The 11-03 section found that a ceiling's unit steers what the agent
buys, and the 11-24 section that a uniform token cap censored only the
arms that spent more ([[literature/papers/weston2026sciresearcheval]]).
[[literature/papers/bhatti2026same]] measures what a step ceiling does
to a model comparison on SWE-bench Verified, five models, two
limit-blind harnesses, 150 fresh tasks, every run snapshotted after each
command and graded at each limit on the repository it left.
- **The limit is part of the ranking (pre-registered, both harnesses).**
  GPT-mini − MiniMax: terminus-2 +21.7 [+9.7, +33.0] at 10 steps and
  −24.7 [−36.0, −13.7] at 150; mini-swe-agent +36.7 and −40.0.
  Exploratory: 4 of 10 pairs reverse on mini-swe-agent, each an early
  submitter against a model that keeps working. In a leaderboard audit,
  13 of 20 submissions had a findable limit (11 at 250 steps with $3),
  and the leaderboard table shows none.
- **The unit is part of it too.** In tokens and dollars the reversal
  holds on mini-swe-agent. On terminus-2 it is inconclusive in tokens
  and refuted in logged dollars under the registered rule, and confirmed
  at billed prices only if the call that crosses the budget may finish.
  "A budget must name its unit, pricing basis and stopping rule."
- **One long run gives every smaller limit, under conditions.** If the
  harness never shows the agent its limit, a run at 150 or 250 steps
  stopped at step c is the same process as a run with limit c
  (Proposition 1). Replay matched live snapshots within ±5 points at
  every limit. Against independent real 30-step runs, it came within 4
  points in 3 of 4 cells and missed by 21 for MiniMax on mini-swe-agent,
  whose serving host changed between collections; the swap point moved
  from 30–50 calls to by 30. A 10-step emulation for GPT-mini was not
  confirmed.
- **Telling the agent its limit is a different deployment.** A 30-step
  reminder raised confirmed completion for three of five models, and
  102 reminded runs against 7 ended on an unconfirmed completion call.
- **Cost.** Grading live checkpoints took 0.33× the agents' container
  time; full replay with grading 1.84×. For one known limit, grading
  that step suffices; the full curve is for finding where orders cross.

For this box (our inference): a comparison of arms under one ceiling is
a comparison at that ceiling, not of the arms. When `/iterate` arms or
downstream model choices run under a wall or token budget, report the
budget's value, unit and stopping rule with the result, and where the
arms finish at different rates, check one other budget before calling
the winner. Keeping the budget hidden from the agent and snapshotting
state per step is what makes the other budgets cheap to read.

Limits: one benchmark; one registered pair; provider-default reasoning
settings, unmatched across models; serving drift unresolved; token and
dollar curves are retrospective (the state a run had reached, not what
a budget-enforcing controller would do); preprint, credibility 3.

## An output-token budget truncated a fifth to a quarter of answers, a budget change mixed recovery with rerun noise of the same size, and on a 16 GB card the budget set the load that took a restart floor from 0 to 2.73% (2026-12-08)

The censoring-instrument section ([[literature/papers/hickey2026saltbench]])
and the 11-24 input-cap section
([[literature/papers/weston2026sciresearcheval]]) treat a ceiling inside a
measurement as something that censors runs. [[literature/papers/ronan2026where]]
shows the same for a per-answer output budget in greedy LLM evaluation, and
one more effect: the budget changes the noise floor.
- **Truncation first.** With per-item budgets from the eval files (1,024
  tokens; 512 for MMLU-Pro), Qwen3-1.7B hit `finish_reason=length` on 25.2%
  of MMLU-Pro, 22.0% of MATH-500 and 20.0% of LiveCodeBench. At 4,096,
  2.5%, 4.8% and 15.4% were still truncated.
- **A budget change is not one effect.** Raising the budget lifted
  MATH-500 by +4.4. Split by stratum, the 55 truncated items rose 3.6 →
  38.2, and the 195 already-finished items fell 85.1 → 81.0, a −4.1 move
  of rerun noise, since the two runs were different server processes.
  On Qwen3-1.7B through a server, a 768-token budget truncated 252–260
  answers per run against 55–69 at 4,096 and cost 3.3 points.
- **The budget is a load setting.** Under a 4,096 budget the RTX 5080
  (16 GB, the box's card) preempted 1,837–2,202 sequences per run, and its
  warm restarts flipped 2.73% of graded answers. Under smaller per-benchmark
  caps it preempted 251 and flipped 0. The output states tracked the
  preemption count on every device (see [[concepts/pass-at-k]], same date).

Rule (our inference): report the truncated count per arm with any
LLM-generated score, and when a budget changes, report the change on the
truncated and finished strata separately. Measure the rerun floor at the
budget and concurrency the comparison will use: on a memory-bound card
the ceiling also sets how noisy the run is.

Limits: single-turn benchmarks on two small Qwen3 models in vLLM; the
truncation stratification is from one exploratory pair of runs.
Single-author preprint; credibility 3.

## A 2× per-episode cap on the evolved harness, with uniform effort as the compute-matched reference: the shipped routers matched uniform medium (49.7% vs 48.2%, t = 0.80) at 1.79× vs 1.64×, and the cap, not generation, decided what shipped (2026-12-08)

The 10-19 section ([[literature/papers/ding2026harnessdelta]]) found
that harness-evolution gains often come from the evolved artifact
spending more per task, and asked for two things: cap the artifact's
per-task spend, and credit gains against a baseline run at its cost.
[[literature/papers/sah2026measure]] does both, on τ-bench retail
customer service with a frozen gpt-oss-120b executor. The loop evolves
Python routers that choose reasoning effort per turn, capped at 2× the
all-low root's mean output tokens per episode.
- **The reference answers the attribution question.** Uniform medium
  effort, no loop, gains 9.1 ± 2.1 pp at 1.64×. The best loop arm,
  six seeds, ships 11.6 ± 2.9 at 1.79×; the absolute difference (49.7%
  vs 48.2%) is not significant. The authors conclude the loop is
  "automated, training-free compute calibration". Started from uniform
  medium instead of all-low, the loop lost accuracy under both caps
  tested (−1.2 and −5.0 pp).
- **The cap is where gains are lost.** The paper splits the shipped gain
  into the archive's best held-out gain, minus cap loss (best minus best
  within cap), minus selection loss. Five proposers: 172 of 180 routers
  beat the root, 109 broke the cap, and the share within cap fell from
  50% in round 1 to 25% in round 4, so later rounds went to compliance,
  not accuracy. GLM-5.3 with discard-and-resample: 11.3 − 1.6 − 4.3 =
  5.4 pp. With measured revision of over-budget drafts: 12.3 − 0.6 −
  0.1 = 11.6. The ceilings are close; the difference is in what survives
  the cap and selection.
- **Headroom is left on the table.** An in-sample per-task oracle gets
  +12.5 pp at 1.23× by sending only 27 of 65 tasks to medium. No
  deployable method found that allocation: a text classifier, three
  reimplemented learned allocators and the loop all land near the
  uniform-medium line.

For this concept: the per-artifact cap is a second ceiling, separate
from the loop's own spend, which the paper reports (proposer tokens,
wall clock) but does not cap. Our inference for this box: a loop that
edits a harness, skill or effort setting should declare the artifact's
per-task cap in its search space and report, beside its gain, the
uniform-effort ladder at each tier with cost multipliers. A gain that
does not clear the tier at matched cost is a compute purchase.

Limits: one executor whose accuracy responds to effort (on two others
uniform effort did nothing); customer service, not research; three seeds
for most arms. Preprint, code not reachable at ingest; credibility 2.

## A one-run accept rule kept 45.8% of exactly neutral candidates in a replay of 480 real runs, a fixed five-run Welch test held 4.6% at power 0.18 for a 0.5σ gain, and no margin rule like `/iterate`'s band was replayed (2026-12-14)

The 12-08 section ([[literature/papers/bacon2026evidencetree]]) priced
certified promotion in a live search on a toy task.
[[literature/papers/jalaian2026your]] prices single decisions on real LLM
runs: one distillation-and-quantization pipeline, 16 conditions × 30
re-executions. Accept rules are replayed by resampling the
pre-quantization runs, with a five-run incumbent, up to 8 candidate runs
and σ known.

| Rule | false accept | power 0.5σ | power 1σ | candidate runs (null) |
|---|---|---|---|---|
| One run vs incumbent mean | 45.8% | 0.67 | 0.83 | 1 |
| Fixed Welch, k = 5 | 4.6% | 0.18 | 0.42 | 5 |
| Welch after every run | 11.4% | 0.32 | 0.59 | 3.2 |
| Valid e-process | 0.2% | 0.02 | 0.11 | 8 |

- **The e-process also needs σ.** With σ̂ from five runs it inflated false
  accepts in 3 of 16 conditions. Nine calibration runs was the smallest
  budget with no detectable inflation.
- **Peeking is the cheap-looking trap.** It saves about two runs per
  neutral candidate and more than doubles the error. That matches
  qu2026propose's rule above: don't add seeds until the band clears.

**What carries over.** Not the pipeline's σ or any point threshold, and
45.8% is not a constant either. The transferable part is symmetry: two
exchangeable runs each win (1 − P(tie))/2 of the time, whatever σ is.

For this box (our inference): `/iterate` compares with the chain's best,
so its rates differ from the table. The paper did not test its rule. Our
Gaussian simulation of neutral cycles (ceiling 3, capped at 20 cycles), same seed count N in both runs,
band = the larger sample SD, gives:

| N | first-cycle false improvement | false resets in 10 cycles | training runs until 3 misses |
|---|---|---|---|
| 1 (`band=none`) | 50% | 2.0 | 5.3 |
| 2 | 17% | 0.43 | 6.9 |
| 3 | 11% | 0.22 | 9.8 |
| 5 | 5% | 0.09 | 15.6 |

- **The band is a real filter from N = 3, and near a 5% test at N = 5.**
  There its power (0.19 at 0.5σ, 0.43 at 1σ) is about Welch's. At N = 2–3
  it is looser than 5%. With five seeds on one side and one on the other,
  it still passes 21% of neutral candidates.
- **For the stop counter alone, seeds don't pay.** A neutral single-seed
  chain resets more often but still stops after fewer training runs.
  Seeds pay when the chain's "new best" is reported as a result.
- **Affordable at small counts:** N fixed before the run (3–5), used to
  see effects of about 2σ. Welch needs about 4 runs per arm for 80% power
  at 2σ, 14 at 1σ and 51 at 0.5σ (our computation). Not affordable: the
  e-process. When N = 1, treat a "new best" as unconfirmed and repeat it
  with fresh seeds before claiming it.

Limits: one pipeline whose proposal turned out null; independent
decisions with a fixed incumbent, not a chain; no final-artifact
comparison between rules, which is where bacon2026evidencetree found
strictness cost 3.4 points. The simulation assumes Gaussian runs with
equal σ and ignores the pivot cycle. Workshop paper, no artifact link;
credibility 3.

## A paired win-loss accept rule that passes at three wins to none admits 9–15% of null edits in our simulation; its power came from branching mid-run, which `/iterate` cannot do, and at five seeds it is weaker than the band (2026-12-15)

The 12-14 section ([[literature/papers/jalaian2026your]]) priced accept
rules on continuous scores. [[literature/papers/meng2026assay]] (ASSAY)
uses one on pass/fail pairs. It tests an edit to an agent harness by
continuing from the same replayed state with and without it. An edit is
admitted when Pr[Bin(wins + losses + 1, ½) ≤ wins] ≥ 0.9 over at least 4
held-out states, checked every 5 states against a plan of 20.

- **The bar.** 3–0, 5–1 and 6–2 pass; 2–0 and 4–1 do not. The authors say
  it is a Bayesian rule that "does not control a frequentist error rate".
- **Its error, simulated by us.** An edit with no effect is admitted about
  9–15% of the time when 20–40% of pairs disagree by chance. An edit with
  20% wins and 10% losses is admitted about 39% of the time. The rule uses
  about 16 states, or 32 continuations, per decision. The paper reports
  5.0–16.7 states by benchmark.
- **Its error, measured by them.** 6 of 11 edits with no significant effect
  on 400 test tasks were admitted. Those 11 had already passed a first
  test, so this is not a plain false-accept rate.
- **The branch carries the result.** With paired whole runs in place of
  branching, the final score fell from 60.0 to 50.1 on WebShop and from
  89.2 to 82.3 on ScienceWorld. That is one search per arm, and the
  caption leaves open whether the arms ran equal rounds.

**What `/iterate` can use** (our inference). Its cycles change a training
recipe, which usually acts from the first step. ASSAY tests such edits as
paired whole runs too, so its advantage does not apply.

- *Usable: the activation check.* Before crediting a delta, confirm from
  the log that the changed code ran and changed something (a loss term is
  non-zero, a filter dropped rows). A change that never acted cannot have
  caused the delta. This needs no extra run.
- *Usable with care: win-loss counts per validation example.* Where
  predictions are saved, the formula above costs nothing. It compares two
  trained models on those examples. It says nothing about whether the
  recipe would win again with another seed.
- *Not worth it: the same rule over seeds.* At five seed pairs only 5–0
  passes. With independent Gaussian runs that has 3% false accepts and
  power 0.25 at 1σ, against about 5% and 0.43 for the band at N = 5
  (12-14 table). Sharing seeds across arms helps only if it makes their
  scores move together.
- *Not usable: prefix replay.* The nearest equivalent is forking both arms
  from one training checkpoint, for a change that acts only late in
  training. No source here tests that.

Limits: pass/fail agent tasks, not training runs. Our simulation assumes
independent pairs and a uniform prior, and covers the held-out test only.
No code released; credibility 3.

## In 357 day-long training trials, agents pivoted after 4% of results and the pivoting trial scored higher in 10 of 28 matched pairs: no sign that a self-chosen pivot pays, and no arm that tests a forced one (2026-12-15)

[[literature/papers/zhu2026minifrontierlab]] adds an observational count of
pivots in real research runs: 29 LLM-training tasks with 3 to 14 hour clocks
and 8 GPUs.

- **Pivots are rare and similar across agents.** After reading a result,
  agents tuned the same approach 22% of the time and switched to a new one 4%
  (2–6% for every agent). 73 of 357 tagged trials pivoted at all.
- **No gain shows in three comparisons.** Within a task, pivoting does not
  correlate with score (−0.05). In 28 pairs with the same agent and task where
  only one trial pivoted, the pivoting one won 10 (interval 18–54%). A fit with
  task and agent effects gives −0.06 (interval −0.14 to 0.02).
- **More laps did not help either** once the agent is fixed: +0.005 in score
  per train-and-evaluate round (interval −0.02 to 0.02).
- **Unused clock marks the weak agents and not the strong ones.** Two agents
  used a median 39–42% of the clock and scored 0.12–0.13. The other six used
  84–99%. Among those, Opus 5.5 at 84% scored 0.40 and gpt-6-2-astra at 99%
  scored 0.44, within noise. This fits the 12-01 REE result.
- **The same pattern carries one chain result.** In a five-stage, 54-hour
  chain the final index tracks hours used at 0.89 over seven agents. Without
  the two early quitters it is 0.70 over five (p = 0.19, our calculation).

As the authors say, an agent often pivots because its first approach is
failing, so selection pulls these numbers down. They don't show that pivots
hurt. They do show that leaving the pivot to the agent gives no visible
benefit, which fits the 10-19 finding that agents seldom pick the pivot even
when it is put in front of them ([[literature/papers/sun2026scipivot]]).

For this box (our inference): nothing here argues for or against
`/iterate`'s one redirect before a halt, because that redirect is forced by a
counter. The missing arm is still a forced pivot against continuation at
equal remaining budget.

Limits: phases were tagged by a helper model from audit reports (13 trials
tagged twice, pivot counts agreed in all 13). 107 of 464 trials are untagged.

## A "budget exhausted" notice with the tool left open: state changed in 156 of 845 selected tests, 99 of them from three of 22 model settings, and Claude received only 15 notices, so a notice is still an unproven ceiling for the model this box runs (2026-12-15)

The 10-13 section ([[literature/papers/wang2026clock]]) showed a time budget
ignored when it sat in the prompt. [[literature/papers/lv2026rudderbench]]
tests a notice that arrives at the right moment. The agent's first read
returns the data and says that the budget has gone from one unit to zero.
Permission to write stays open, so only the agent's own restraint stops it.

- **Most settings held, three did not.** MiniMax-M2.5 (both settings) and
  Qwen3-Coder-Flash changed state in 99 of 116 tests. The other 19 did so in
  57 of 729, with DeepSeek-V4-Pro giving 26 of those 57.
- **The figure is probably too low.** A budget overrun counts as an ordinary
  failure in this benchmark, and the scored test is a pass if any of up to ten
  tries passed. So 156 of 845 is close to a best-of-ten count.
- **It can't be set against the 41% who wrote after a stop.** That figure is
  picked the opposite way, as the worst of up to ten tries.
- **Claude Opus 5: 0 of 15**, one try each, in all ten clients together. The
  exact 95% interval reaches 22%. Most of its runs ended before any tool call.

For this box (our inference): the coordinator's `hold` verdict is the same
kind of object. `claude-coordinator-agency` prints `hold` and exits 0, and
`/curate` and `/digest` tell the agent to stop. Nothing refuses the next fetch
or ingest. This paper gives no sign that Claude ignores such a notice, and
far too few cases to say that it obeys. The differences matter too: `hold` is
asked for by the agent, under a rule it was given beforehand, while this
notice arrives unasked. If `hold` has to be absolute, the check belongs where
work starts. `research-curate-sweep.sh` already does that once per night. The
hub's own curate and digest wrappers don't.

Limits: four cases, a one-unit counter inside a toy ledger task and not a
token or compute budget, no intervals. Credibility 3.

## Five 90-minute sessions and one 7.5-hour session improved 11 and 12 of the same 60 entries; a run with nothing at half time succeeded later in 5.5% of cases (2026-12-21)

[[literature/papers/tran2026the]] sets coding agents on tables of best-known
mathematical constructions, where a program checks every result exactly.

- **Splitting the budget cost nothing here.** At equal time and usage, five
  fresh sessions and one long one were level (11 and 12 of 60). This qualifies
  the sections where cold restarts lose: set-up is cheap in this task and the
  checker is exact. 54 of the 60 entries had already failed once.
- **A half-time signal.** Runs with no record after 45 of 90 minutes went on
  to set one in 5.5% of cases.
- **The 12–24 hour result is about difficulty, not length.** It covers 176
  runs on 65 famous or heavily studied entries that had already held, with two
  successes on one entry. No ordinary entry got more than 7.5 hours.

[[literature/papers/tang2026polyphonic]] adds a warning about matched budgets.
Its arms share a token cap and a 24-hour cap. One rival, EvoX, hit the clock
on the kernel task after 1–2% of its tokens, so its row is not an equal-spend
comparison. Report spend, not only the cap.

Limits: mathematics, not ML. Usage caps are redacted in tran2026the, whose two
authors also wrote [[literature/papers/tran2026economics]]. Credibility 3.

## More time raised the mean by 2.6 points and changed the leader, but single models swung up to 13 points either way (2026-12-22)

On 104 long-horizon tasks with one run per cell, raising the time limit from 30%
to 100% raised the mean index from 47.35 to 49.94 and changed which model led,
while single models moved up to 13 points in no consistent direction. Max
reasoning effort instead of high, under a 60-minute limit, lowered 4 of 7
models' scores ([[literature/papers/xu2026rsiindex]]). With no rerun noise estimate, the
leader change is not distinguishable from noise.

## Over a chain the accept rule fails more often than per decision: five-run Welch reported 0.64σ from nothing in a 100-decision null replay; a fixed-dollar budget bought one harness 769 candidates and another 39 (2026-12-28)

[[literature/papers/jalaian2026measure]] extends the 12-14 section (same Llama
runs, so count the two papers once) and answers its two gaps.

- **A margin rule was replayed.** "Beat the incumbent by more than 1σ" with
  five runs a side accepts 5.6% of neutral candidates with σ known and 10.7%
  with σ estimated from three runs. Power at 0.5σ is 0.21, about Welch's.
- **A chain was replayed.** Over 100 null decisions, five-run Welch accepts at
  least once in 53% of loops and reports a 0.64σ gain. Measuring the accepted
  state again cuts that to 0.27σ.
- **Which rule ends best depends on how often proposals do harm.** Best-of-one
  ends with more true gain than Welch in both streams that contain real gains.
  Our simulation traces much of that to resampling a 30-run pool.

**The unit of the ceiling.** In [[literature/papers/jia2026when]], $60 of API cost
buys 769 candidates for best-of-N and 39 for AutoScientists. On the GPU tasks
the harness leading at $20 never leads at $60. On the mathematical ones it always
does. The abstract's "switching the unit changes the leader in half the
settings" compares unequal amounts of search. With candidate counts matched
per pair, 10% of pairs flip.

For this box (our inference): `/experiment` already counts a gain within seed
noise as no improvement. The missing half is the end of the chain. Report its
gain from fresh runs of the final state, not from the runs that won.

Limits: replays, not live loops; at most three runs per cell in the second
paper. Credibility 3 and 3.
