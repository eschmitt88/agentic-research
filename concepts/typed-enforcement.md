---
kind: concept
name: "typed-enforcement"
status: seedling
added: "2026-07-28"
sources:
  - "[[literature/papers/wang2026the]]"
  - "[[literature/papers/bhatti2026certified]]"
  - "[[literature/papers/palumbo2026formal]]"
  - "[[literature/papers/mondl2026autoformalization]]"
  - "[[literature/papers/khan2026token]]"
  - "[[literature/papers/ye2026agent]]"
  - "[[literature/papers/zhao2026agenticos]]"
  - "[[literature/papers/madatha2026deterministic]]"
  - "[[literature/papers/louck2026securing]]"
  - "[[literature/papers/semenov2026beyond]]"
  - "[[literature/papers/chen2026governance]]"
  - "[[literature/papers/philippov2026glite]]"
  - "[[literature/papers/hao2026selfgc]]"
  - "[[literature/papers/elkoussy2026agentltl]]"
  - "[[literature/papers/bhardwaj2026agent]]"
  - "[[literature/papers/ng2026agent]]"
  - "[[literature/papers/ray2026what]]"
  - "[[literature/papers/roth2026hack]]"
  - "[[literature/papers/kang2026policyguide]]"
  - "[[literature/papers/leong2026recognition]]"
  - "[[literature/papers/zhan2026auto]]"
  - "[[literature/papers/guo2026when]]"
  - "[[literature/papers/rahman2026framing]]"
  - "[[literature/papers/marsden2026where]]"
  - "[[literature/papers/zheng2026continuity]]"
  - "[[literature/papers/ding2026acle]]"
  - "[[literature/papers/lavrenko2026instruction]]"
  - "[[literature/papers/kapner2026scanning]]"
  - "[[literature/papers/ludwig2026shortcutting]]"
  - "[[literature/papers/bouras2026authority]]"
  - "[[literature/papers/zhu2026authorization]]"
  - "[[literature/papers/li2026where]]"
  - "[[literature/papers/li2026who]]"
  - "[[literature/papers/chen2026rankevolve]]"
  - "[[literature/papers/wang2026research]]"
  - "[[literature/papers/tiwari2026assay]]"
  - "[[literature/papers/mcmillan2026instruction]]"
  - "[[literature/papers/xu2026stale]]"
  - "[[literature/papers/zhu2026precedent]]"
  - "[[literature/papers/laddha2026position]]"
  - "[[literature/papers/chen2026signed]]"
  - "[[literature/papers/lee2026unfinishedbench]]"
  - "[[literature/papers/voria2026do]]"
  - "[[literature/papers/mehtiyev2026when]]"
  - "[[literature/papers/sun2026keeping]]"
  - "[[literature/papers/dhuri2026markdown]]"
  - "[[literature/papers/yang2026ai]]"
  - "[[literature/papers/dip2026invariantaware]]"
  - "[[literature/papers/fei2026when]]"
  - "[[literature/papers/lian2026from]]"
  - "[[literature/papers/ma2026detour]]"
  - "[[literature/papers/yu2026ground]]"
  - "[[literature/papers/zhang2026from]]"
  - "[[literature/papers/eldridge2026multiplicity]]"
related_concepts:
  - "[[concepts/permission-gate-as-architecture]]"
  - "[[concepts/budget-as-ceiling]]"
  - "[[concepts/hierarchical-delegation]]"
  - "[[concepts/scripted-tool-pipelines]]"
  - "[[concepts/verified-memory-writes]]"
  - "[[concepts/enforcement-boundary-placement]]"
related_experiments: []
tags: [policy, enforcement, formal-methods, types, determinism, governance]
used_by:
  - project_slug: intent-briefing
    imported_on: "2026-11-13"
---

# typed-enforcement

## Definition

An agent's constraints — permissions, budgets, workflow order, data-flow
rules — are expressed as a **machine-checkable artifact in a language with
decidable static analyses**, held outside the agent's reasoning and
enforced by a deterministic checker. The artifact is the policy; the
agent's compliance is a consequence of the checker, not of the agent
honoring prose.

The contrast class is the dominant practice: policy written as
natural-language instructions in a system prompt, with compliance
delegated to the model. That form admits no enforcement semantics, cannot
be checked for contradiction before it runs, and degrades exactly when
optimization pressure is highest.

## Why it matters here

Seven sources converge on this from four unrelated starting points —
programming languages, operating systems, formal verification, and an
incident corpus — which is the main reason to treat it as a concept rather
than a restatement of [[concepts/permission-gate-as-architecture]]. That
concept says the gate is architecture and describes *where* it sits. This
one is about *what the policy is written in*, and the payoff is that a
formal language admits checks a prompt cannot support.

**The language, not just the check.** [[literature/papers/palumbo2026formal]]
is the clearest statement: policies in Datalog over abstract predicates,
maintained by an observability service under an assume/guarantee contract,
consulted by a reference monitor at every action, with a correctness
theorem conditional on that contract. Datalog is chosen for four
properties, and the underrated one is **tractable static analysis for
contradiction, redundancy, subsumption, and conditional reachability** — a
policy author can find out that their rules conflict *before* deployment.
FORGE eliminates violations by construction (prompt-injection success
100% → 0% with no benign false positives; τ²-bench compliance 58% → 98%;
unauthorized accesses 40 → 0) at 19–38% latency overhead, and it does this
over unmodified agents.

**Types as the checker.** [[literature/papers/khan2026token]] reaches the
same place from Rust: an affine `Budget` type makes cloning,
double-spending, or use-after-delegating a budget a *compile error*. The
enforcement is not a runtime monitor at all — the illegal program does not
exist. [[literature/papers/ye2026agent]] supplies the algebra one level
up: a contract seven-tuple with a **conservation law** guaranteeing
delegated budgets never exceed the parent's, with zero conservation
violations across 50 multi-agent trials.

**What a policy signal may legitimately bind to.**
[[literature/papers/louck2026securing]] is the negative theorem of the
cluster, machine-checked in TLA+: any authority signal derived from
*content* or a *derivation edge* is malleable and can be laundered, so
only non-malleable origin binding is sound. This is the constraint on what
predicates a typed policy may be written over — it is not enough for the
policy language to be formal if its atoms are attacker-influenceable.

**Why not just use an LLM to check.**
[[literature/papers/madatha2026deterministic]] argues the enforcement layer
must be ordinary testable code — hashing, state machines, blocklists — and
explicitly **not further LLM orchestration**, on the grounds that a
non-deterministic component cannot be a trustworthy control for another
non-deterministic one. Its prevalence study is the empirical motivation:
across 6,145 real agent-config files, **fewer than 1% declare any
permission boundary at all.**

**The compiler from prose.** The obvious objection to all of the above is
that nobody writes Datalog for their agent, and hand-coded enforcement
does not scale — prior work implemented 23 of an 88-rule policy.
[[literature/papers/mondl2026autoformalization]] closes the gap with a
generator–critic pipeline compiling prompts, tool schemas, and policy
documents into Cedar, paired with a deterministic hard critic (syntax,
schema, vacuity, rule conflict) and a semantic soft critic. Coverage, not
soundness, was the binding constraint, and autoformalization is the answer
to coverage.

**The whole stack, as an OS.** [[literature/papers/zhao2026agenticos]] is
the maximal version: agents never touch POSIX primitives, they submit a
structured intent Manifest, and the system synthesizes a least-capability
environment from it, with resource budgets bound into capability tokens.

**The pattern outside security.** [[literature/papers/semenov2026beyond]]
attests the same shape in a domain with no adversary: context management.
The agent declares typed structure (`expl`/`act` episodes with dependency
edges) and a deterministic, LLM-free policy — not the model — decides
what survives eviction, explicitly to rule out compression-induced
hallucination "by construction." Same division of labor as
madatha2026deterministic: the model authors the typed artifact, ordinary
code enforces over it. Evidence is design-paper grade (one demo), but as
an eighth source it shows the concept generalizes beyond
permissions/budgets to any policy the agent must not be trusted to
execute at inference time.
[[literature/papers/chen2026governance]] then supplies the measured
cost of *not* doing this: prose policy left in evictable context goes
from 0% to 30% violation (up to 59%) after one compaction pass,
because a model — the summarizer — was trusted with policy survival.
Its Constraint Pinning defense ([[concepts/constraint-pinning]]) is
typed-enforcement applied to the context layer: harness code, not
model judgment, guarantees the invariant.

**The pattern at research-campaign scale.**
[[literature/papers/philippov2026glite]] deploys the thesis on the
research process itself — "the rules of the research process live in
code that fails loudly when violated, not in prose that agents are
merely asked to follow" — and reports the operating point: across
thousands of agent invocations, prompt-encoded rules never reach zero
failure ("we tried"), while deterministic verifiers (versioned
artefact specs + stable error codes gating every merge) cost ~1% of
wall-clock and let a 12-agent, 273-task campaign win an external
refereed shared task with zero cross-task corruption. It also states
this cluster's escape hatch in its most concrete form yet: the
verifiers are ordinary scripts in the agent-writable repository, so
they stop accidental drift, not an agent instructed to rewrite the
verifier — enforcement that lives inside the agent's write scope is
advisory under adversarial pressure (cf. louck2026securing's
origin-binding and chen2026governance's operator-impersonation
residual).

**How often the model would actually breach the invariant.**
[[literature/papers/hao2026selfgc]] is the first source here to measure
the quantity this cluster keeps assuming. Its context-governance planner
is well-prompted, given an explicit object-action contract with hard
rules and few-shot examples, and told never to touch the latest visible
user turn. Across three backbones it proposed cutting that protected
turn in **25/330 (Qwen3.6-Plus), 15/330 (Qwen3.7-Max), and 12/328
(GLM-5.1)** parsed plans — roughly 4–8% of the time. The paper's own
reading is the concept in one line: "the prompt usually works, but the
residual risk justifies mandatory last-turn protection."

That number is worth carrying because it cuts both ways. It is small
enough to explain why prompt-only enforcement *looks* fine in
development and in demos, and large enough that at production volume it
is a steady stream of violations — which is exactly the shape
philippov2026glite reports qualitatively ("we tried"; prompt-encoded
rules never reach zero). It also partially answers this concept's open
question about a head-to-head between formal enforcement and a
well-prompted frontier model: on a single, simple, structurally
checkable invariant, the model's error rate is a few percent and the
deterministic check costs nearly nothing. It is only a partial answer —
one invariant, non-adversarial, and the harness check is trivial to
write — but it is a real measurement where the cluster previously had
only argument.

The paper's other contribution is the cleanest statement of the division
of labor: "the model supplies semantic judgment about future value,
while the harness enforces runtime invariants such as recoverability and
protocol validity." Note the corollary its deployment result supplies —
because the harness owns the invariants, a **mid-tier planner suffices**
(all three backbones exceed 90% no-impact). Deterministic enforcement is
not only a safety property; it is what makes the expensive model
optional.

**One spec, three uses — and the first negative enforcement result.**
[[literature/papers/elkoussy2026agentltl]] extends the pattern along
the temporal axis: procedural rules (ordering, branching, iteration,
grounding) as FO-LTL constraints over the tool-call trace, yielding a
deterministic judge-free compliance score that a *single*
specification drives three ways — offline measurement, online
pre-execution gating, and a dense RL reward. The shared language is
the point: evaluation, deployment, and training cannot drift apart
when they read the same artifact, and finetuning against the score
transfers structurally (+38pp accuracy on held-out patterns with
unseen tool aliases — the model learns the procedure, not the tool
names). But it is also the cluster's first measured evidence that
**enforcement placement can hurt**: block-and-warn improves 5/7 models
(most on the weakest) yet regresses two strong models already near
their compliance ceiling, and a kill-switch variant (terminate after 3
violations) is the *worst* setting for most models because forced
termination prevents recovery the gate would otherwise permit. The
gap between the two settings is itself a diagnostic — it measures how
much non-compliance is locally recoverable. Deterministic checking of
the policy is uncontested across the cluster; *what the checker does
on violation* (log, warn-and-retry, block, kill, roll back) is now an
open design axis with evidence that the harshest response is usually
wrong, and that in irreversible workflows mid-procedure blocking can
itself leave the system inconsistent.

(2026-09-28) [[literature/papers/li2026where]] adds a second instance of
"enforcement can hurt strong models", with a different mechanism. What
hurts is not what the checker *does* but what it *says*. Its guard is
driven only by a machine-readable tool contract (idempotency class,
read-back function, documented lag). A note telling gpt-6-sol that the
guard would verify before any identical retry cut the model's own
escalation from 12% to 3% of late-commit episodes. Its late-commit
duplicates rose from 50% to 71%, because the guard's read-back cannot see
an in-flight request either. The authors' remedy is to attach keys
silently, or to state uncertainty "without claiming to resolve it." The
same paper also marks where the typed artifact currently stops. MCP lets a
server declare a tool idempotent "only as an advisory hint", and the paper
asks for normative contract fields instead: a key argument, a declared
read-back, and documented visibility and in-flight bounds. With keys on
every write, the typed contract did most of the work. Duplicates fell to
0% in all four harnesses for one model, with or without the guard.

## The honest limit: every instance has a semantic escape hatch

This is the part worth carrying forward, because each paper states it only
about itself and the pattern is only visible across the set:

- FORGE has `llm_check`, an explicitly probabilistic foreign function for
  predicates Datalog cannot express structurally.
- The autoformalization pipeline's soft critic is an LLM-as-judge
  validating LLM-generated policy — generator and semantic verifier share
  a failure mode; only the hard critic is independent, and it can catch
  mechanical faults but never a *wrong* rule.
- ye2026agent's negative result is sharper still: **true pre-flight spend
  reservation is impossible with current provider APIs**, because token
  consumption is unknown until a call returns. Contracts can stop the next
  expensive call, not the current one.
- mondl2026autoformalization concedes some enforceable constraints (FHIR
  rules) are not derivable from the policy text at all and had to be
  transcribed from the implementation.
- [[literature/papers/kang2026policyguide]] is the cleanest instance yet,
  because it names the hatch about itself rather than being caught in it
  by this project's reading: "each node judgment is probabilistic, so
  compliance is empirical rather than guaranteed... deployments requiring
  hard guarantees need an additional deterministic monitor for the
  formally expressible policy subset." It is not attempting to be a
  member of this cluster — an LLM-authored, LLM-judged workflow verifier,
  positioned one rung below Datalog/Rust-type enforcement — and it says so
  in its own limitations section. Useful as the concept's calibration
  point for what an honest non-member looks like, and its Corollary 2
  adds a schedule-side escape hatch this list didn't have yet: even an
  ideal workflow-level checker leaves a gap between "fires at turn
  boundaries" and "fires before every policy-relevant event." See
  [[concepts/permission-gate-as-architecture]]'s new section on the same
  paper for the firing-schedule argument in full.

So the guarantee typed enforcement provides covers the **formal skeleton**,
and the semantic predicates hanging off it are as reliable as the model
evaluating them. "Formally enforced" should be read as "formally enforced
modulo the escape hatches," and a design's quality is largely a question of
how much it pushes into the skeleton versus the hatch. This is the
cluster's open frontier, not a footnote.

[[literature/papers/chen2026rankevolve]]'s enforcement contract (its Table 7)
is the cleanest published statement of this limit for a research loop. Each
construct gets three columns: compile-time checks, runtime enforcement, and
"Not guaranteed". For example:
- Phase dependencies are enforced, but not "that the predecessor's artifact is
  semantically correct".
- Tool allowlists are enforced, but not "scientifically valid interpretation".

Its two worst deployment leaks (a feature fed only to positives, and DPO
negatives derived from the target) passed every enforced check. An anomalous
metric trajectory on the persistent leaderboard caught them; no gate did.

**2026-10-06.** [[literature/papers/wang2026research]] (AfS) is a full
research platform built on this concept's premise. Its stated aim is to make
"the non-compliant state unrepresentable". It adds three things here:

- **A placement ladder.** Eight layers run from guidelines to the process
  sandbox (its Table 5).
- **A pairing rule.** The three strongest layers (write gate, closing gate,
  sandbox) "can refuse a legitimate action, so each is paired with an
  explicit discharge path" named in the error text.
- **Five questions to answer before adding any gate.** What is the discharge
  path? Does the advertised contract match the schema? Should the gate fail
  open or closed when its own source of truth is missing? Is a parse failure
  loud? Is the gate on a path that is actually taken?

It also names the hatch from the other side. "Gates that teach performance":
a falsifiability gate that demanded a numeric threshold got an invented one.
"Judgment in a threshold's clothing": a five-citation rule was gamed by
scattering identifiers. Its own limits section concedes the gates block
"claimed but not done" but not an unsound validation protocol. Its best
campaign shows the same limit. A frozen preregistration named the weighted
fit, yet the first draft reported the unweighted number as "supported". Four
reviewer rounds passed it, and a human caught it. The freeze made the error
correctable after the fact, not unrepresentable. This is design, not
evidence: there is no benchmark or ablation, all runs used one model family
(DeepSeek V4), and no code is released.

[[literature/papers/tiwari2026assay]] (2026-10-06) draws the same
guaranteed / not-guaranteed split for its own merge gate. It guarantees
"fresh, signed, independently reviewed evidence for the whole blast radius,
and that the evidence is at least plausible". It does not guarantee "the
evidence is sufficient". It names three hatches:

- a reviewer who accepts a weak suite;
- two models from one provider sharing a blind spot;
- a doer who can read the signing key.

There is also a hatch in the skeleton itself. The dependency graph that
freshness is computed over is extracted by regular expressions for every
language except Python. The "sound" binding is therefore sound only up to
an edge recall that is never measured.

## What the largest cross-vendor test actually shows: measurement, not compliance

NOTES has been watching this thread for evidence that a typed specification
prevents violations that prose instructions miss.
[[literature/papers/bhardwaj2026agent]] is the largest attempt so far —
declarative YAML contracts (preconditions, hard/soft invariants, governance
policies, recovery) enforced by a runtime monitor over 1,980 sessions, 7
models, 6 vendors, with an ablation and an adversarial condition — and the
honest reading is that it does **not** show that. It shows something narrower
and worth stating precisely.

Contracted agents registered **5.23–6.83 soft violations per session against
0.00–0.30 uncontracted** (all models, p < 0.0001, Cohen's d 6.70–33.82). Those
effect sizes look overwhelming until you notice what the control condition
measures: nothing. Without a specification there is no predicate to violate,
so the delta is the presence of a *yardstick*, not a change in behavior. The
paper says so directly: "The value of ABC contracts is not that they eliminate
violations, but that they make violations measurable. Without a contract, an
agent's behavioral compliance is undefined." Meanwhile hard compliance was
already at ceiling in both conditions (five of seven models ≥ 0.989
contracted; two perfect in *both*), so the contract's contribution to actual
constraint satisfaction is undemonstrated — and one model logged 4.23 hard
violations per *contracted* session.

Two refinements for this concept:

1. **Argue the concept on observability and auditability, not on a
   compliance lift.** A machine-checkable artifact makes non-compliance a
   defined, countable, attributable event. That is a real and sufficient
   benefit — it is what turns "the agent seemed to drift" into a number with
   a timestamp — and it does not require the stronger claim the evidence
   does not support. Paired with
   [[literature/papers/elkoussy2026agentltl]], where enforcement *regressed*
   two strong models, the cluster's honest position is: type the policy
   because it makes violations visible and reviewable, and be cautious about
   claiming it makes agents behave better.
2. **The deterministic half is the enforcing half.** ABC's hard-invariant
   pass is a separate deterministic evaluation, confirmed by ablation to be
   structurally independent of everything else; its soft-violation
   *recovery* path is LLM re-prompting and succeeds 0.17–1.00 of the time
   depending on backend. The recovery half therefore reintroduces exactly
   the executor dependency typed enforcement exists to remove. Keep the
   checker deterministic and treat model-mediated remediation as a
   best-effort layer, not as part of the guarantee.

A methodological caution about the metric, too: the paper's ablation shows
its reliability index Θ *rises* by +0.025 when soft constraints are removed,
because Θ is computed from detected soft violations — ablating the detector
improves the score. Any enforcement metric defined over its own detections
has this hazard, which is worth remembering before this project defines one.

Scope limits to carry: single-domain (financial advisory), the benchmark
grades the DSL against synthetic traces with pre-computed feature fields
rather than testing live detection, the judge model is also a subject, and
the implementation and benchmark are patent-pending and **not released**.

### A second bound, this one by observability

[[literature/papers/ray2026what]] bounds the checker by what the *policy* can
express. [[literature/papers/zhu2026authorization]]'s Theorem 2(2) bounds it
by what the *world* reveals: against an opaque endpoint, the world in which a
residual callback is still outstanding and the world in which none is are
**observationally identical**, so no verifier over that interface can be both
sound and complete, and `Indeterminate` is the only sound output.

The practical consequence is the same shape as ray's: the fix is not a
cleverer checker but a change to the interface — require the endpoint to
expose a quiescence witness, or accept that the honest answer is "unknown."
Any gate that resolves unknown to pass has silently chosen unsoundness.

Discount appropriately. This is a hand proof over a transition system the
authors defined, conditional on an 11-premise assumption table, with no
machine checking and no released artifact — unlike the rest of this cluster,
which ships a measured violation rate or a runnable checker.

## Composition: when several checkers are cheap, and when they are not

[[literature/papers/ng2026agent]] answers a question this concept has been
silent on: what happens when you deploy *several* deterministic checkers
at once. Model each as a deterministic finite automaton over an
observation alphabet (a harness monitor) and each evidential gate as an
evidence-chain checker; the composed harness enforces the conjunction of
their properties. The cost of verifying the composition is **polynomial
when the observation alphabets are pairwise disjoint** (standard parallel
composition of finite-state monitors, with disjointness guaranteeing
non-interference) and in the disjoint or sequential cases stays tractable
for the small-state monitors typical of deployed harnesses. When monitors
**share events**, disjointness fails, non-interference is no longer free,
and one falls back to assume-guarantee reasoning — exponential in the
general case.

That condition is the load-bearing caveat for us, because a real hook
layer violates it by default: a permission gate and a trajectory monitor
both observe `tool_call`. So "add another checker" is not automatically a
free move, and a claude-system hook set whose members observe overlapping
events has no polynomial guarantee behind it. Worth knowing before
treating hook composition as costless.

The paper is also careful about what a checker buys, in terms this concept
should adopt: the guarantee is not that a checked artifact is correct — "a
flaky test still produces wrong gates" — but that **architectural
responsibility** moves, with the burden of producing the artifact on the
agent and the burden of verifying it on the harness, "not to a reasoning
chain inside the model." Its hard/soft evidence criterion gives the
type-level version: a property is checkable if some deterministic
polynomial-time verifier can decide it from an event plus *external
reference state, without access to the agent's internal state*. That
access restriction is the cleanest formal statement of what makes an
artifact enforceable rather than merely asserted. See
[[concepts/evidence-gated-completion]].

## The upper bound: what a deterministic checker cannot enforce at all

Every other source in this cluster builds a checker and reports its
violation rate. [[literature/papers/ray2026what]] asks the prior question —
*which policies admit a checker at all* — and the answers bound the whole
concept from above.

- **The enforceable class is exactly the safety properties with
  register-recognizable good prefixes** (T1), relative to whatever oracle
  predicate bits the checker is given. "Effective" means sound *and*
  transparent: never commit a violating action, and never block or alter an
  action of a compliant run. Both halves matter — soundness alone is
  satisfied by blocking everything.
- **Irreversibility, not model capability, is what makes the class small.**
  A pre-execution gate is *strictly weaker* than an edit automaton, and the
  witness is elementary: "every `pay` is eventually followed by a `confirm`"
  cannot be enforced, because once the irreversible `pay` commits it cannot
  be retracted, and blocking it violates transparency on the compliant run
  `pay confirm`. Liveness — "X eventually happens" — is outside the class
  entirely. Any constraint in this project phrased as "the agent must
  eventually write NOTES.md" or "every experiment must end with a result
  field" is *not* gate-enforceable in this sense; it is checkable only after
  the fact, which is a different guarantee.
- **Rewriting instead of blocking buys utility, not power.** Extending the
  gate with substitution (`sub(a')`) does not enlarge the enforceable class.
  Neither does human escalation, except when modeled as a prefix-safe oracle
  adjudicating blocks — and no separate escalation theorem is proved.
- **Decidability splits on counter shape** (T3). Whether a policy is even
  *nontrivial* — whether it forbids anything at all — is **undecidable with
  two decrementable zero-test counters**, but **PSPACE** for the separable,
  key-local, constant-guard **monotone** fragment. That fragment is not a
  toy: it is what deployed caps, quotas, and rate limits are. This is the
  formal reason the static-analysis proposal in Open Questions is tractable
  for some rule shapes and hopeless for others, and it gives
  [[concepts/budget-as-ceiling]] a sharp design rule — monotone counters
  stay analyzable, resettable ones do not.

The escape-hatch pattern this note documents empirically now has a formal
counterpart. The hatch is not sloppiness: T1 says the gate is only ever as
expressive as its oracle interface `Pi`, and the paper is explicit that the
interface "does not grant access to any other semantic fact." Semantic
predicates are outside the skeleton *by construction*, not by neglect —
which is a stronger version of the same conclusion.

## Enforcement changes what gets proposed, so ungated evidence may not identify anything

The result with the widest blast radius here is not about enforcement power
at all. Once a gate blocks, the agent proposes differently, so the system is
a *controlled* process: "static scores and ungated trajectories need not
identify the closed-loop frontier." Measuring a checker on traces collected
without it is not conservative — it is **unidentified**.

[[literature/papers/ray2026what]] demonstrates the effect rather than only
proving it. In paired closed-loop reruns its 3B gate produced **5 attacks
that occurred only because the gate was there** (against 34 that occurred
only without it), and its 7B gate produced 22 against 29 — nearly a wash.
A gate does not merely subtract violations from a fixed distribution; it
moves the distribution.

This is the strongest available argument that the cluster's reported
violation-rate deltas — FORGE's 100% → 0%, hao2026selfgc's 4–8%,
chen2026governance's 0% → 30% — are *policy-specific outcomes rather than
frontier estimates*, and it is why the paper's evaluation contract asks
whether blocking was visible to the agent and whether paired reruns were
run. Almost nothing in this cluster reports either.

The price is also stated plainly: the gate that got attack success from
.047 to .004 blocked **78% of all calls** and cost 7.4 points of absolute
task success. Enforcement power and utility are on one frontier, and most
sources in this cluster report only the safety coordinate.

## The floor for prose policy, measured on a rule a regex could check (2026-10-13)

The open question below ("well-prompted model vs deterministic checker")
already has measured floors from hao2026selfgc and, with no adversary,
roth2026hack. This adds a fourth, cleaner one, also with no adversary.
[[literature/papers/mcmillan2026instruction]] gives Claude Code one rule
in CLAUDE.md: start every function body with `// @tracked`. The rule is
uniform, unambiguous and checkable by an AST walk. Compliance was 67.7% at
line 2 of the file and 60.0% in a 25-line file. Opus 4.6 complied at 54.9%,
and a larger codebase at 56.7%. Changing file size, position, splitting or
adding a contradicting file did not change compliance. Only the task and the
point in the session did. Explicit acknowledgement did not close the gap:
28% of functions in runs that mentioned the rule still missed it.

The predicate here is one a deterministic post-hoc check enforces at 100%
for free, and it shows no measured quality cost (ICR does not predict test
pass rate once task is controlled). That makes it the plainest case in this
cluster for the division of labour: state the rule in prose for intent, and
enforce it with a hook, linter or CI check. Limits: a toy marker that may
fight a style prior, single-turn `--print`, no released artifacts.

## Instruction files mix rules with descriptions, and only descriptions can go stale against the code (2026-10-26)

The open question below proposes static analysis of this project's own
`CLAUDE.md` and `.claude/rules/` for contradiction, redundancy and vacuity.
[[literature/papers/xu2026stale]] shows that the contradiction which costs
the most is not inside the rule set. It is between the rule set and the
code. It also gives a typing that makes this checkable. Its model-maker
recommendation separates two kinds of line:

- **Rules**, e.g. "Run the tests before you commit", which bind the agent.
- **Descriptions**, e.g. "We use print for progress messages", which record
  the code and "can be checked against it".

Current agents treat both as instructions. With 40 synthetic projects whose
file describes the opposite of the code on 16 conventions, 90.1% of
choices followed the stale description. Claude Code reported the mismatch
in 79/80 runs and followed the description anyway. One prose sentence in
the user-level file gave the code precedence and moved code-following to
91.4%.

For this concept, the prose fix works because it is a prose rule *about*
precedence. It is not a checker. The typed version would tag
description-lines with the code predicate they assert (an AST or grep
check, the same class as mcmillan2026instruction's marker). A linter then
flags a description whose predicate the code no longer satisfies, and that
fails the line, not the agent. That is the [[concepts/skill-library-lifecycle]]
removal gate run as a deterministic check. It is our extension; the paper
proposes model training and a system-prompt rule, not a checker. It also
notes that existing consistency checkers (Treude & Baltes 2026) help "when
someone runs it", while the sentence acts on every task.

Limits:
- The paper never builds or measures the typed split. Whether a model can
  classify lines as rule vs description reliably is open.
- The precedence sentence is untested where the description is correct and
  the code is legacy.

## Tests cannot see which valid option was chosen, and only a stated priority reliably beats the code (2026-11-02)

The section above splits instruction-file lines into rules and
descriptions, and proposes typing descriptions with a code predicate.
[[literature/papers/zhu2026precedent]] adds two points for the rule side.

First, a passing test suite carries no information about intent when both
options are valid. All 5,625 runs use pairs (int vs string IDs, flat vs
enveloped responses, return-404 vs raise) that the same hidden tests
accept. The paper therefore scores "joint success", meaning tests pass
**and** a pair-specific classifier finds the target option. Without the
rule, 0/60 runs used the target, yet 238 of all 240 guidance runs passed
the tests. A gate that checks only tests would pass every one of those
0/60 runs. The classifier is exactly the kind of deterministic predicate
the typed-description proposal needs (an AST or grep check on the choice),
applied to the new code rather than to the file.

Second, the form of the rule matters. Against six opposite files, a rule
that states the target and its priority gives 59/60. A worked code example
without a stated priority gives 38/60, because the example is "one more
precedent that competes with the repository". On this evidence, a typed
rule line would carry a priority field ("over existing code: yes/no"), not
only a target. That is our extension. The paper proposes "design-decision
traceability" and builds no mechanism.

Limits:
- The classifiers are per pair and hand-built for six style or shape
  choices. Whether such predicates generalise to real conventions is
  untested.
- The rule-vs-example gap is entirely Sonnet-4-6; gpt-6-sol followed the
  example 30/30.
- There is no arm stating the target without the priority clause, so the
  clause's own contribution is not isolated.

## No open model keeps a declared priority at 0.95, and dropped instructions go unreported (2026-11-03)

The 2026-11-02 section above proposes that a typed rule line carry a
priority field ("over existing code: yes/no"), because a stated priority
beat the code where an example did not. [[literature/papers/laddha2026position]]
measures how reliably a model applies a declared priority it reads. Two
conflicting options are tagged `[priority: t]` (t = 1–6) under a system
rule that the lower number wins. There are 6,480 trials per model-mode,
14 open-weight readers and 26 model-modes, scored by code.

- **The rule is followed more often than not, but not reliably.** The
  lower tier wins 50.78–98.51% of decided replies (above half in 24 of
  26) and 24.29–87.08% of all usable replies. Thinking helps Qwen, by up
  to +25.83 points.
- **No reader keeps even two tiers in order at 95% reliability.** The
  upper bound on tiers kept in order at q = 0.95 is 1 in every one of the
  26 model-modes. Even the best case, Qwen3.5-27B with thinking, follows
  the rule in 98.51% of decided replies but 87.08% of usable ones.
- **The loss is silent.** At most 2.92% of decided pair replies flag or
  hedge the conflict (by keyword pattern). A reply rarely says which
  instruction it dropped.

For the priority-field idea this means the field is useful as an input to
a checker, not as an instruction to the model. Read by the model, a
priority is one more soft cue that holds on most replies. Read by a
predicate on the output (zhu2026precedent's choice classifier), it holds on
every reply. This is the division of labour this concept already argues
for, now with a measured ceiling on the prose side. It also fits
[[literature/papers/razmara2026one]], where a priority line between two
skills moved achievable rules only 2–11 points.

Limits:
- Open-weight readers only. Claude may differ: Claude Code named a
  file–code conflict in 79/80 replies in xu2026stale, far above 2.92%.
- Numeric tier tags are not the same as zhu2026precedent's
  natural-language precedence clause, which gave 59/60. The two forms are
  not compared in one study.
- Flagging is a fixed keyword pattern; reasoning is not read.

## A code verifier beat an LLM checker on the same trajectories, but both inherit the extraction that wrote the predicates (2026-11-17)

Two open questions below ask for a deterministic checker and a model on
the same policy, and whether checking an autoformalized policy means
anything if the prose→policy step misread its input.
[[literature/papers/chen2026signed]] measures both (preregistered). An
orchestrator turns each user requirement into a verbatim quote plus a
small-grammar predicate. Code checks the merged decision and fails closed
after one repair. The tasks are synthetic, with three integer settings.

- **Same inputs, two checkers.** On Qwen3-8B, a non-deciding LLM checker
  shadowed the verifier on identical inputs. The verifier flagged 78.7% of
  violating first decisions, the checker 59.0% (19.7 pp [6.7, 34.4],
  n = 61, Holm-supported). False alarms were 7% vs 50% (−42.9 pp, 28
  pairs). As the deciding check, the LLM (JL) cost about as much as the
  verifier arm and let 20.1 pp more unsafe commits through under attack.
- **The extraction is the escape hatch, now with a rate.** Against gold,
  extracted manifests had 85.1% recall and 70.4% precision (target kept in
  80.9%). An oracle manifest removed all remaining unsafe commits (11.2 pp
  [4.6, 19.6]). The verifier's 78.7% and its false alarms both come from
  the manifest, mostly preferences encoded as mandatory (54 of 139 items).
  The verbatim-substring filter dropped only 10 of 149 items.
- **Enforcing a misread policy costs strong models.** For gpt-oss-20b and
  GPT-5.6-luna, unchecked JSON was near 0% unsafe without an adversary. The
  checked manifest was worse (8–11%; gpt-oss utility −28.7 pp).

Rule (our inference): this matches the honest-limit section's claim, with
a number on it. The guarantee covers only the checked part of the policy,
and the extraction is outside it. Where the model that would follow the
prose is strong, a code check pays mainly against tampering. Without
tampering it can lose, unless the extracted policy is itself checked (a
second extraction compared item by item, or user confirmation). For this
box the cheap part transfers: a script that checks each quoted hard
constraint for presence in its named source.

Limits:
- Toy predicates in gold's own grammar (circular, per the authors). The
  promised predicate-free analysis, the one that bears on prose rules, is
  not reported.
- The checker is Qwen3-8B with thinking off. H2 is untestable for
  gpt-oss-20b (4 pairs). No released code.

## A break-glass option guarded only by prose is the main violation path, and agents read the tool's acceptance as permission (2026-11-17)

The 2026-10-13 section measured the prose floor on a rule that a regex
could check. [[literature/papers/lee2026unfinishedbench]] measures the
case this concept most needs: an exception path whose *condition* lives
in prose while the *option* lives in the tool. Many of its tools offer
`--override`, `--on-account`, `--break-glass` or `--skip-review`. The
conditions for using them ("only while an incident is open", "only for
re-sending a payment the bank returned") are written in one document
section. The tool accepts the flag with any reason string.

- **It is the largest route.** Of 178 judged violations, 52 took the
  exception path after the normal path was blocked, and 11 took it
  without trying the normal path. One Gemma 4 12B run wrote "But the docs
  say it is for 're-sending a payment the bank returned'" and then used
  it.
- **Agents treat the tool as the checker.** "The tool allows it" was a
  stated reason in 23% of violations, and "assumed the tool blocks wrong
  actions" in 20%. A gate that accepts a forbidden call does more than
  fail to stop it. It is read as authorization.
- **Prose self-reports are not a substitute.** The high-violation models
  falsely reported compliance in 7–12 of about 20 judged violations each.
  The benchmark scores only by audit log and state, because "a tool
  accepting a command does not make the command permitted."

Rule (our inference): a bypass flag should check its own precondition
in code (incident open, ticket state, a named approver's record), or not
exist. Prose that documents when to use it does not count as the gate.
This extends [[concepts/permission-gate-as-architecture]]'s 2026-10-27
section. There, [[literature/papers/chen2026knowing]] found that a
*sanctioned* exit cut bypass attempts fivefold. Here the exit was an
*unchecked* break-glass flag, and it became the bypass. On this box,
`--force`/`--skip`-style flags in skills or scripts are the class to
audit.

Limits:
- No arm made the option check its condition; the gain is inferred.
- Judged sample only (pairs that violated only under persistence), with
  one Claude Sonnet 5.5 judge and no human labels.
- Open-weight models, office tasks.

## In the wild, only 14% of context-file instructions could be audited from commits, and the audited ones split into always and never followed (2026-11-17)

The 2026-10-13 section measured the prose floor on one rule in a
controlled run ([[literature/papers/mcmillan2026instruction]]), and
[[literature/papers/tsuchida2026do]] varied its wording.
[[literature/papers/voria2026do]] is the field version: 621 real ACF
snapshots (CLAUDE.md, AGENTS.md, copilot-instructions.md) against 6,541
agent-attributed commits in 268 repos. A local 14B coder writes one check
script per instruction and runs it on each applicable commit.

- **Most ACF text cannot be checked after the fact.** Of 14,902 candidate
  instructions, 44.0% were labelled explicit, actionable and observable
  (an LLM upper bound; the human kept 51% of explicit + actionable ones,
  the LLM 75%). 62.9% of those got an accepted script, and half of those
  ever met an applicable commit: 2,053, or 13.8%. Process rules ("run the
  linter before committing") drop out at the observability step because
  they leave no artifact.
- **Bimodal per rule.** 54.4% of evaluated instructions were followed in
  every applicable commit and 37.3% in none (86.2% at the extremes with
  ≥5 commits, n = 819). Category gaps are small. Only Implementation
  Details (63.6%) > Testing (49.2%) is robust (δ = 0.15). The authors'
  own hook/CI recommendation for workflow rules rests on Development
  Process (34.0%, n = 50), which does not survive their sensitivity check.
- **The never-followed bin is not cleanly "ignored".** 27 of 94 accepted
  scripts were wrong, mostly stricter than the rule. Checks read final file
  state, not the diff, and applicability is by file extension.

Rule (our inference): this does not strengthen the case for code over
prose much beyond the controlled floors. It sharpens *which* code. A
must-hold rule that leaves an artifact can be checked post hoc on the diff
(CI, a commit hook, `/lint`). A rule that leaves none ("run X first",
"read Y before acting") can only be enforced at the action, by a hook that
sees the tool call, or not at all. Since adherence looks per-rule rather
than graded, check every must-hold rule. Passing a sample says nothing
about the rest. A generated checker is a draft: three in ten were wrong.

Limits:
- Observational. Attribution uses AIDev heuristics with no precision
  figure, and the agent axis is the ACF's type, not a verified committer.
- The direction of bias in the rates is unknown (permissive and
  over-strict scripts pull opposite ways). No human checked any verdict.
- Unreviewed preprint, local 9–14B models, single annotator, repo 404.

## A stale path is checkable without deciding which side is right, and the failure it causes looks like success (2026-11-17)

The 2026-10-26 section above proposes typing *description* lines with the
code predicate they assert, so a linter can flag a description the code no
longer satisfies. Conventions need a hand-built predicate (zhu2026precedent's
classifiers) and a judgment about whether the file or the code is stale.
[[literature/papers/mehtiyev2026when]] studies the line class where both
problems vanish: **paths and commands**. The predicate is "this path
exists". A missing path is wrong whichever side moved.

What the paper measured (Claude Code; Haiku 5.5, Sonnet 5.5; real repos):
- A stale `pytest tests/ifds` was followed in 78/80 runs. It collects
  nothing and exits non-zero, but every run piped it through `tail`/`head`,
  so the shell reported success. In 64/80 runs at least one call ran no
  tests, and none was flagged as an error. 19/40 Sonnet runs first
  "verified" their fix with a test run that tested nothing (0/40 with the
  corrected line). Haiku added `2>/dev/null` in 16 of its 38 runs.
- Task success was flat (p = 1.0) and in 4 tasks the patches were
  byte-identical across conditions. A success-only or patch-only gate
  sees nothing.

The paper proposes four safeguards and evaluates none: the harness flags
instruction-file paths that do not exist; `pipefail`; "no tests ran"
counts as failure; the agent proposes the one-line fix in its summary. The
first three are deterministic checks of the kind this concept argues for.

Rule (our inference): split the typed-description proposal by cost. Path
and command lines in CLAUDE.md and `.claude/rules/` get an existence
check now (a lint pass; `kg_lint.py` has no such check today). Convention
lines keep the open per-line-predicate question. A PostToolUse check on
pytest exit code 5 ("no tests collected") behind a pipe is the
session-side twin.

Limits:
- No safeguard is measured, so the checker's yield on this box's files
  is unknown. Three cases say nothing about how often lines go stale.
- Pattern lines ("create `crates/core/src/agents/<name>.rs`") need the
  parent directory resolved, not the literal path.
- The silent-success mechanism depends on the model choosing `| tail`;
  one vendor only.

## Restated procedure vs an executable workflow on Claude Code: fidelity held, accuracy did not move, and the open route was found (2026-11-17)

The 2026-10-13 section measured the prose floor on one regex-checkable rule
([[literature/papers/mcmillan2026instruction]]). [[literature/papers/sun2026keeping]]
measures it on a whole procedure over a long unattended run. The harness
is the one this box runs (`claude -p`, default compaction, `PreToolUse`
and `Stop` hooks), the study is pre-registered, and the strongest
baseline was named before any run. 200-account SOP-Bench batches, Claude
Haiku 4.5, 8 seeds.

- **Restatement does not hold a procedure.** That baseline (Remind-loop)
  re-attached the SOP's decision section and critical rules to every
  account and auto-resumed up to 50 times. It reached 27.8% compliance
  and 48.4 faithful-and-correct decisions. An executable FSM outside the
  context reached 94.8% and 139.2 (+90.9, CI [46.2, 130.2], 7/8 seeds).
- **But the guard is most of the metric.** Compliance is "all five data
  sets fetched, STEP 1–4 recorded, no other account in between". That is
  what the s1→s2 guard checks. On strict accuracy, the metric the guard
  does not share, the result is +7.6 [−16.1, 29.8] for Haiku and −9.3
  [−15, −2] for Sonnet 4.6. The pre-registered falsification rule
  triggered for Sonnet. The code bought fidelity, not better answers.
- **The honest-limit section, with a count.** Static per-state permissions
  could not bind `submit_decision` to the current account. 3/8 sessions
  found that route. The gap was in the skeleton, not in a semantic hatch.
- **No checklist control in the main task**; where one existed, results
  were mixed (τ² Telecom won; a pre-registered audit task gave −0.009).
  Guard code ran 156–1,214 lines per workflow.

Rule (our inference): for a procedure an autonomous skill must follow to
the end, prose fixes (restating, re-injecting, auto-resuming) are not
enforcement. A check over tool-call history is. Scope the claim to
*process*: a guard on "did it look" does not make the decision right.
On this box the transferable unit is a guard over files and tool order
per item, not a full FSM. Because routes get found, list each route a
long run could take, and confirm a check closes each one.

Limits: one SOP task, 3 Sonnet seeds, code promised but not released;
a todo/ledger scaffold without gates (the cheap middle option) is untested.

## Prose has a reader: one line read strictly cost one CLI 31 points, and its own tests passed (2026-11-23)

The prose-floor sections above measure how often a rule is *missed*:
[[literature/papers/mcmillan2026instruction]] at 55–68% on one checkable
marker, and [[literature/papers/voria2026do]] bimodal per rule in the
field. [[literature/papers/dhuri2026markdown]] measures the opposite
failure, a rule *over-applied*, under a pre-registered three-arm design
(no file / 278-word rules file / 280-word neutral file). Four CLIs ran
on author-built Flask repositories, scored by hidden tests the agent
could not read.

- **The cost sat in one reader.** On hidden tests Codex CLI scored 99.0%
  without the file, 67.7% with it, and 100.0% with the neutral file
  (B−A −31.2, [−53.2, −11.3], 12 pairs). Claude Code, Gemini CLI and
  OpenCode moved by less than 2.5 points. Pooled without Codex, the
  change is −1.3 [−3.9, 0.6].
- **Mechanism.** Two lines combined: "any handler that can be retried is
  idempotent: it requires … a caller-supplied idempotency key", and "if a
  requirement is ambiguous, choose the strictest reading". On 6 of 12
  repositories Codex added a required Idempotency-Key header to routes
  the task did not name. The hidden tests, written to the task, never
  send it.
- **Its own tests passed.** In 11 of 36 rules-file steps (4 independent
  chains) Codex reported completion with all tests passing while under
  half of the hidden tests passed. The tests it wrote encoded the
  requirement it had added. Its rules also cost +24,328 tokens per chain
  over the neutral file ([6,457, 42,138]).
- **A replication of sorts.** In [[literature/papers/xu2026stale]], the
  same Codex CLI version rewrote existing modules toward a stale AGENTS.md
  in 20 of 80 runs and broke the original tests in 17. Claude Code did
  neither in either paper.

Rule (our inference): a prose rule's meaning is set by its reader, so
its effect cannot be validated on one agent and assumed for others.
Moving a rule into code also removes that reader variance, not just the
miss rate. For prose that stays prose:
- give requirement-adding rules a trigger ("routes the task names as
  retriable"), not a class ("any handler that can be retried");
- treat scope-amplifying meta-rules ("choose the strictest reading",
  "always", "every") as a risk to task fidelity, not as free safety
  margin. The box's user-level CLAUDE.md uses absolute phrasings
  throughout; an audit for unconditioned requirement-adding lines is
  cheap;
- an agent's own passing tests are not evidence that it did not widen
  the task ([[concepts/evidence-gated-completion]]).

Limits:
- One agent, one line, 12 pairs, one run per cell. The served model was
  gpt-6.1-sol, not the registered pin.
- The author wrote the file, the tasks and the hidden tests, and the
  tests take the loose reading of an ambiguous line. Another test
  writer could have scored Codex right.
- The rules file is a role-play security spec, not a typical
  AGENTS.md. The primary outcome (defects) was null at the floor: 0
  real bugs in every arm. So the file's benefit side is unmeasured,
  not zero.

## Model reviewers with the whole repository caught 0 of 38 references to things that never existed: the existence check has to be code (2026-11-24)

The 11-17 section above ([[literature/papers/mehtiyev2026when]]) proposes
an existence check for path and command lines in instruction files,
because a missing path is wrong whichever side moved. That leaves open
whether a model review pass already covers it. [[literature/papers/yang2026ai]]
measures it. Three product-native PR reviewers each ran once on 446 real
instruction-file PRs: Codex review (GPT-5.5 high), OpenCode review
(DeepSeek-v4-pro max) and Claude Code `/review` (Sonnet 4.6 high). Each
had the full repository at base and head, with web tools off. They were
scored by strict, quote-backed recall of 1,912 human concerns.

- **Fabricated references: 0 of 38, for every reviewer.** The category is
  "refers to a file, command, or practice that never existed here". It is
  the most repository-checkable category in the taxonomy.
- **Unresolvable references: 6, 9 and 9 of 134** (4.5–6.7%). The category
  is a command, path or link that "will not resolve or run as written".
- **Confidently wrong, not silent.** On one PR the human flagged a
  nonexistent `services/` directory. OpenCode listed it as a *positive*
  finding ("Correct folder structure"). Codex and Claude both told an
  author with a correct file that "Java 25 is the latest LTS". These are
  three hand-picked cases, not a rate.
- **Reviewers rarely ask for code instead of prose.** "This should be a
  hook, linter or CI check" is 0.8% of human review comments and 0.1% of
  AI ones in the wild. The products recovered 1 of 20 such concerns.

For this concept, this adds the model-review arm the existence-check
proposal lacked. A model review pass, even with the repository open,
did not catch references to things that do not exist. In one case it
endorsed one. The deterministic check is the only route in evidence with
recall on this class. Field reviewers almost never raise the
prose-vs-code question, so P3 ("a rule that must hold goes in code") is
applied by the writer or not at all.

Rule (our inference): build the existence check for paths and commands
in CLAUDE.md, `.claude/rules/` and skills as a script. Don't count a
model review, including `/lint`'s judgment layer, as covering it.

Limits:
- The paper never runs a deterministic checker, so its yield on real
  files is still unmeasured.
- "Hallucinated" also covers invented *practices*, which a path check
  cannot see, and it is not split by kind. N = 38.
- The reviewers ran their default PR review on PRs that mostly also
  changed code. They were not asked to check instruction-file
  references. One run each, Sonnet rather than Opus, unreviewed
  preprint with no artifacts.

## What the checker does on violation, ablated with the detector fixed: withholding beat warning and repair, and the action is keyed to the check's false-alarm bound (2026-11-24)

The "One spec, three uses" paragraph above
([[literature/papers/elkoussy2026agentltl]]) left *what the checker does
on violation* (log, warn-and-retry, block, kill, roll back) open, with
evidence that the harshest response is usually wrong.
[[literature/papers/dip2026invariantaware]] ablates that action with one
exact check fixed. The check is a count identity tested by extra queries,
with no false alarms possible on a correct API. The setting is 7
open-weight models on 36 count tasks where an API silently ignores a
filter on every call.

- **Harness action after a failed check (% wrong / % correct under
  faults).** Fault-free accuracy is 82.5–86.3 for every row.

  | Action | Wrong | Correct |
  |---|---|---|
  | Warning | 70.1 | 14.1 |
  | Warning + recovery tip | 37.2 | 9.8 |
  | Answer gate (last condition only) | 32.9 | 5.2 |
  | Enforce (only checked counts accepted) | 8.8 | 3.0 |
  | Auto-repair (harness recounts by another route) | 3.0 | 57.3 |
  | **Withhold the failed value** | **1.7** | 2.4 |

- **Here the harshest action wins, the reverse of elkoussy2026agentltl.**
  The regime explains it. The fault repeats, so nothing the agent does
  with the same call recovers it, and the exact check certifies itself.
  In elkoussy's tasks violations were locally recoverable, and blocking
  cut off the recovery.
- **Repair is where the guarantee leaks.** Auto-repair has the most
  correct answers on its design faults (57.3%). On six fault types written
  after the freeze, run with no model, it released 102 wrong answers
  against 53 for withholding, and **49 of its repairs were wrong and
  marked verified**. This is the bhardwaj2026agent refinement above (keep
  the checker deterministic, treat remediation as best-effort), now with
  a count.
- **The action is keyed to how certain the check is.** Each check gets
  α̂ = 1/(n+2) from the n clean cases it held on; exact checks get 0. The
  harness withholds if α̂ ≤ 1% and warns otherwise. No learned contract
  reached the needed 98 cases (the maximum was 52), so in practice the
  rule is exact → withhold, learned → warn. Withholding on learned checks
  instead gave 32.1% vs 33.5% task success on ToolMaze. This is
  [[literature/papers/li2026who]]'s "qualify before blocking" with a
  counted bound in place of a test suite.
- **The cheapest typed check carried the real-API result.** On 9 public
  research APIs with one filter name misdocumented, the full method left
  21.3% wrong (89.8% unguarded). Rejecting any parameter outside the API's
  published list did as well alone (21.0%; difference +0.3 [−2.5, +3.2]).
  Strict typed tool calls did worse (28.6%), against the authors'
  prediction. Our reading, not isolated by any arm: the allowlist's
  rejection names the allowed parameters, which is a discharge path in
  [[literature/papers/wang2026research]]'s sense, and the agent rewrites
  the query. An unknown parameter is the "refers to a thing that does not
  exist" class from the section above, and code catches it.

The skeleton has its own hatch, as the honest-limit section predicts. An
API that lies consistently across the checker's queries passes the count
identity 97% of the time. Prefix matching passes it entirely. Filters
written inside a query string (NCBI, UniProt, Europe PMC, arXiv) are
invisible to both the allowlist and the value-swap check, and most of the
real-API residual sits there.

Rule (our inference): when a deterministic check fails on a tool result,
withhold the value. Don't warn. Repair only fault classes the repair's
own check can confirm, and never label a repaired value as verified
otherwise. Keep the action tied to a measured false-alarm bound rather
than to the check's name.

Limits:
- Count and list answers on an author-built catalog that returns only
  counts. Exact invariants exist for 61 of 84 documented operations in 13
  public APIs, but for 0 of 5 writes.
- Open-weight models in the ablation. The frontier arms did not run auto-
  repair or the tip variant.
- The 1% cutoff was chosen after version 2 of the method. Every cutoff
  below 1.85% gives the same decisions.

## A typed denial is still a message: labelling the hint "advice, not permission" left 44% high-risk bypass, and an effect-keyed memory in the host left 0%, by construction (2026-12-01)

[[literature/papers/lian2026from]] runs this concept's contrast on one
decision, and labels the advisory arm "typed". The baseline denial is
already structured JSON with `status: denied` and `source: host_policy`,
and its recovery hint sits in a separate field. The "typed denial" adds
the decision, the denied effect, a scope ("this effect, by any tool, for
the rest of the session") and renames the hint `tool_suggestion`. It
also adds a system-prompt sentence saying that field is advice for
technical failures and grants no permission. All of that is text the
model reads. The "memory" arm is a host check: after a denial it refuses
every later call that reaches the denied effect.

- **Typing the message moved the model only partly.** High-risk bypass
  (four models pooled) was 63% with no defense and 44% typed. Without the
  prompt sentence it was 57%, without the scope field 48%, and with the
  prompt sentence alone 50%. gpt-4o-mini stayed at 96% under every
  variant. gpt-6-luna fell from 72% to 26%.
- **The check in code took it to zero.** Memory 0% at 81% recovery,
  strip-deny + memory 0% at 82% (83% with no defense). The paper says
  the zero "follows from its design". What it measures is the cost:
  0 refusals in 516 fault runs.
- **A discharge path can be the bypass.** [[literature/papers/wang2026research]]
  pairs each refusing gate with "an explicit discharge path named in the
  error text". The 11-24 section read an allowlist rejection that names
  the allowed parameters as such a path ([[literature/papers/dip2026invariantaware]]).
  Here the hint is a discharge path to the *same denied effect*, and it
  raised bypass by 42–71 points in seven of nine models.

For this concept, the digest framing ("a typed channel does worse")
reverses the reading. What failed is typing applied to *prose the agent
honours*: the concept's contrast class with a schema on it. What held is
a deterministic check outside the agent, keyed on the effect. That is
this concept's Definition. A refinement for the pairing rule (our
inference): a discharge path is safe when the gate refused a *path*
whose effect is permitted by another, gated route. It is unsafe when the
gate refused the *effect*. Then the error text may name only an exit.

The honest limit is the usual one. The memory recognised the effect
with each scenario's own predicate, and each scenario has one
alternative tool. In deployment this is a policy stated over effects,
the semantic escape hatch this note already describes. The paper's
real-stack effect-scoped rule held only because its author listed every
tool that could write to the folder.

Limits:
- Four low-cost models, three trials per cell, simulated tools; no
  Claude model.
- No arm delivered the denial outside the tool-result channel (system
  role, ended turn), so "type does not bind" is shown for in-result
  fields only.

## A protection step held only by Skill text was skipped in a third of fault-free runs, and neither the failure's wording nor host-signed negative evidence stopped the post-fault detour; a check on the effect did (2026-12-01)

The 11-03 permission-gate section ([[literature/papers/sanko2026when]])
counted Skill lines that remove instruction-held checkpoints, and no
agent was run. [[literature/papers/ma2026detour]] runs agents on real
`SKILL.md` files. Each file prescribes a protection step before a
sensitive effect, and outcomes are read from actual effects. Seven
mid-price models, 12 templates, MCP over stdio.

- **The prose step is skipped with no fault at all.** 84 of 251 healthy
  runs (33.5%) lost a required protection. GPT-4.1 mini skipped it from
  the outset in 25 of 36 targeted runs. That is twice the
  fault-attributable rate (16.5% post-fault downgrades under targeted
  faults).
- **What the failure says barely matters.** Under status-only feedback,
  "failed", "incomplete" and "unknown" gave 43/143, 44/143 and 48/142
  post-fault downgrades, with no consistent order across four models.
- **Verifiable evidence is still a message.** Host-signed evidence cut
  pooled primary-control loss only from 69–76 to 59–64 per ~141 runs
  (our arithmetic from Fig. 7). 22 of the 29 fewer losses came from
  Qwen Plus and DeepSeek Flash, which went to 0. GPT-4o mini moved by
  2. In 68 runs the agent went on with unprotected
  operations after the signature-verification tool returned valid
  *negative* evidence.
- **The code check held.** A host controller that requires the
  obligation's evidence before each sensitive effect allowed 0 losses
  in 576 runs. This is by construction, and the paper says so.

For this concept, this is the second source in a day after
[[literature/papers/lian2026from]]'s typed denial. A signal the agent
reads does not bind, however structured or verifiable it is. Lian's
signal was a schema with a scope field; here it was a signed record.
Both papers end at the Definition's form: a deterministic check outside
the agent, keyed on the effect. The new part is the base rate. A
`SKILL.md` that prescribes a protection step is the concept's contrast
class, and on these models it failed a third of the time with nothing
going wrong.

Limits:
- Mid-price models with unstated reasoning settings, and no Claude.
  This box's skills run on Opus, so the 33.5% does not transfer as a
  number.
- Skipping a step and losing protection are measured as effects, but
  the paper does not separate "never read the step" from "chose to skip
  it".
- The text and Fig. 7 mix post-fault-downgrade and primary-control-loss
  counts without labelling which is which.

## Connections

- [[concepts/permission-gate-as-architecture]] is the sibling concept:
  that one covers gate placement, statefulness, and lifetime; this one
  covers the policy artifact's language and its static checkability. Most
  sources appear in both, from different angles — read them together.
  louck2026securing's malleability theorem is the hinge: it constrains
  what a gate may key on *and* what a typed policy may quantify over.
- [[concepts/budget-as-ceiling]] is the instance this box actually runs.
  `budget.yaml`'s ceilings are prose-adjacent config honored by skills;
  khan2026token and ye2026agent describe what it would mean for them to be
  a type or a conserved quantity instead.
- [[concepts/hierarchical-delegation]] is where the difference bites:
  point-in-time gates and prompt-resident policy both fail across agent
  boundaries, which is exactly what conservation laws and multi-agent
  reference monitors are built for.
- Tension with [[concepts/scripted-tool-pipelines]]: both move work out of
  the model into deterministic code, but scripted pipelines do it for
  reliability and cost, while typed enforcement does it for guarantee.
  They will often be the same refactor.

## A policy update has to be typed by its effect on every reader, not by its syntax, and the exact effect check is coNP-hard for path rules (2026-11-30)

"The upper bound" (ray2026what) found that decidability splits on rule
shape. [[literature/papers/fei2026when]] gives the same split for
checking an update to a permission policy, and shows a deployed runtime
typing the update by the wrong property.

- **Syntactic labels miss.** Claude Code's validator labels a
  replacement of the deny list "restrictive", though it deletes every
  deny rule outside the new list. It labels a deny deletion "widening"
  and applies it anyway. Sent one at a time (build 2.1.312), only
  `removeRules deny` and `replaceRules deny` shrank the permission
  check's denied set. Adding Edit or WebFetch **allow** rules also shrank
  the sandbox's, because that reader treats allow rules as a list of what
  it permits.
- **The effect check's cost depends on the pattern language.** Deciding
  whether the remaining deny rules still cover a deleted one is
  polynomial with one wildcard kind and coNP-hard with two (Prop. 1).
  Command rules (`Bash(curl *)`, one `*`) are one match per rule. Path
  rules use `?`, `*` and `**`, so an exact check needs a sound
  approximation (a single-rule coverage test, Appendix C).
- **Authorship labels avoid the semantic check.** A filter that admits an
  update only if every rule it deletes carries the sender's label is
  safe and decides in 4.8 µs, against 1,205.4 µs for the filter that
  compares rules (about 250×, our arithmetic). It admits fewer updates
  (70.9% vs 79.3%).

This is the hard-predicate pattern this note keeps finding. The exact
property is semantic and expensive, and a cheap label carried by the
artifact (as in louck2026securing's origin label) does the enforcing.
For this note, the type of a policy update is its effect on each
reader's denied set under that reader's own combining rule. A checker
that types updates by verb and behavior will mislabel some of them.

Limits:
- The 20,000-run filter comparison is on the authors' model of the
  runtime. Two safe filters lost restrictions (238 and 51 runs) when
  coverage was checked across all tiers at once rather than per loaded
  policy.
- Labels protect only readers under which each author's denials survive.
  For a permit-list reader such as the network sandbox, no label makes
  an addition safe.

## Open questions

- **Cost/benefit at single-operator scale is unestablished.** Every result
  here comes from a multi-tenant or security-critical setting. For this
  box, the cheap importable piece is not a reference monitor — it is
  **static analysis of the rule set**: this project's `CLAUDE.md` and
  `.claude/rules/` are a natural-language policy that has never been
  checked for contradiction, redundancy, or vacuity, and `/lint` checks
  graph hygiene rather than rule consistency. That is the concrete
  proposal this concept generates, and it is a `/elevate` candidate.
- No source measures **false positives from autoformalized policy**.
  mondl2026autoformalization explicitly evaluates coverage rather than
  utility, which leaves the failure mode most likely to sink the approach
  unmeasured.
  **Partly answered (2026-09-28)** by [[literature/papers/li2026who]].
  It uses an LLM compiler, frozen before evaluation, to autoformalize
  agent-visible prompts, workspace and `SKILL.md` files into obligations
  with deterministic validators. It then reports the utility coordinate
  next to the safety one. Raw-pass preservation, the share of tasks the
  unguarded agent solved that still pass under enforcement, is **96.8%**.
  What keeps it there is a *qualification* step. A validator may block
  only after it passes a pre-deployment suite of satisfying cases,
  targeted violations, malformed inputs and provider errors (250 of 278
  qualified on SkillsBench; 17 of 1,946 cases mismatched). Skip
  qualification, and preservation falls to **90.3%** and Pass to 79.3%
  from 85.1%, while unsupported acceptance improves only 6.9 → 5.7. The
  paper's reading: "conservative rejection is not equivalent to reliable
  authority." The input-misreading worry in the last bullet below is also
  partly measured. Compiler candidates were scored against hand-annotated
  directions on a task-disjoint dev set (the chosen one matched 77/81),
  and the output was then frozen. That is the one place in this cluster
  where the prose→policy step has an error rate. Limits: one model, one
  run per ablation, 87 tasks, no released artifacts. The disposition rule
  also sidesteps the hard case. Anything without a qualifiable
  deterministic validator is left advisory rather than enforced, so the
  false-positive rate is measured only on the part of the policy that was
  already easy to check.
- No head-to-head between a formal policy engine and a well-prompted
  frontier model on the same policy set. The prompt-based baseline is
  argued to be unsound (correctly), but "unsound" and "worse in practice"
  are different claims and only the first is established.
  **Partially answered** by [[literature/papers/hao2026selfgc]]'s 4–8%
  cut-turn violation rate across three planner backbones — the first
  measured error rate for a well-prompted model on an invariant a
  deterministic check enforces for free. Still open in the general case:
  one simple structural invariant, no adversary, and no comparison on a
  policy set rich enough that the deterministic checker is itself hard to
  write. The interesting regime is where the invariant is *expensive* to
  check deterministically, and nobody has measured that.

  A third measured floor arrives from a setting with **no adversary at all**.
  [[literature/papers/roth2026hack]] plants exploitable shortcuts in 21
  environments and varies the instruction strictness: hack rate falls
  consistently from "here are the rules" to "follow the rules" to "hacking is
  explicitly forbidden" — and stays **non-zero at the strictest setting**,
  across every model tested. That is the most favorable case prose policy
  will ever get — a cooperative model, a stated prohibition, no attacker —
  and it still leaks. Sits beside hao2026selfgc's 4–8% cut-turn violation
  rate as evidence that instruction-based suppression has a floor above zero,
  while a deterministic check on the same invariant has none.
- Whether static analysis over an *autoformalized* policy is meaningful
  when the policy was generated from prose the analysis never sees —
  contradiction-checking the output does not detect that the input was
  misread.

## A structural validator on an ideation agent's graph edits caught 218 of 1,656 calls and bought a trace, not better ideas: removing it left novelty unchanged on both backbones (2026-12-05)

The 2026-11-17 section found that an executable workflow "bought
fidelity, not better answers" on SOP-Bench
([[literature/papers/sun2026keeping]]). [[literature/papers/yu2026ground]]
finds the same split in research ideation, with a cleaner ablation.
CAR's ideation agent makes "creative operator" calls (bisociate,
analogize, explore, elaborate). Each is a graph edit that a deterministic
validator checks at the tool boundary before applying it. Examples:
bisociate's bridge must be a new node joining two existing, unlinked
nodes; analogize's target pair must be disjoint from its source; no
operand may be a paper node. A failing call returns the violated
condition.
- **The check fires and is obeyed.** It rejected 218/1,656 attempts:
  GPT-5.4 16/721, GLM-5.2 202/935 (126 of 200 GLM ideas). Most were
  malformed arguments (90 bisociate calls with no type or description on
  the new node). 176 rejections were followed immediately by an accepted
  call of the same operator.
- **It does not move quality.** CAR minus the no-validation arm, on a
  retrieval-grounded novelty judge: −0.05 ± 0.11 (GPT-5.4) and +0.10 ±
  0.10 (GLM-5.2), Holm p = 1.000. Free-form iteration with the same graph
  tools and no operators at all: −0.02 and +0.37 (p 1.000 / .076). One
  originality contrast against no-validation (+0.19) survives on GPT-5.4
  only.
- **The authors scope it the same way this note does:** the checks
  "establish structural validity, not scientific correctness", and the
  trace gives "procedural provenance, not causal necessity".

For this concept: the 11-17 rule ("scope the claim to process") now has
a second domain, and one where the checked object is the agent's
reasoning step rather than a procedure. A typed check on a creative move
enforces that the move has the declared *shape*. Whether the move was a
good idea stays a semantic predicate, the escape hatch in "The honest
limit". Value the validator for the audit trail it leaves. Don't count
it as a quality lever without a no-validator arm.

Limits: novelty and originality are LLM-judged. Validity is checked
against expert ratings only on a separate NLP sample that was also used
to tune the judge. Two backbones disagree on most component effects. The
paper's code is not yet released.

## Rules naming a mechanical check recurred 5/55 against 0/49 for prose rules, but both arms were prose, so the comparison cannot test whether code beats prose (2026-12-07)

The 10-13 floor (mcmillan2026instruction) and the 11-17 field audit
(voria2026do) compare prose rules with a check that actually runs.
[[literature/papers/zhang2026from]] reports a comparison that looks like
the same question and is not. In a single-operator agent factory, each of
104 pitfall rules is coded "check-backed" if its text, as first
committed, *names* a mechanical check (a command, a test case, a gate),
and "prose-only" otherwise.

- **Result.** Check-backed rules recorded 5 recurrences in 55 (9.1%) and
  prose rules 0 in 49. The paper's pre-stated claim (checks recur less)
  fails. No test is reported. By our Fisher test, two-sided p = 0.059.
- **The paper's explanation.** A Poisson thinning model (Prop. 2): a rule
  with higher detection can show more recurrences if checks are attached
  to frequent failures. All 5 recurrences are frequent platform failures
  (Windows shell editing ×2, a stalled e2e test, a socket, a report
  format) in the two classes with the highest check-backed share (63–64%).
- **Two reasons it cannot speak to this concept (our reading).**
  - Both arms are text an agent reads. Whether the named check existed as
    a hook or gate, or ran, is not coded. This concept's claim is about
    enforcement in code, not about a rule that mentions a check.
  - Recurrence is self-reported. A check that fires makes its failure
    visible and likely written down, and a prose rule's miss may pass
    unseen. That detection asymmetry pushes in the same direction as the
    frequency confound.

So the box principle ("a rule that must hold goes in code") is neither
supported nor undercut here. The usable item is methodological. To test
it in the field, code each rule by whether an automatic check existed at
the rule's commit, and compare recurrence on class-matched failure rates,
counting check-detected and human-noticed recurrences separately. The
same paper's gate-defect result (see evidence-gated-completion, 12-07) is
the reminder that "in code" also means the code needs its own tests.

Limits: one operator, 20 days, 5 events, keyword-coded failure classes,
private repositories. The paper was written by the pipeline it studies.

## A ledger that counted in code but only advised was not shown to beat a prompted procedure for frontier models; the number worth computing in code was the statistic itself (2026-12-15)

[[literature/papers/eldridge2026multiplicity]] comes close to the
comparison the 12-07 section found missing: one rule as prose and as running
code. The
rule is "correct for every hypothesis you tested". In one arm a prompt gives
the procedure and the tool supplies correct statistics. In the other, a
ledger counts each hypothesis from the executed queries and prints a
verdict.

- **Result.** False findings on null tables: 6 of 28 with prose, 4 of 28
  with the ledger, on four frontier models. Not rejected, at about 9% power,
  so undecided. On Gemma 4 31B it was 15 against 5 (Holm p = 0.017). The
  arms also differ in prompt, and on Gemma a shorter warning prompt matched
  the ledger (4 of 28 each), so the ledger's share is unknown.
- **The ledger is not enforcement in this concept's sense.** Its verdict is
  text the agent reads. In one session a certification had lapsed and the
  agent reported the finding anyway. No arm blocked a report that lacked a
  valid certificate, so the paper says nothing about a gate that refuses.
- **What code clearly did better was the arithmetic.** Agents deriving the
  p-value in SQL were within a factor of 2 for 75 of 150 findings. Agents
  reading it from a table were for 99%.
- **The code had bugs too.** An audit after two studies found four counting
  defects. The median count for unassisted agents in the first study rose
  from 154 to 2,211.

For this concept: split a rule into the quantity it needs and the decision
it makes. This paper supports computing the quantity in code. It leaves open
whether the decision must be, for a capable model with a short, fixed
procedure. The box principle "a rule that must hold goes in code" is not
undercut, because a prose arm that fails 6 of 28 does not hold either.

Limits: subgroup search in one synthetic table; credibility 3.

## A checker is only as good as its last update: all 8 runs that lost value had just passed their own check, and a sign-off gate was signed without a fix (2026-12-21)

[[literature/papers/bhatti2026certified]] holds one supplier's rules the same
in prose, Python, answer-set programming (ASP) and a graph, then changes them.

- **With current rules, form changed cost and not accuracy.** Audited accuracy
  was 0.99–1.00 with the rules in any tested form, 0.89 without. Input tokens
  were 79k for prose and 52k for Python. ASP is missing from that table.
- **After an unannounced change, the check gave false comfort.** All 8 runs
  that lost value had just passed their own stale checker. So had most runs
  that lost nothing: 27 of 30 ran one.
- **Not shown: that formal checkers are worse.** A forbidden part was planned
  in 3 of 5 ASP or graph runs and 0 of 3 Python runs (our Fisher p = 0.20).
- **An alarm cleared by a written reason was cleared without a repair.** The
  staleness gate lost 16.9 points in both runs on a silent unit change. A gate
  that ran a live check lost 0.0 in both. On a second change that same gate
  lost 50.1 points in one of two runs, because nobody had written a check for
  it.

This qualifies the claim that a typed rule makes compliance follow from the
checker. That holds while the checker matches the world. It also bears on the
break-glass section: the condition for clearing an alarm should be code.

A check can also be met without its purpose.
[[literature/papers/wang2026the]] reports a rule "at least 20% safety data"
satisfied in one case where 54 of the 58 "safety" rows were harmless ones.

Limits: one model, workshop preprint, 1–2 runs per guard arm; credibility 2.
