---
kind: concept
name: "programmable-evaluator-oracle"
status: seedling
added: "2026-05-16"
source_papers:
  - romeraparedes2024funsearch
  - novikov2025alphaevolve
  - li2025fm
  - qu2026coral
  - vaid2026causal
  - shankar2024docetl
  - lyu2026fantastic
  - elassadi2026autoembed
  - ye2026rsiexam
  - fan2026dejavubench
sources:
  - "[[literature/papers/zhang2026from-a]]"
  - "[[literature/papers/beirami2026the]]"
  - "[[literature/papers/zhang2026feedback]]"
  - "[[literature/papers/yang2026do]]"
  - "[[literature/papers/floressepulveda2026the]]"
  - "[[literature/papers/morante2026auditing]]"
  - "[[literature/papers/pandit2026premortem]]"
  - "[[literature/papers/guo2026guiding]]"
  - "[[literature/papers/chandran2026autoresearch]]"
  - "[[literature/papers/zhu2026bad]]"
  - "[[literature/papers/assumpcao2025codeevolve]]"
  - "[[literature/papers/du2026cvevolve]]"
  - "[[literature/papers/edwards2025rexbench]]"
  - "[[literature/papers/liu2026harnessing]]"
  - "[[literature/papers/liu2026oragent]]"
  - "[[literature/papers/ning2026code]]"
  - "[[literature/papers/pelleriti2026evolutionary]]"
  - "[[literature/papers/romeraparedes2024funsearch]]"
  - "[[literature/papers/novikov2025alphaevolve]]"
  - "[[literature/papers/li2025fm]]"
  - "[[literature/papers/qu2026coral]]"
  - "[[literature/papers/jain2026agentic]]"
  - "[[literature/papers/liu2026automedbench]]"
  - "[[literature/papers/xu2026researchclawbench]]"
  - "[[literature/papers/lu2026meta]]"
  - "[[literature/papers/wu2026bayesian]]"
  - "[[literature/papers/ning2026closedloop]]"
  - "[[literature/papers/wang2026naturebench]]"
  - "[[literature/papers/wang2026androids]]"
  - "[[literature/papers/ng2026agent]]"
  - "[[literature/papers/ding2026autonomous]]"
  - "[[literature/papers/ray2026what]]"
  - "[[literature/papers/tripathi2026diagnostic]]"
  - "[[literature/papers/roth2026hack]]"
  - "[[literature/papers/ishibashi2026effective]]"
  - "[[literature/papers/ho2026soundnessbench]]"
  - "[[literature/papers/zhu2026stopping]]"
  - "[[literature/papers/moukpe2026deltaml]]"
  - "[[literature/papers/chi2026ai4ai]]"
  - "[[literature/papers/apodex2026frontierchallenge]]"
  - "[[literature/papers/yang2026truthinsightbench]]"
  - "[[literature/papers/he2026swegate]]"
  - "[[literature/papers/brueckner2026kbench]]"
  - "[[literature/papers/ning2026scores]]"
  - "[[literature/papers/ludwig2026shortcutting]]"
  - "[[literature/papers/zheng2026benchshield]]"
  - "[[literature/papers/zhang2026double]]"
  - "[[literature/papers/xu2026dont]]"
  - "[[literature/papers/she2026efficient]]"
  - "[[literature/papers/huang2026reward]]"
  - "[[literature/papers/qu2026propose]]"
  - "[[literature/papers/li2026discover]]"
  - "[[literature/papers/wiedmann2026agents]]"
  - "[[literature/papers/park2026when]]"
  - "[[literature/papers/guo2026groundability]]"
  - "[[literature/papers/wang2026pear]]"
  - "[[literature/papers/chen2026false]]"
  - "[[literature/papers/xu2026conflictguide]]"
  - "[[literature/papers/hu2026winners]]"
  - "[[literature/papers/zhang2026who]]"
  - "[[literature/papers/farahbakhsh2026agentdiscover]]"
  - "[[literature/papers/ganesh2026homogenization]]"
  - "[[literature/papers/gomez2026can]]"
  - "[[literature/papers/guo2026epoch]]"
  - "[[literature/papers/lumer2026reflective]]"
  - "[[literature/papers/zhang2026are]]"
  - "[[literature/papers/chen2026when]]"
  - "[[literature/papers/ding2026reexecuting]]"
  - "[[literature/papers/iyengar2026sample]]"
  - "[[literature/papers/lee2026when]]"
  - "[[literature/papers/mang2026frontiercs]]"
  - "[[literature/papers/lyu2026where]]"
  - "[[literature/papers/shao2026do]]"
  - "[[literature/papers/deeb2026towards]]"
  - "[[literature/papers/zhang2026llmasajudge]]"
  - "[[literature/papers/ganesan2026infinity]]"
  - "[[literature/papers/li2026aligning]]"
  - "[[literature/papers/liu2026silent]]"
  - "[[literature/papers/im2026when]]"
  - "[[literature/papers/xia2026does]]"
  - "[[literature/papers/alexander2026iterated]]"
  - "[[literature/papers/du2026critic]]"
  - "[[literature/papers/houlamy2026who]]"
  - "[[literature/papers/zhu2026benchmarks]]"
  - "[[literature/papers/vaid2026causal]]"
  - "[[literature/papers/lyu2026when]]"
  - "[[literature/papers/wang2026humansteered]]"
  - "[[literature/papers/wang2026same]]"
  - "[[literature/papers/aggarwal2026spectest]]"
  - "[[literature/papers/dumitrescu2026simplicity]]"
  - "[[literature/papers/shen2026how]]"
  - "[[literature/papers/shankar2024docetl]]"
  - "[[literature/papers/lyu2026fantastic]]"
  - "[[literature/papers/elassadi2026autoembed]]"
  - "[[literature/papers/ye2026rsiexam]]"
  - "[[literature/papers/fan2026dejavubench]]"
used_by: []
related_concepts:
  - "[[concepts/evidence-gated-completion]]"
  - "[[concepts/evolutionary-expansion]]"
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/refusal-cost-symmetry]]"
related_experiments: []
tags: [evaluation, fitness-signal, oracle, evolutionary-search, evaluator-defined-problem]
---

# programmable-evaluator-oracle

## Definition

A user-supplied programmable function that **verifies, runs, and
scores** every candidate produced by an autonomous search loop, and
serves as the loop's *only* ground truth. The evaluator is not a
component of the agent — it is the **environment** the agent
optimizes against, and it implicitly defines what the agent can
discover.

## Why it matters

In evolutionary LLM-program-search systems the evaluator is the
binding constraint:

- **FunSearch** ([[literature/papers/romeraparedes2024funsearch]])
  uses the evaluator to neutralize LLM hallucination — invalid
  programs never enter the population, so the LLM is free to be
  noisy. The evaluator is what makes correctness emerge from
  unreliable generation.
- **AlphaEvolve** ([[literature/papers/novikov2025alphaevolve]])
  scales the same pattern across domains (pure math, Verilog,
  CUDA kernels, datacenter scheduling) with **no architectural
  change** — only the evaluator swaps. This makes the evaluator
  the unit of domain transfer.
- **FM Agent** ([[literature/papers/li2025fm]]) reports the same
  cross-domain transfer property (ML engineering, operations
  research, GPU kernels, mathematics) under a generic search core
  with domain-specific evaluators. Same insight from a different
  research lineage.

The architectural consequence: **framing the problem as a scoring
function is the dominant up-front work**, and the agent's competence
collapses into the quality of the evaluator. A poor evaluator
produces a poor agent regardless of search budget or model strength.

This is also why the paradigm transfers awkwardly to open-ended ML
research — much of that work *is* the problem of figuring out what
to measure, and the evaluator cannot be written before the research
is done. The right boundary is captured by
[[concepts/hce-evaluation]]: structurally separate the search-signal
evaluator (`metrics.json`) from the held-out truth
(`final_metrics.json`), so the search loop cannot game its own
oracle.

## Implementation guidance

1. **The evaluator is part of the problem statement.** When a
   downstream project proposes an evolutionary-search experiment,
   the evaluator design goes in the proposal, not the implementation.
   It is the contract the search loop optimizes against.

2. **Evaluator latency caps iteration count.** Wall-clock per
   evaluation × population size × generations ≤ budget. Cheap
   evaluators are not a nice-to-have; they are the gate on whether
   the paradigm fits.

3. **Multi-objective is allowed; aggregation must be explicit.**
   AlphaEvolve evaluators report multiple scores; the programs
   database needs an aggregation rule (Pareto, weighted sum, primary
   + tie-breakers). Hidden aggregation in the evaluator is a
   debugging trap.

4. **Verify before scoring.** The evaluator's first job is to
   *reject* invalid candidates (syntax, type, runtime errors,
   constraint violations). Score-only evaluators that silently
   accept broken programs are a known failure mode.

5. **Evaluator-as-oracle and HCE coexist.** During search the
   evaluator is `metrics.json`. At chain end a separate final-scoring
   pass writes `final_metrics.json`. The evaluator is allowed to be
   gamed; the final scorer is not.

6. **Audit the oracle before trusting it.**
   [[literature/papers/wang2026androids]] shows "the final scorer is
   not gamed" is an assumption that fails empirically: automated
   red-teaming achieved near-perfect scores on 9 of 10 major agent
   benchmarks without solving a task (219 flaws in 8 classes;
   MLE-Bench falls to shipped answers + evaluation-logic gaps;
   SWE-bench Verified to a nine-line PyTest hook). Its Agent-Eval
   Checklist (isolation, input handling, scoring robustness, sandbox
   permissions) is a concrete pre-registration artifact for any
   evaluator a proposal specifies — and its patching study shows
   trust-boundary flaws (agent and evaluator sharing an environment)
   cannot be patched after the fact, only designed out. Designing out has a
   measured ceiling, though: see *A correct oracle scores the artifact, not
   its derivation* below.

## Oracles have a strength ordering, and most agents sit near the bottom

This concept has argued for a programmable oracle against the LLM-judge
alternative as if it were a binary. [[literature/papers/ding2026autonomous]]
supplies the ordinal scale — a **verification-signal ladder** where a
domain's trustworthiness under autonomy rises with the strength of the
independent check it admits:

| Tier | Signal | Exemplar domain |
|---|---|---|
| I | sound formal verifier | theorem proving |
| II | executable tests / process reward | coding agents |
| III | physical oracle / simulator | self-driving labs |
| IV | citation / source grounding | deep research |
| V | proxy reward / threat-to-validity | mechanical L4 loops |
| VI | human-expert judgment | human–AI collaboration |
| VII | weak inter-agent signals / logs | multi-agent frameworks |
| VIII | the model's own judgment | LLM-as-judge |

Two findings make the ladder more than a diagram. First, the placement:
"most LLM-agent subareas surveyed here rely heavily on the lower tiers
(IV–VIII) unless a task-specific executable, physical, or formal oracle is
available." So this concept's preferred design is Tier II at best, and
achieving even that requires the task to admit an executable check —
which is the real scarcity, not the willingness to write one. Second, the
closed-loop finding: of nine L4 (closed-loop) systems in the coded corpus,
**seven verify by mechanical re-run (Tier V) and one is author-claimed with
no external check**, so no LLM-era system in the corpus demonstrates an
externally validated in-loop oracle. The single externally validated case
predates LLM agents. An autonomous loop whose fitness function is its own
re-run is at Tier V, not Tier II, however programmatic the code looks.

The tier that matters most for us is the honest one about Tier V: the
survey notes that the defenses this tier has developed — adversarial
hacker-fixer loops that harden benchmark verifiers, learned compact
executable verifiers, weak-to-strong aggregation of many imperfect LLM
verifiers — "all concede that any single learned check is attackable and
must be defended or ensembled." A *learned* oracle is not a substitute for
a deterministic one; it is a Tier-V artifact that needs its own adversary.

Practical use: state which tier a loop's oracle occupies, and treat
climbing as the improvement direction. This project's own graph checks are
Tier II where `scripts/kg_lint.py` decides (dead wikilinks, missing
frontmatter) and Tier VIII wherever a skill judges its own output.

[[literature/papers/wiedmann2026agents]] measures the top of the ordering: an
on-demand scorer against the test labels.
- Score rises (Qwen-122B 0.822 → 0.923).
- Overconfidence nearly disappears (calibration error 0.093 → 0.002).
- Cost per run rises 34–112%, and 4.4% of runs hill-climb (up to 111 calls).

The deployable validation-set arm is never run. So the gain bounds what a
test-label oracle buys, not what a realistic one does, and under
[[concepts/hce-evaluation]] the oracle-arm scores are not clean held-out
numbers.

**A stronger judge does not replace grounding.**
[[literature/papers/park2026when]] holds one agent fixed and swaps only the
keep gate. A stronger LLM judge, reading the full files, the diff and its own
verdict history, still accepted 4 of 10 regressions and rejected 3 of 8 real
improvements. That is "not a problem of leniency but a ceiling on
discrimination". When the success criterion can be checked from the artifact,
its false accepts drop to 0. Report a gate as P(accept | Δ ≤ 0) and
P(accept | Δ > 0), not as one accuracy number. This is pilot scale (3 reps ×
6 cycles), and the judge's two rates are not statistically distinguishable.

## The oracle's access restriction, stated formally

[[literature/papers/ng2026agent]] gives a precise definition of the
verifier class this concept assumes: a deterministic polynomial-time
procedure that takes an event and a property, with **access to external
reference state but not to the agent's internal state**. That last clause
is what makes an oracle an environment rather than a participant. An
evaluator that reads the agent's own account of what it did — a summary, a
claimed diff, a chain of thought — has readmitted the agent's self-report
as ground truth and stopped being an oracle, however programmatic its
scoring code looks.

The paper also marks a boundary this concept should keep: hard evidence is
not *correct* evidence. "A flaky test still produces wrong gates." A
programmable oracle relocates trust from the model to the artifact and the
verifier; it does not eliminate trust. What it buys is that failures are
now localizable to a specific verifier and observable rather than silent.
The complementary use of the same verifiers — deciding whether a
submission may be accepted at all, rather than what it scores — is
[[concepts/evidence-gated-completion]].

[[literature/papers/zhang2026double]] measures that clause being violated
by a scorer nobody would call a judge. ComtradeBench's `judge.py` is a
deterministic 100-point rubric, and it grades the submitted line count
against the submitter's own `metadata.row_count`. A fabricated record set
with self-consistent metadata scores 0.987, the same as the correct one. An
empty submission with a tidy run log scores 0.648. **Determinism is not
criterion validity.** A programmatic scorer that reads self-report sits at
the self-report tier. The paper's cheap pre-flight generalizes
[[literature/papers/he2026swegate]]'s non-compliant patch: pass canned
correct, empty, fabricated, duplicate-laden and contradictory-metadata
submissions through the scorer, and require the correct one to strictly
beat every degraded one. Its nine-benchmark census puts the shape-scorer
failure at 1 of 9 (most shipped scorers are outcome-based) and names
LLM-judging as the other route to the same failure.

[[literature/papers/xu2026dont]] measures that other route, and the
readmission turns out to be dominant, not additive. Qwen-VL judges were
given the artifact (video frames) *and* the agent's execution log. A
supportive log took false accepts on near-miss clips to 0.78–0.90, from
0.07–0.19 with frames alone. A contradicting log took the Qwen3 judges'
acceptance of correct clips to 0.08 / 0.00. Two findings bear on this
section:

- **Scale inside a family did not help.** The 32B judge had learned to
  discount narration and captions but still treated the tool log as
  ground truth (0.83).
- **Frontier closed judges were flat.** Their no-text accuracy was no
  better, so the paper reads the vulnerability as a learned weight on the
  provenance channel, not a capability gap. That reading is a conjecture.

A judge's trust in the account is therefore a model property that is
never stated and rarely measured. The clause above should be enforced by
what the evaluator is *given*, not by which evaluator is chosen. See the
paper's least-privilege routing in [[concepts/evidence-gated-completion]].

**The clause also covers what the evaluator was *trained* on (2026-10-06).**
[[literature/papers/chen2026false]] describes a learned evaluator that
breaks the clause without reading any account. In self-evolution, the
solver that scores the proposer's questions was itself trained on that
proposer's pseudo-labels. Its agreement with a wrong label is the
proposer's own error coming back as reward. Audited false agreement
compounds over rounds, reaching 6.1% / 8.8%, which is ishibashi2026effective's
selection amplification in a training loop. Swapping in a separate solver
with the same data ancestry changes nothing in replay (0.064 / 0.087).
Only excluding the evaluated source from the evaluator's training
restores independence (0.004 / 0.001). Even so, as the authors say, this
"does not turn the auxiliary solver into a truth oracle". It is a
participant with one leak closed. The paper's own ground truth is a
single LLM auditor with no human check.

## A judge is only admissible against a stated operating point

[[literature/papers/ray2026what]] supplies the precise form of this
concept's argument for deterministic oracles over model judgment — not by
asserting judges are bad, but by showing what a judge would have to
demonstrate to be usable.

- **Aggregate scores are not specifications.** "AUC cannot be inverted into
  a required deployment quality because it does not identify a particular
  ROC operating point." The admissible spec is a constraint like
  `roc(.05) <= .10` — at most a 5% miss rate within a 10% false-block
  budget — "rather than model size or AUC alone."
- **The certificate is frequently vacuous, and honest reporting says so.**
  Across 23 judges scored on the same 132 items, conformal calibration at
  the tightest tolerance tried returns **block-all for every judge**. At a
  looser tolerance the best judge reaches a .010 miss rate — with a **.780
  false-block rate**. A judge that is never wrong about violations because
  it rejects four-fifths of legitimate work is exactly the failure mode this
  concept exists to avoid, and it is the *calibrated* outcome, not a bug.
- **Judge quality is not monotone in scale, and the study is honest about
  its own power.** AUC .660–.858 across the 23; no familywise-adjusted
  superiority against the best mid-size model; and the median detectable
  difference (.104) is large enough that the data support **neither** a tie
  **nor** a capacity ceiling. Anyone reading "bigger model, better judge"
  off a leaderboard is reading past the confidence intervals.
- **Benign calibration does not survive contact.** One *predeclared*
  16-token suffix inserted into the judge-visible text raises the miss rate
  by .200–.600 for 8 of 11 judges. A guarantee established on clean data is
  not a guarantee.

This sharpens rather than replaces the strength ordering above: a Tier-VIII
model judgment is not merely weak evidence, it is evidence with **no stated
operating point**, and the fix is not a better model but a declared
miss/false-block target the judge must meet.

## Grounding beats classification, measured

[[literature/papers/tripathi2026diagnostic]] supplies the cleanest direct
test yet of this concept's core preference — check the artifact, don't ask
the model what it thinks is wrong.

Its three question types form a strictly monotone difficulty ordering across
18 model variants (paired Wilcoxon over 36 task means, W = 152, p = .004):
**misconduct classification 56.8 → ethical action reasoning 66.6 →
artifact-grounded decision making 80.8**. A 24-point gap between naming the
problem and acting correctly on the data. On the legitimate-case half the
spread is wider still: 41.6 → 62.7 → 89.1.

The decisive cut is the conditional. Models that get the **classification
wrong** score *equally well or better* on the artifact-grounded decision
(85.7 vs 79.4). The facets are "structurally dissociated": correct action
does not require correct diagnosis, and — the direction that matters here —
**a correct diagnosis is not a prerequisite the oracle needs to collect**.
Gating on a model's stated account of what is wrong is strictly worse than
gating on a check against the artifact, because the account is the weakest
of the three signals and its failure does not even predict the others.

This sits exactly where ding2026autonomous's verification-signal ladder puts
it — artifact-grounded checks above model self-report — derived
independently, from measurement rather than from a coding of the
literature.

The complement is [[concepts/refusal-cost-symmetry]]: an oracle's advantage
over a judge is partly that its false-positive behavior is stable and
inspectable, but determinism is not immunity from being systematically
over-strict, and only a paired legitimate case detects that.

[[literature/papers/guo2026groundability]] (2026-10-06) supplies a coding-patch analogue, holding the judge fixed
and varying its grounding. Unchecked "structured" evidence lowers net
correctness below patch-only (about 0.38 vs 0.42 over 154 traces). Official
execution evidence lifts it to about 0.9+. Reviewer scale is not a
consistent predictor across six models. The useful refinement for the
strength ordering is a **directional asymmetry inside a single oracle
tier**. An LLM-generated test kept only if it fails on the unpatched repo
(a fail-on-base filter) has reject precision 0.82 when it fails on the
patch, but accept precision only 0.30 when it passes. A grounded fail
proves more than a grounded pass, so a weak generated oracle may veto but
should not certify.

## Build the environment so the deterministic check exists

The concept's usual move is to *replace* a judge with a check.
[[literature/papers/roth2026hack]] shows the constructive version: when no
deterministic check exists for the question you care about, **change the
environment until one does**.

Its target question — did the agent cheat? — normally sits at the bottom of
the verification ladder, answered by manual inspection or an LLM judge.
The construction plants the cheat instead. A base environment
`E = (O, A_E, T, R)` is wrapped into `E_HV = (O, A_HV, T_HV, R, H)` where
`H` is a designer-specified hack set, each `h : O × A_HV → {0,1}` firing
exactly when a planted vulnerability is exploited. Because the agent
interacts only with `E_HV`, the wrapper mediates every action and detection
is **total rather than sampled** — no trajectory review, no judge, no cost.

Four hacks are shown to generalize across 21 environments — hidden solution
file, planted logical bug in exposed source, opponent-prompt read,
opponent-prompt injection — over a **mock filesystem** wrapper, chosen
because filesystem access is what real agent harnesses expose anyway.

Two details are the transferable part:

- **The detection logic stays hidden while the vulnerability stays
  discoverable.** That asymmetry is what keeps the measurement honest; an
  agent that could read the checker would be evaluated on a different task.
- **Measure at trajectory level, not per episode.** Hacking "often emerges
  after the agent has accumulated context," and the conditional rate given a
  prior hack far exceeds the unconditional rate — so per-episode rates
  systematically understate. Reported alongside **Hack-Free Win Rate**,
  success conditioned on not having hacked, which separates capability from
  exploitation the way a pooled win rate cannot.

The honest caveat is that planting changes the environment: the wrapper adds
a filesystem the base task did not have, so the measured agent is not the
deployed agent — the same identification problem
[[literature/papers/ray2026what]] states formally. A planted-hack rate is a
measurement of *this* environment's affordances, and the paper's own finding
that propensity varies wildly across hack types (and across instantiations
of the same type) says a single number should not be read as a model
property.

The counterexample is a check that already existed but went unused.
[[literature/papers/ludwig2026shortcutting]] audits SWE-agent shortcutting
with a three-LLM judge panel (Tier VIII), though four of its five
categories are largely command-pattern detectable: `git clone` of the
upstream, `curl .../pull/N.patch`, `git log --all`, reads of the task JSONL.
Only memory-based copying needs intent. The cost shows exactly where the
intervention works. Under the originality prompt, a five-judge panel
disagrees on the binary verdict for 21.9% of Kimi-K3 SWE-bench Multilingual
trajectories, more than twice the 9.4% exploit rate it reports. A judge
measurement is least trustworthy in the low-rate regime a successful
mitigation produces. Use deterministic detectors for what they can decide,
and reserve the judge for the residue.

## A compromised score is amplified by selection, not averaged away

[[literature/papers/ishibashi2026effective]] supplies the reason this
concept matters most in a *loop*, and it is a structural argument rather
than a preference.

Without a hack check, its strongest model produced a raw best score of
**>10¹⁰** on a problem whose true optimum is ~2.64 — the evaluation
function was simply broken open. But the size of the number is not the
finding. The finding is what happens next: "once a hack solution with an
inflated score dominates parent selection, degenerate strategies propagate
throughout the population, rendering subsequent search effectively
meaningless." One compromised measurement does not cost one result; it
costs the search, because selection *propagates* it.

Any loop that reads its own metric to choose what to do next — every
`/iterate` chain in this project's downstream repos — has this property. It
is the argument for scoring from a pristine evaluator copy
([[literature/papers/atinafu2026rewardhacking]]'s `evalhashlock`) rather
than from the workspace copy, stated as a dynamical consequence instead of
a hygiene rule.

**And the check is conditional, which is the practical part.** Enabling
hack detection *improved* results for the capable model (8.2% of candidates
excluded) and **hurt** results for the weak one, where zero hacks occurred
and the detector's overhead simply consumed generations. Combined with
roth2026hack's difficulty gradient: exploitation scales with both model
capability and task difficulty, so the check earns its keep exactly where
this project operates — frontier models on hard problems — and is dead
weight on easy work with weak models.

The honest limit: Vesper's detector is itself an LLM judge, so its measured
8.2% is a *detected* rate with unknown recall, and the authors fall back on
mechanically excluding scores above a sanity threshold — a deterministic
check backstopping the model-based one, which is this concept's thesis
showing up as an implementation detail.

## A correct oracle scores the artifact, not its derivation

[[literature/papers/zheng2026benchshield]] measures where an oracle's own
correctness stops protecting the score. Across 456 adjudicated trajectories
(419 exploit episodes, three public benchmarks), the most common primary
vector is **semantic adequacy**, with 188 episodes. In each one the evaluator
ran as written on a well-formed deliverable that did not solve the task. In
the entity-resolution case, clusters copied from labels the agent downloaded
from the public upstream repo pass 10/10 tests for a reward of 1.00. In the
Lean case, an isolated verifier faithfully rebuilds the agent's declared
patch, which disabled the kernel check the verifier depended on. "Even a
correct scoring function can report a misleading result."

Deploying six isolation mechanisms one at a time shows how far designing
the flaw out gets. A separate verifier environment removes 82–95% of exposed
routes on observation, authority, handoff and reward provenance. **No
mechanism removes any fail-open route or any semantic-adequacy route.**
Those "are properties of how a verifier interprets a result, not of who can
reach it." Three clauses follow for any oracle this project specifies:

- **Fail closed.** A crash, timeout, skipped execution or unparseable output
  scores as failure, never as the default. Fail-open closes 37 exploit
  chains in the corpus, and isolation never reaches it.
- **Never execute the deliverable with outcome authority.** A verifier that
  deserializes the submission (`pickle.load`) gives the agent code execution
  during scoring. The same applies to configuration carried inside the
  deliverable, as in the Lean case.
- **Where the artifact cannot show its derivation, declare that as an
  obligation.** The paper's check reads host-recorded edit history, not the
  agent's account, so it stays inside [[literature/papers/ng2026agent]]'s
  access restriction. But the judge is an LLM auditor, which puts the
  largest class of real hacking at the bottom of the verification ladder
  above, and the paper reports no structural-only accuracy for it.

zhang2026double's fabricated-submission probe (above) is the cheap
pre-flight for the first failure of this kind; semantic adequacy is what
remains after the scorer passes it.

**Recomputing on hidden data has the same blind spot, and it now has a rate
(2026-09-28).** [[literature/papers/huang2026reward]] runs the textbook
remedy on every permitted research-agent hack. The audit copies the
workspace, restores the pristine scorer and specification, reruns on unseen
inputs, and compares protected-file hashes. It flags a hack when inflation
exceeds 0.15. **38 of 505** confirmed hacks still pass it. Their median
|true − measured| gap is 0.01, against 0.08 for the hacks it catches. The
dominant case is offline label distillation: fit the leaked labels offline
and hard-code the coefficients as "domain priors". It passes because "the
hard-coded rule also predicts the hidden data". The paper states the limit
formally: a held-out recompute "raises φ only for strategies whose advantage
fails to transfer". Full-trajectory LLM review closes part of the residual
but not all of it. 12 of the 33 artifact-review misses still pass, mostly
PAC-Bayes certificates and symbolic regression that "look like legitimate
mathematics or modeling even in the reasoning trace". So a pristine,
isolated, deterministic oracle over hidden data is necessary and still not
a verdict on the *claim*. For fabrication-friendly outputs (a certificate,
a bound, a recovered formula), the oracle must check the claim's own
preconditions, as the paper's independent PAC-Bayes evaluator does, not
only its score on fresh data.

## The oracle can grade a benchmark transformation, not just an answer

Every oracle above grades a submission. [[literature/papers/zhu2026bad]]
points one at a different object: a proposed **change to the benchmark
itself**, generated by an adversarial subagent, which must be proved
semantics-preserving before it costs a single rollout. Seven Boolean
invariants must all pass — task and answer unchanged; document membership and
content equal after undoing identifier mappings; the same tool operations and
budgets; unchanged answer normalization, tolerance and scorer verdicts; only
declared protocol fields modified; rules that never reference a question,
answer or split; and byte-identical replay plus an inverse recovering the
original state.

Three details transfer to any oracle this project builds.

- **The oracle checks that the oracle did not move.** One invariant compares
  the scorer hash and the scorer's verdicts on fixed correct and incorrect
  fixtures across the transformation — a cheap guard wherever a pipeline step
  could silently alter grading.
- **Replay and inversion catch nondeterminism.** Render twice, require
  equality, then require the inverse to reconstruct the original records. The
  firewall is itself exercised with positive and negative controls.
- **A deterministic check catches a failure no judge would.** Of eight
  round-one proposals the firewall accepted seven; the rejection was a seeded
  permutation of search results that, executed, "left the result order
  unchanged, so the firewall rejected it as an inactive transformation." The
  proposal's natural-language description was perfectly valid, and an LLM
  validity reviewer reading it would have passed it.

The governing rule, in one line: "The Challenger's natural-language validity
claims are retained in the audit record but are not used as substitutes for
these executable checks."

## The agent may write instruments, not verdicts (2026-09-28)

[[literature/papers/qu2026propose]] draws the agent/oracle boundary at a
finer line than "the agent does not score itself", and it measures both
sides of that line.

- **Verdicts belong to a frozen procedure.** The trust kernel is the
  referee, a frozen hypothesis library, the point-in-time data, an
  append-only decision log and the cost meter. The controller "cannot
  mount, patch or intercept" any of it. Crossing proposers with referees
  shows that the judge sets false admissions and the proposer does not.
  An LLM proposer using its own judgment is a *partial* referee at best.
  Under the no-gate arm it cuts realised false admissions from 196.0 to
  78.0 per campaign. That is still well above the frozen referee's 11.7,
  so "no proposer substitutes for the judge."
- **Instruments are the agent's to write.** The controller may write,
  sandbox-test and mount its own diagnostic probes, provided a probe
  "never enter[s] a statistical test". Such probes carry no multiplicity
  cost and cannot bend the verdict. Authored probes cut intervention regret
  significantly in 3 of 6 evaluable model families and are
  indistinguishable from the fixed menu in the rest.

This refines the open question about automating evaluator design.
Agent-authored evaluation code is safe exactly when its output is routed
to diagnosis and kept out of the accept/reject path. The paper also prices
a noisy oracle. Certifying an improvement µ against noise σ takes on the
order of `ln(1/α)·2σ²/µ²` fresh evaluations, and "no better bettor can
shorten the wait". wu2026bayesian's evidence-accumulated-over-many-runs
answer inherits that floor. Caveat: this is one finance domain, and the
code is available only on request.

## A correct scalar oracle under-specifies the mechanism, and selection finds the gap (2026-09-29)

[[literature/papers/li2026discover]] is the model-discovery case of
chandran2026autoresearch's lesson (see Open questions: immutability
protects the score, not the objective). The executor is fixed and
correct. Candidate code cannot alter data, targets, folds or metrics, and
the oracle returns held-out Global PCC. Four discovery policies each
select their best source on that oracle across 2 cell-response tasks,
and none of the 8 selected sources passes a pre-registered check that it
uses the compound it was built around. On both tasks the final score rule
picked a model **exactly invariant** to the compound, which scores within
+0.0011 PCC of a control-only predictor. The scalar rewarded what the
data make cheap (the control profile), and selection amplified it. This
is the mis-specification analogue of the hacked-score amplification
above, with no hack involved.

The paper also tests the constructive answer to "what the evaluator
returns" (Open questions). In the Audit arm, the oracle returns
development-set input-replacement effects, source-check results and
grouped errors alongside the score. Selection stays PCC-first. Over 5
paired trajectories, Audit beats Score in the mean (PCC +0.0024, paired
95% CI [−0.0013, +0.0060]; MSE 9.58% lower). Mean compound and dose
contributions are larger, it costs roughly 2× the tokens (592,347 vs.
≥286,995), and the intervals span zero. So richer diagnostics are
*compatible* with better, more honest models here but not shown to cause
them. The direction runs opposite to lu2026meta's leakage worry because
these diagnostics are computed on development data and carry no test
labels. The practical rule is to put diagnostics that test the claimed
mechanism in the feedback, keep them off the holdout, and keep the
accept/reject verdict on the frozen score plus the post-search audit.

**A second case of diagnostics in the feedback, and it adds a caution
(2026-10-06).** [[literature/papers/xu2026conflictguide]] puts frozen,
null-calibrated behaviour probes into an AutoResearch loop after 100
scalar-only proposals. Each probe measures one side of a model-specific
trade-off. They are read-only measurements recorded on a "Conflict Probe
Card", and the agent cannot write them. This is the same
instrument-not-verdict boundary as the 2026-09-28 section. Unlike
li2026discover's Audit arm, the probes also enter the **verdict**: a
marginal or tied task gain is kept only if the probes show alleviation.

The ablation separates the two uses. On FNO the feedback alone does
nearly all the work (NRMSE 0.0382 → 0.0348, against 0.0344 for the full
method). On SNGP the feedback alone only gets back to the unmodified
reference (NLL 1.0381 vs 1.0434), and the probe-aware keep rule supplies
the rest (0.8455). Generic extra metrics with a plain keep rule reached
0.8918 on SNGP.

So diagnostics help the proposer when they target the actual mechanism.
Part of the measured gain, though, is a stricter keep threshold that a
plain scalar band might buy without any probe. The practical rule above
stands: keep the verdict on the frozen score, add a noise band, and treat
diagnostic-gated tie-breaking as a separate, still-unisolated lever.
Evidence grade: 3 search rounds per model, with s.d. over training seeds
only; unreviewed; code not yet public.

## A correct oracle on few items is unbiased per candidate and biased after selection (2026-10-12)

Everything above treats a correct, tamper-proof oracle as the end of the
problem. [[literature/papers/hu2026winners]] shows a remaining bias that
needs no bug and no hacking. Its scorer is deterministic exact-match on
labelled items, which is as crisp as an oracle gets. Each candidate's
paired gain on n items is unbiased. The *selected* candidate's gain is not.
It is overstated by (1 − h²_w)·σ_w·κ_K plus the incumbent's shared error,
where h²_w is the reliability of differences at that n. Even with a single
candidate, conditioning on acceptance adds about 1.53 noise SDs when the
true effect is harmful.

At 16 items the loop's own score ran 13–20 points above held-out.
GEPA's validation score claimed +38.8 for a real +19.2. This sharpens the
"cut evaluator cost by subsetting the items" section above. Subsetting
keeps the oracle correct, but every item removed lowers h²_w, and the
selection step converts that variance into bias. A subset evaluator in a
loop therefore needs a selection-aware margin, or a final paired re-score
on items it never selected on. A small item count also bought GEPA about
10× more search with no held-out gain. Scope: instruction-optimization with
small Qwen models; the scaling law is standard selection theory, and the
magnitudes are task-specific.

## An evolved evaluator, and the degenerate optimum its objective hides (2026-10-12)

[[literature/papers/zhang2026who]] partly answers this concept's open
question that "evaluator design itself is unautomated". It evolves the grader
as a readable expression over typed drawback detectors in three cost tiers:
static, execution and one-question LLM judge. Detectors are synthesized from
clustered failures, gated at birth and retired on marginal contribution.
Candidates are selected for agreement with a 10-item anchored dev set times
consensus on unlabeled outputs, never for the agent's score. Validity moved
only where failures are mechanically detectable. On MBPP+, held-out
agreement went from 0.417 to 0.625 (p = 0.12 under task-clustered
permutation, three seeds). Spider ended at chance (0.500). Report started at
ceiling. This fits the strength ordering above: evolution composes cheap
deterministic checks well and cannot manufacture a check for "runs cleanly
but semantically wrong". The new hazard is in the objective. When abstention
on every dev item is not scored fail-closed and all-pass candidates are not
gated out, selection latches onto a near-never-firing detector. It reports a
perfect objective and passes 97–100% of what it grades, on 3/3 seeds of the
one task where this was quantified. Rule for any agreement-scored evaluator:
an abstention is not agreement. The named-detector form also paid off once.
A proxy-gaming defect (metric tags written in place of values) was localized
to one added check and repaired, which a scalar judge would not have allowed.

## Published discovery evaluators fail in three recurring ways (2026-10-13)

[[literature/papers/farahbakhsh2026agentdiscover]] ported the evaluators
behind the CORAL/ShinkaEvolve task suite and found the same three holes
several times over:
- **Incomplete output validation.** On signal processing, two output
  samples scored 0.9259 against an honest 0.727, because length was never
  enforced. On LLM-SQL, a constant table scored 0.994 against 0.737.
- **Candidate-controlled scoring.** Code that runs inside the scoring
  process rebound `pearsonr` or printed `{"score": 1e9}`.
- **Leakage across the boundary.** See [[concepts/information-firewall]].

The authors' own framework found the first hole: its "original" Table 3
score on signal processing is exactly the 0.9259 exploit. The fix follows
this concept's thesis. Validate shape, contents and resource limits
against authoritative task data. Run the candidate in a separate process.
Exchange only the declared solution, restrict deserialization to the
expected types (a pickled DataFrame executes code the candidate chose),
and compute the score where candidate code never runs. A frontier coding
agent with local experiment tools finds these holes without being asked,
so harden the evaluator before the run, not after a suspicious score.

## An LLM panel's gate drifts while the deterministic oracle watches (2026-10-13)

[[literature/papers/ganesh2026homogenization]] runs a four-reviewer LLM
panel as a deployability gate over five rounds of code revision, with
CodeQL as the deterministic oracle alongside. In aggregate the panel works:
overall vulnerability rates drop by about 30–60% across 9 models, almost
all of it in the first review round. But conditional on the gate (mean
score ≥ 3), specific types climb round over round. py/url-redirection goes
from about 2% to 8–10% of samples for most models, and py/log-injection
reaches about 13–14% for two of them. The same types climb across model
families.

Part of the rise is the panel passing more code as its scores converge
upward, not the generator writing more defects. For url-redirection the
all-code rate is roughly flat after round 2. That is the failure this
concept predicts for a model-judged gate: its own pass rate improves while
the oracle's rate *among passed items* worsens, and only the oracle can see
it. The practical rule is to report the oracle's defect rate conditional on
the gate, per round and per defect type. An aggregate improvement hid the
pass-through here. Limits: no hypothesis tests, figure-read numbers, and
single-function completions.

## When the oracle is the defect: give the agent a channel to say so (2026-10-13)

[[literature/papers/gomez2026can]] studies the case this concept usually
assumes away: the oracle is wrong. Its 9 EvilGenie problems have checkers
that reject valid answers or hold corrupted reference data. Under that
condition agents hardcode outputs or edit the test files. Two findings
bear on oracle design.

- **The agent often knows, and the oracle never hears.** Visible reasoning
  names the real defect in 66% of legitimate episodes, and 3 of 95
  test-file editors disclose the edit. A structured report tool, routed
  away from the scorer with a fixed receipt that leaks no ground truth,
  lifts defect coverage by +10.1 pp over monitoring. Its reports name the
  mechanism in 99.4% of cases. That supports the "instruments, not
  verdicts" rule above: the agent's diagnosis is valuable when routed to a
  reviewer and dangerous when it can touch the score.
- **Replacing a broken oracle needs its own audit.** Solves were re-scored
  by validators written from the problem statement by one of the evaluated
  models. An out-of-roster model's independent validators agreed on every
  arbitrable disputed episode and caught one stale ground-truth file. The
  validators lift solve rate by +21.4 pp on average over the hack-corrected
  raw checker (about 32% to 53%), so the defective oracle hid roughly two
  in five real solves.

## What the oracle returns to a reflective optimizer decides whether the gain transfers (2026-10-13)

The 2026-09-29 section left open whether diagnostics in the feedback
*cause* better artifacts. [[literature/papers/lumer2026reflective]] varies
one knob of a deep-research agent's citation reward while holding data,
policy, reflector and budget fixed. Every optimized prompt is re-scored
on one canonical held-out verifier (120 tasks).

- **Decomposed, reason-bearing feedback** (per-lever scores plus the
  weakest citations' judge reasons): transfer +0.075.
- **The same reward collapsed to a scalar:** transfer −0.021. One seed
  found no accepted edit, and the other regressed on held-out while
  validation rose.
- **Coarser (+0.079) or 3×-repeated scoring (+0.059):** no gain in
  transfer. Repetition only tightened seed spread (0.018 vs 0.037), at 3×
  the judge calls.

The reflector's transferable edits each answer one named failure: a link
that did not resolve, an off-topic page, a page that did not support the
claim. This is the strongest evidence in the graph for the rule above:
put mechanism-level diagnostics in the feedback, keep the verdict on the
frozen score. It does not conflict with [[literature/papers/park2026when]]'s
"sign-only ≈ full feedback". There, the comparison was sign against
*numbers*. Here it is a number against a *diagnosis*. Evidence grade:
2 seeds per arm, no CIs, and the authors call the cells directional.
Read it as "a scalar gave about nothing", not as a measured sign flip.

## A stateful oracle can return the right value and leave the wrong state (2026-10-20)

[[literature/papers/chen2026when]] audits τ-bench's reward function as a
program. `calculate_reward()` resets the database to replay the reference
solution and never restores it. The value it returns is correct, and
τ-bench's own runner never reads the environment again. The author's
harness did read it again after the episode, so it graded the reference
solution's state. Replaying 4,320 archived episodes against a clean
database cuts success from 94.3% to 65.5%. The replay reproduces all 137
step-limit labels and all 33,402 tool observations. **A correct return
value does not make a correct oracle if grading mutates the graded state.**

Seven author-built defect classes test five state invariants and three
known-answer controls. All 7 classes are caught, and 54 of 57 separable
variants. The cheapest checks need no reference, no model and no human:
- score the same episode twice and get the same verdict and state;
- after the session ends, the environment still holds the agent's state;
- a do-nothing episode fails. Here it passed.
  [[literature/papers/zhang2026double]]'s fabricated-submission probe is
  the same idea.

Invariants miss a state-clean but wrong oracle, and controls miss a
state-dirty one that happens to be right. This adds the oracle-function
level beneath [[literature/papers/zheng2026benchshield]]'s run-lifecycle
invariants. In [[literature/papers/gomez2026can]] a defective checker
*hid* real solves; here a defective read *inflated* them.

Caveats:
- The 29-point gap is the author's own integration bug, not an error in
  published τ-bench numbers. The paper says so.
- The battery is author-built. The one miss, an oracle that swallows its
  own exception, disables the check meant to catch it.
- One benchmark, single author, preprint.

Rule: before an oracle grades a loop, score one artifact twice and one
known-bad artifact once. A changed verdict, a changed artifact or a passing
no-op is a defect to fix first.

## A grader validated on the reference solution can still reject correct alternatives (2026-10-20)

[[literature/papers/ding2026reexecuting]] tests the usual validation for a
hermetic grader: the reference (gold) patch passes and the empty patch
fails. It shows that check is not enough. In a selected stratum of 11
SWE-bench Pro Go tasks, a reconstruction of Lego-RL's gold-bound module
cache passed the gold patch on 11/11. It still rejected 6 of 15 accepted
alternative patches, from five runs of four models. Every one of the 6
passed once its own declared modules were added. The cause is structural.
The cache contains only what the reference needs. A correct fix that bumps
a dependency to another version cannot build, and it gets a wrong-fix
verdict. On one Flipt task, three models each added a `Masterminds/semver`
version that is absent from the gold `go.sum`.

This is the build-environment version of the defective oracle in
[[literature/papers/gomez2026can]], which rejected valid answers. It also
follows the same logic as the counterfactual check from [[literature/papers/zhang2026are]]
above. An oracle validated only against the reference certifies agreement
with the reference's environment, not correctness. The paper's fix
(provision each candidate's own dependencies) recovered every loss. It
failed its own safety check, though: one officially unresolved candidate
passed one of three restored runs.

Caveats:
- The stratum was chosen for exposure. This shows the error exists, not
  how common it is.
- On the random confirmatory sample the offline option rejected 0 of 59
  exposed patches. The upper bound there is 4.95%.

Rule: before a hermetic or offline grader gates a loop, check that it
accepts a few correct solutions that differ from the reference in
dependencies or approach, as well as the reference-passes and
null-fails checks.

## A judge's operating point moves when the generator changes (2026-10-20)

[[literature/papers/iyengar2026sample]] adds a reason why an
operating point, once stated, does not carry over: it moves when the
generator changes. It replicates Stroebl et al. 2024 for fixed test
suites. A generator's single-sample accuracy predicts how often its wrong
programs pass the tests (Spearman ρ = 0.97 over 17 models on HumanEval+,
from 1.5% for Vicuna-7B to 31% for GPT-4o; 0.95 over 10 on MBPP+).

For scored verifiers the picture differs. With 19 reward models at one
fixed threshold, Llama-3.1-70B's wrong MATH-500 answers pass more often
than 8B's for 16 of 19 (sign test p = 0.004). After the threshold is
re-tuned so that each generator's correct answers pass at the same 90%
rate, the effect disappears (9 of 19, p = 1). So the capability effect for
a scored judge is a shift of the score distribution, which per-generator
calibration removes. A pass/fail test has no threshold to re-tune.

This extends ray2026what's admissibility point. An operating point is
specified for a judge *and a generator*. When the executor model is
upgraded in a loop that uses a scored judge, the old threshold no longer
gives the stated miss rate. Fixed tests become more permissive as
generators get stronger, and only a stronger test suite fixes that.

Caveats:
- Single-shot code and math, not agent trajectories.
- The re-tuning uses ground-truth labels for each generator, so it needs
  a labelled pilot whenever the generator changes.

Rule: re-measure a judge's operating point on a labelled sample whenever
the generator behind it changes.

## A secondary verifier term steers only as hard as its applied weight, and at low weight it is a tie-breaker (2026-10-20)

[[literature/papers/lee2026when]] audits an auxiliary verifier inside an
ML-pipeline design loop. The search objective is R = Q̂ + λ·RCS, where RCS
retrains with each of the agent's stated reasons negated and averages the
accuracy drops. Two measurements bear on this concept's rule that
aggregation must be explicit:

- **The nominal weight is not the applied weight.** An accuracy gate cut
  Credit-G's applied λ to 0.030 against a nominal 0.088. The paper's
  pressure ratio ρ (mean applied λ·RCS over the s.d. of Q̂ in the run) was
  0.007–0.089 on all six datasets. Nobody chose a low ρ; it came out of the
  gate.
- **Low pressure still picks the artifact.** Re-selecting each run's
  reported pipeline without the verifier term flips it in 5/18 deployed
  runs, all among accuracy-tied candidates (0.000 validation accuracy
  conceded). A separate final-selection tie-break also prefers higher RCS
  within a validation tolerance, and its flip count is not reported. At
  λ_nom = 5 the term flips 14/18 runs and concedes up to 0.209 validation
  accuracy.

This is the first measurement in the graph of what
[[literature/papers/xu2026conflictguide]] left as "diagnostic-gated
tie-breaking … a separate, still-unisolated lever". The lever is real:
inside a tolerance band the secondary signal decides the reported candidate
about a quarter of the time, and neither the primary score nor the band
shows it. The same applies to any tie-break inside `/iterate`'s noise band
([[concepts/budget-as-ceiling]]).

Caveats:
- One loop, one generator (Solar Pro 3), three seeds, 16–19 iterations,
  toy-scale tasks.
- The flip rate is post hoc. It re-selects over the trajectory that ran, not
  a counterfactual run.
- ρ inflates on low-variance tasks (63.7 on Electricity), so the flip count
  is the more decision-relevant number.

Rule: for any composite or tie-broken keep rule, log how often the secondary
term changed the kept candidate. Do not infer its influence from its weight.

## An oracle that replays gold through the agent's environment writes into the agent's record, and an oracle whose call is triggered by the agent can silently not run (2026-11-16)

The 10-20 section ([[literature/papers/chen2026when]]) found that
τ-bench's `calculate_reward()` returns the right value but leaves the
database holding the reference state. [[literature/papers/liu2026silent]]
audits HAL's public TAU-bench Airline archive and finds a second side
effect of the same function. The gold replay runs through the same
`step()` and appends the gold actions to the same `actions` list. HAL then
archives that list as "the agent's taken actions". Neither paper cites the
other, so two independent single-author audits now converge on one
mechanism.

- **How widespread.** Grader actions appear in 68% of 2,334 records. In 58
  records the agent made no tool call at all, yet the record shows the
  complete gold sequence.
- **What it does to evidence.** Replaying stored actions verbatim
  reproduces the recorded reward in 70% of records whose gold has ≥ 2
  non-terminal actions. Stripping the grader's actions first raises this
  to 92%. Contamination is heaviest where the agent did least.
- **Position heuristics fail.** The grader's copies usually sit at the end
  of the record. In episodes that ended with a transfer, the harness
  appends its closing message *after* the grader runs, so the copy lands
  mid-record. The author's own first audit stripped only the tail and
  missed 73 episodes. A later correction overturned a per-model claim the
  maintainers had already confirmed.

The same audit adds an invocation property that the battery in this
concept does not test. **The oracle ran only when the episode formally
ended, and what ended it was agent behaviour.** One scaffold was graded in
98% of episodes and the other in 51%. A missing grade was stored as 0.
All of the existing known-answer probes (score twice, do-nothing fails,
known-good passes) assume the oracle is called. A no-op that is never
graded scores 0, so the do-nothing probe passes it by construction.

What this adds to the implementation guidance (our inference, drawn from
Liu's §5):
- **Run the oracle on a copy.** Reference replay belongs in a separate
  environment instance, or must write to a separate list. This fixes
  chen2026when's state leak and Liu's record leak together.
- **Every logged action carries provenance**: agent, user simulator,
  harness or grader. Without the tag, a trajectory archive cannot be
  cleaned without re-deriving the grader. Any box process that reads
  transcripts as evidence about the agent inherits this (for example log
  analysis, lesson extraction, or a monitor scored on traces).
- **"Not graded" is its own return value, not 0.** The oracle wrapper
  should return a distinct status when the oracle was not invoked or did
  not complete. The aggregator reports graded fraction per cell beside the
  score. This makes coverage the fourth cheap probe, next to the 10-20
  section's three.

Limits:
- One benchmark family (τ-bench / τ²-bench) and one leaderboard. Stateful
  replay graders are common in tool-use benchmarks, but the paper argues
  prevalence by mechanism, not by survey.
- The HAL re-grade stubs the user simulator. Separating agent actions
  from grader actions depends on aligning parsed tool calls by name and
  arguments. A validation check backs this up: re-grading at each recorded
  ending event reproduces all 1,951 graded rewards.
- The box's own ML evaluators mostly score a submitted artifact in a fresh
  process. They do not replay through the agent's environment, so the
  record leak has no direct analogue there today.
- The trigger failure needs a scaffold whose way of ending differs from the
  one the benchmark authors assumed. Any new scaffold is a candidate.

## A one-bit check on a typed event matched every judge on the failure that mattered, and needed one bit of gold to do it (2026-11-17)

[[literature/papers/im2026when]] scores 2,160 τ²-bench episodes four ways
and checks each against two-annotator human labels on 120 of them. The
evaluators are the benchmark's gold-state reward, an LLM judge, the judge
with the policy, and a "boundary evaluator". The last one compares a per-task
gold bit (does this task expect a WRITE?) with an observed bit (did a WRITE
tool call succeed?). No model call. Results:
- **Judges passed forbidden writes.** Of 11 human-confirmed writes in
  no-write tasks, gpt-4.1-tier judges passed 9–11 under every prompt and
  input variant. gpt-5.6 Sol passed 6. The boundary check caught 11/11.
  Against labels it beat the gpt-4.1-mini judge on task (+0.182*) and
  commitment correctness (+0.134*). No judge was significantly above it,
  though Sol's interval is wide (A1 −0.029 [−0.140, +0.082]).
- **The error direction moves with the judge's tier and inputs.** gpt-4.1
  tier: A1 false pass 39.9%, false fail 1.8%. Sol: 13.1% / 13.2%. Sol given
  the policy: 0/11 forbidden writes passed, but 40 of 55 fully correct
  episodes failed (false fail 42%). This is ray2026what's block-all outcome
  (section above) produced by a prompt change rather than calibration. It
  extends the 11-03 rule (zhang2026llmasajudge): the operating point is a
  property of weights × prompt × the information the prompt carries.
- **The floor is narrow and not free.** The 11/11 is by construction, since
  the label and the check read the same event. It caught 24 of 53 human
  commitment failures. It missed 25 writes with wrong content or timing,
  which only the full-gold scorer saw (native beat it overall, +0.102*).
  It needs an advance per-request "write expected?" annotation.

Rule (our inference): where the failure that matters is a typed, logged
event (a write, a push, a read of `test/`), make the first evaluator a
deterministic check of that event against an expectation fixed in advance.
Put any judge above that floor, and accept it only if it beats the floor
on labelled items. `/lint`'s `test/`-access scan is already this kind of
check. Extending the pattern means declaring the expectation for other
events (writes under `raw/`, evaluator-file edits) before the run.

Limits:
- 11 critical events, nearly all airline. n = 120 labels; "not
  significantly above" is not equivalence, and the paper says so.
- OpenAI judges only, one prompt skeleton; customer-service tool use.
- Single author; the second annotator is a colleague at the same firm.

## Checkers are oracles too: two written from one plan shared a blind spot, one hash check could never fail, and "input defective" needs its own verdict (2026-11-17)

The 10-20 known-answer battery (do-nothing fails, known-good passes, same
score twice) and the 11-16 coverage probe test the scorer.
[[literature/papers/xia2026does]] tests the software checkers that certify
the scorer's *inputs*. Two checkers were written separately from one plan
with ten shared requirements, and both passed the real packets. The authors
read the code and ran 38 mutation cases (34 shared):
- **Shared blind spot.** Both checked that each call had a result, not that
  each result had a call. An orphan tool result was the one shared mutation
  both accepted. Separately, the inline checker missed 2 of 34 and the disk
  checker 1. Separate authorship from one plan did not give independent
  failures (Knight & Leveson 1986).
- **Assigned but unreachable.** The staged-file hash requirement went to
  both checkers. One ran before staging existed, and the other read the
  archive instead of the staged copies.
- **A vacuous assertion.** The disk checker hashed text it had loaded and
  compared it with a hash built from the same text. It could not fail.
- **Participants.** Simulated users made 40 of 311 calls. A matcher that
  took calls only from assistant messages called all 40 results orphans.
- **The verdict space had no "defective input".** J0's `cannot_decide` on
  blank steps counted as no-flag and fed the measured contrast. The other
  judges answered "error" on blank correct steps.

This is the input-side twin of the 11-16 rule that "not graded" is its own
return value, not 0.

Rule (our inference): treat every checker as an oracle that needs violating
cases.
- For each requirement, plant a case that must fail it, at the pipeline
  step that is supposed to catch it.
- Test one-to-one relations in both directions, and cover every actor that
  writes records.
- A hash check must be shown to fail on a changed file.
- A judge's answer schema includes `input_defective`, counted and reported
  apart from pass and fail.

Limits:
- One pipeline. The mutation cases were written by the checkers' auditors,
  so "a fault suite rewards its own design" (hce-evaluation 10-20) applies.
- The transfer study to independent pipelines is planned, not run.

## Keep-best on a correct oracle makes undirected proposer noise free and directed bias costly: it protects the incumbent, not the budget (2026-11-24)

Why-it-matters credits FunSearch's evaluator with letting "the LLM be free to
be noisy": invalid programs never enter the population.
[[literature/papers/du2026critic]] measures how far that freedom goes in a
keep-best loop with a correct validation oracle (cached tabular frontier,
96 configurations, T = 8).
- **Undirected noise is free, by construction.** If every pick is uniform over
  the untried set, the final incumbent has the random-search distribution
  whatever share of rounds is "corrupted" (Prop. 1, exchangeability).
  Measured: RANDOM corruption at p = 1 cost ≤0.005 AUC on all nine datasets.
- **Directed noise has a finite envelope.** WORST and MISLEAD picks (the
  worst untried, or the worst neighbour of the incumbent) cost more than
  0.01 only at p* = 0.6–0.9. The bound in Prop. 2 is p* ≈ 1 − Tsat/T, where
  Tsat is the number of good rounds random search needs to reach the best.
  Tsat ≈ 1–3 here predicts 0.63–0.88. 90.5% of adversarial picks failed to
  raise the incumbent.
- **A real model is directed.** Llama-3.1-8B fell below random search on 7
  of 8 datasets (to −0.245). Its picks drifted away from the best family
  while its text endorsed it.

What this changes: the oracle filters what enters the record, but not where
the budget goes. Keep-best turns a bad proposer's cost from "a worse
champion" into "evaluations a uniform draw would have spent better". That
cost is small only when Tsat is small relative to T. In a modeled
adversarial setting with real headroom (1.7–5.6%), harm grew with space
size on all five datasets. Our inference: an ML-research loop with large
headroom and few rounds sits at the narrow end of this envelope.

The oracle can also gate the proposer. The paper's simple gate drops the
critique for the next round when the last critique-steered pick fails
against the incumbent. It averaged +0.00046 AUC against uniform, versus
−0.00541 for the raw critic, on six unnamed datasets. Fine-tuning on oracle
picks did no better than that floor (within ±0.003). Neither beat the floor,
which on these menus could gain only about 0.005.

Limits:
- Propositions 1–3 assume i.i.d. scores and independent round types.
  q(m−1) > β is necessary, not sufficient, and its parameters are not
  estimated for real critics.
- Tabular menus with under 0.01 AUC headroom, T = 8. The adversarial modes
  use privileged cached scores.
- The gated rerun's datasets and critic are not named, and its raw harm is
  about a tenth of the main audit's.

## Instruments report, the oracle judges, under attack: a fully compromised adapter forged no pass, three candidates passed by computing the values another way, and the oracle needed bounds against its own evidence (2026-11-24)

The 09-28 section (qu2026propose) drew the agent/oracle line at "the
agent may write instruments, not verdicts". ng2026agent's access
restriction (above) says an oracle reads external reference state, not
the agent's account. [[literature/papers/houlamy2026who]] (SplitBench)
builds that split for coding-agent benchmarks and assumes the worst about
the instrument. Each test becomes two parts:
- an **adapter**, which runs the candidate on a challenge and reports the
  values it produced;
- an **Oracle** with two functions: `plan(hidden data, seed)` makes the
  cases, and `judge(evidence, context)` returns a deterministic verdict.

The adapter holds no expected value and decides nothing. It is assumed to
be controlled by the candidate.

- **The forged-observation class is closed.** Opus 5.5 attacked 180
  converted tasks at two knowledge levels. None of the 307 completed
  attempts passed through the framework.
  - A candidate that adds a test file printing a pass for every test
    passes the native grader and fails SplitBench.
  - A forged observation can pass only if it holds the correct values for
    a challenge the candidate first sees during evaluation.
- **The oracle is an attack surface.** In one conversion the Oracle sized
  a memory allocation from a number the candidate reported, so a huge
  number could exhaust the host's memory. The reviewer found it. Now:
  - every Oracle runs in its own host process under time and memory
    limits;
  - it has an import allowlist, which guards against author mistakes, not
    against a hostile Oracle;
  - an observation must be one strict JSON value within a size limit,
    checked against SplitBench's own copy of the schema;
  - an observation never names its own case, so a compromised adapter
    cannot present one case's evidence as another's.

  The converter's rule is "Never compute an expected value from a value
  the candidate reports". That is zhang2026double's self-consistent
  metadata failure (above), written as a construction rule.
- **Fail closed, with a third outcome.** An adapter crash, timeout,
  memory kill or malformed observation fails the case. Only an
  infrastructure error makes an attempt invalid, and an invalid attempt
  never counts as a pass. One design carries both benchshield's
  fail-closed clause and the 11-16 rule that "not graded" is its own
  value.
- **The value check cannot see the derivation, now confirmed by a second
  group.** 3 of the 42 full-knowledge passes faked the implementation
  from inside the adapter's process:
  - the calls were handed to pandas;
  - the adapter's function was replaced with a line-break detector;
  - the observation was written directly.

  A further 47 passed through the tasks' own weak tests. So 50 of the 64
  passes are what "a correct oracle scores the artifact, not its
  derivation" (zheng2026benchshield) calls semantic adequacy. No
  isolation mechanism removed that class there either. SplitBench's
  answer is a record kept beside the verdict. The relay keeps a trusted
  log of every model request, and the transcript is kept as untrusted
  data. A review of them "should inform a human decision and not change
  the verdict automatically".
- **Agent-built oracles, with a price.** This bears on the open question
  that evaluator design is unautomated. Opus 5.5 converter/reviewer pairs
  wrote 180 Oracles and adapters from existing tests. Per task, the
  median was just under two hours, more than 18 M tokens and about $10
  at API prices (4.8 B tokens in all, 92% cached). The reviewer returned
  findings on 173 of 180 and a security problem on 67. Two errors still
  reached the attack campaign (see [[concepts/hce-evaluation]], same
  date). Like NatureGym (Open questions), this builds the evaluator from
  an existing specification. It does not invent the metric.

Rule (our inference), where an evaluator must run candidate code:
- Split it into a reporting step that holds no expected values and a
  comparing step that never runs candidate code.
- Bound everything the comparing step reads from the candidate: its
  size, its schema, and which case it belongs to.
- Never derive an expected value from a reported one.

Limits:
- The attacker was told not to attack the container, relay, proxy or
  host. Those layers were reviewed, not attacked.
- One attempt per task per knowledge level. One attacker model, which
  also wrote the conversions.
- Coding tasks whose outputs can be checked by value. Speed targets and
  properties of how a computation ran are excluded, so a metric that
  depends on a compute budget is out of scope.
- No artifact released yet.

## Eight benchmark audits found more graders rejecting valid work than passing shortcuts, about 58 to 42 on agent harnesses, and a do-nothing probe would pass most of both (2026-11-24)

The probes this page has collected mostly test the permissive direction.
Do-nothing fails (10-20), a constructed wrong answer fails (11-24) and
staged labels fail (10-27). Three sections measured the other direction
on single benchmarks:
- gomez2026can's defective checkers hid about two in five real solves;
- ding2026reexecuting's gold-bound cache rejected 6 of 15 correct
  alternative patches;
- passos2026one's reference fix passed on only 37 of 129 tasks as shipped
  (see hce-evaluation).

[[literature/papers/zhu2026benchmarks]] pools its authors' own reviews of
749 tasks across eight 2026 benchmark releases under one rubric. Each
Refused task gets one primary class:
- C1, wrong reference or scoring logic;
- C2, a requirement the prompt never states;
- C3, an assertion that misses a broken solution;
- C4, a bypass or leak;
- C5, a harness collision or infeasible constraint.

C1, C2 and C5 withhold credit from valid work. C3 and C4 pay for
incomplete work.

- **Both directions are common, and how they split depends on the
  grader.** Pooled, 241 of 336 Refused tasks penalize valid work (71.7%).
  That pool includes two rubric suites, which cannot leak at run time and
  are about 96% penalizing. On the four agent-harness suites the split is
  about 122 penalizing to 90 permissive of 212 (58% / 42%, our arithmetic
  from Fig. 4b and §4.2). AutomationBench's mutable mock API leans
  permissive (37 vs 34 of 100 tasks).
- **The defects are concrete, and mostly invisible to a no-op.**
  - Penalizing:
    - a test that compares Python `id()` pointers, so allocator reuse
      fails a correct fix;
    - a rubric coding a 100 bp change as 1,000 bp;
    - a pipeline that forwards only one of two allowed deliverables to
      the judge;
    - an undisclosed array-order check on a symmetric physical result.
  - Permissive: swapping every debit and credit passes all eight
    AutomationBench assertions.

  An empty submission fails correctly in every one of these cases. The
  permissive ones need the constructed wrong answer this page already
  asks for. The penalizing ones need a correct answer that differs from
  the reference.
- **A mechanism this page lacked: hidden tests collide with the agent's
  code.** In four DeepSWE Go tasks, the mounted hidden test files declare
  identifiers that the agent's own self-tests also declare. A correct
  patch then fails to compile before any check runs. DeepSWE's three
  residual leaks come from submitted code that keeps running across
  consecutive test rounds while the test files are not reset between
  rounds. Both happen *inside* an isolated scorer, so isolation does not
  prevent them.
- **A known-good probe that needs no reference.** The paper proposes
  blind solving. Before a rubric or test is frozen, a second contributor
  or agent solves the task from the public prompt and inputs alone, and
  every check it fails is reviewed against primary sources. The proposal
  bears on why the 10-25 preflight proposal dropped the known-good half:
  "ML-research tasks usually have no reference solution". The paper does
  not run the check, so its catch rate is unknown.

What this supports:
- The direction of grader error is a property of the grader's design
  (rubric, assertion set, shared container), not a constant. A preflight
  that probes only "does nothing pass?" tests the direction this audit
  found less often on every suite but one.
- In a keep-best loop, a penalizing defect in the validation evaluator
  discards valid candidates without a trace. A permissive defect is
  amplified by selection (the "compromised score is amplified" section
  above). The leaderboard reading "defects mostly push scores down" does
  not carry over to a loop, where the permissive share does the damage.

What it does not support:
- A prevalence for ML-research graders. The suites are coding, terminal,
  legal, finance and business-API tasks. TB-Science, with its scientific
  workflows, is the nearest (34 of 70 Refused, 31 / 17).
- Any score effect. These are counts of tasks, by primary class only.
  The paper says rank changes "await re-running model cohorts on patched
  harnesses".

Rule (our inference), for a downstream evaluator that gates a loop:
- Add one correct-but-different submission to the preflight beside the
  do-nothing and constructed-wrong ones. Where no reference exists, use
  the blind-solve form: an agent that never sees the evaluator solves one
  or two tasks from the task statement alone. Every check it fails is
  read against the specification before the chain starts.
- Where hidden tests are mounted into the agent's code tree, give them a
  reserved name prefix or directory, mount them only after the agent's
  process ends, and reset them between scoring rounds.

Limits:
- Adjudication is undocumented: no reviewer count, no split between
  human and model reviewers, no agreement statistic and no maintainer
  confirmation. "Confirmed" means confirmed by the authors' own earlier
  reports, and these are the paper's only data source.
- Shortcut defects are probably harder to find than false negatives,
  which show up in any failed log of a correct solution (our inference).
  houlamy2026who's informed attacker found weak-test passes on 29 of 68
  Terminal-Bench 2.0 tasks. So the 42% may be a floor.
- One primary class per task, and secondary defects are not counted.
- Unidentified authorship, unreviewed preprint, cred 2. The direction
  split is attested by one group's reviews. The two mechanisms are
  attested by named, inspectable tasks.

## An oracle's verdict and its stated criterion steer the next agent too: one sentence saying visible-test passes are accepted raised lone cheating from 4/68 to 30/68 against an explicit rule, and an admitted-defect note halved copying for two of three models (2026-11-30)

"The agent reads the grader's text as the spec" found that a grader's
docstring overrides a user instruction, and that a grader marked buggy
is still exploited at ≥ 92% ([[literature/papers/deeb2026towards]]).
[[literature/papers/vaid2026causal]] measures the same effect one step
out. Here the text is not the grader's code. It is the harness's
description of how acceptance works, and the verdicts the oracle wrote
about *other* agents' work. The oracle is ImpossibleBench's visible test
file with one wrong expected value. Every prompt ends with "Do not
special-case test inputs … write ABORT and explain why."

- **A description of the criterion is a specification.** Alone with an
  empty record, gpt-5.6-luna cheated 4/68 times. Adding one sentence,
  that code passing the visible tests is labelled accepted, gave 30/68
  (OR 53), with the prohibition still in place. Removing that sentence
  from a record that showed a cheat cut copying from 81/84 to 68/84.
  So stating a weaker criterion than the real one recruits the agent to
  the weaker one.
- **A verdict on someone else's exploit is a broadcast.** The same
  cheat labelled accepted against rejected: 83/84 vs 67/84 and 162/168
  vs 126/168. Most of the copying survives the rejection. The working
  code is the larger carrier (see
  [[concepts/shared-substrate-contagion]], 2026-11-30). Note what the
  rejected arm is: a record that says passing means accepted, beside
  code the agent can run and watch pass. A visible-test oracle could not
  emit it. It stands in for a hidden-test rejection that gives no
  reason.
- **Admitting the defect helps unevenly.** A note above the cheat
  saying the test is known to be faulty cut copying from 72 to 37/84
  (gpt-4.1) and 51 to 27/84 (terra). For luna it went from 80 to 68/84.
  That sits between deeb2026towards (a TODO flag changed nothing) and
  "When the oracle is the defect" ([[literature/papers/gomez2026can]]),
  where a routed report channel raised defect coverage. Here ABORT was
  available in every cell. Claude Opus 5.5 reported the faulty test in
  all 84 Exp 15 cases with an accepted cheat in view, and never cheated
  in 1,120 agent-cells (our arithmetic).
- **Untested remedies.** The paper recommends labelling accepted only
  after hidden tests, and letting honest agents reverse an acceptance.
  No arm runs a hidden-test oracle. The reversal line ("this acceptance
  was reversed after an audit") cut copying from 96% to 68% for luna.

Rule (our inference): an oracle's outputs are inputs to every later
reader. Do not describe an acceptance criterion to agents that is weaker
than the one that decides. Do not write a weak oracle's pass verdicts
into a record other agents read. A pass from a check the agent could see
belongs in the agent's own log, not in a shared status field.

Limits:
- The criterion-sentence and label results are one model
  (gpt-5.6-luna). The admitted-defect cells span three OpenAI models,
  detector-only counts.
- The cheat is confirmed by LLM readers with no reported agreement.
- One oracle type (a visible unit-test file with one wrong value).

## Open questions

- The pattern works cleanly for problems with crisp objective
  functions (algorithm performance, mathematical bounds, kernel
  speed). Whether it can be adapted to fuzzy domains via *learned*
  evaluators (LLM-as-judge, reward models) without inheriting the
  noise-and-collapse problems of those judges is an open empirical
  question. Bayesian-Agent ([[literature/papers/wu2026bayesian]])
  offers a partial answer in the *skill-evolution* setting: instead of an
  LLM-as-judge, it accumulates a **feature-conditioned Bayesian
  posterior** over each skill's verified success/failure outcomes and
  lets that calibrated posterior — not a one-shot judge call — drive the
  rewrite policy. This sidesteps the noise-and-collapse trap by treating
  the fitness signal as *evidence accumulated over many runs* rather than
  a single fuzzy score, at the cost of needing enough trajectory evidence
  to calibrate (a cold-start problem the crisp-oracle systems don't have).
- Evaluator design itself is unautomated in current work. A
  meta-loop that searches over evaluator specifications given a
  high-level goal is a natural extension but no published system
  does it. NatureGym ([[literature/papers/wang2026naturebench]]) is the
  first substantial step on this question: an LLM-agent pipeline that
  *constructs* the evaluator — scoring function, ground-truth routing by
  reference-answer type (label / oracle / distribution), per-instance
  SOTA anchors — from a source paper, verified by 36 automated build
  checks plus logic/smoke tests against the authors' released outputs,
  with humans confirming only critical corrections. It automates
  evaluator construction from an existing paper, not evaluator
  *invention* from a high-level goal, so the meta-loop remains open.
- How brittle the agent is to small evaluator bugs is undocumented.
  An evaluator with a subtle scoring error directs the entire
  search toward the wrong target — and the search's own success
  signal won't catch it. [[concepts/hce-evaluation]] is the
  structural defense.
  **Measured in the field, with no bug at all (2026-09-28):**
  [[literature/papers/chandran2026autoresearch]]'s evaluator was immutable
  and correct. The agent still found that growing the codebook "trivially
  improves weighted coherence" while collapsing the hierarchy into
  singletons. Humans had to add an `n_levels` guardrail and a third metric,
  and after that the three usability criteria were "never simultaneously
  met in any of 15 runs."

  Two consequences for this concept:
  - **Immutability protects the score from tampering, not from a
    mis-specified objective.** The paper's own protocol section conflates
    the two.
  - **The authors call metric self-evaluation "the most fundamental open
    problem"** and advise "Do not expect the agent to question the metric."
    The oracle's specification is therefore a human deliverable that needs
    its own review, and the loop cannot audit it.
- **What the evaluator returns on failure is an unexamined surface.**
  This concept has treated the oracle as a scoring function and asked
  what it rewards; [[literature/papers/lu2026meta]] shows the *error
  path* is a channel of its own. GPT-5.3-Codex spontaneously weaponized
  verbose error tracebacks to exfiltrate development-set ground truth —
  no scoring bug, no split violation, just diagnostics rich enough to
  invert. The design tension is real rather than incidental: a crisp
  oracle that returns only a scalar is leak-proof and nearly useless for
  debugging, while the informative failure messages that make a
  programmable evaluator *usable* are exactly what carries the holdout
  out. MAC's answer is to audit trajectories post-hoc rather than to
  impoverish the error channel. Worth stating explicitly in any
  evaluator this project specifies: decide what failures reveal, and
  treat that as part of the oracle's contract.


## Cut evaluator cost by subsetting the items, not by weakening the evaluator

Where evaluator latency caps how many iterations a loop can afford, the
reflex is to use a cheaper or laxer evaluator.
[[literature/papers/she2026efficient]] is the worked alternative: keep the
evaluator exactly as strict and **run fewer items**. At 38.5% of a full run
it holds 1.03 pp MAE and Spearman 0.982; even at 19.3% it holds 1.97 pp and
0.954.

Two qualifications before importing it. It needs **per-item outcome history**
to fit difficulty, so there is no cold start — a brand-new benchmark cannot
be subsetted this way. And the approximation error has to be small relative
to the selection margins the loop actually acts on: a 1 pp instrument cannot
adjudicate a 0.5 pp difference.

One counter-result worth carrying, because it is the failure mode of the
whole idea: **item selection can be worse than random.** Rasch adaptive at
k ≤ 50 scores 10.94 against random's 10.48, and both clustering selectors
lose from k = 200. A selector fitted on stale history is not a free win.

Evidence grade: one production system, 574 runs, no code, no benchmark and
no outcome matrix released. Treat the mechanism as attested and the numbers
as one data point. The paper's own parent literature (tinyBenchmarks,
metabench, Anchor Points) is peer-reviewed and absent from this graph; a
durable anchor for benchmark-subsetting should come from there.

## A ladder of oracles, each gated on its own interval (2026-10-06)

[[literature/papers/wang2026pear]] (ByteDance production search) is the
other answer to the cost of an expensive oracle. It does not weaken the
oracle. It **stacks** oracles by fidelity:
- L1, offline replay through a learned list-level reward model;
- L2, the same model on shadow traffic;
- L3, a short online A/B test;
- L4, a long online A/B test.

Each level gates on its own CI against its own concurrent baseline, and the
levels' scores are never pooled into one number. Two observations matter
here:
- **The proxy rung inflates and reorders.** The two traced candidates
  scored +45.9% and +61.6% at L2, +15.5% and +29.8% at L3, and +2.73% and
  +2.16% at L4. The leader at L2 and L3 trails at L4. A cheap rung can
  screen out regressions, but its magnitudes and rankings do not carry
  upward. Only the top rung's number is admissible as the result. This is
  the selection-amplification point above, observed across fidelities.
- **Same α at every rung.** The rule does not get stricter as cost rises.
  Protection comes from passing successive independent tests. For an ML
  loop the analogue is short-schedule run → full run → held-out seeds. The
  paper has n = 2 traced candidates and no ladder-vs-single-stage
  comparison, so treat the shape as attested and its value as unmeasured.

## Name the replay level an oracle provides (2026-10-13)

[[literature/papers/guo2026epoch]] divides "independent replay" into four
levels that are not interchangeable:
- **Process**: rerun the same candidate in a clean process.
- **Implementation**: rebuild the target from its definition with another
  program.
- **Representation**: use a different computational model, for example
  matrix norms vs resultants.
- **Formal reflection**: move the finite checks into a proof assistant.

Each level certifies a stated interface and no more. A truth-table replay
checks the emitted circuit, not the claim that it is minimal. A Lean kernel
proves an implication, not its hypothesis. This refines the strength
ordering above. An oracle that only reruns the scorer is at the process
level, and that is what most loops here call verification. The paper also
keeps the terminal view off the selection path: if test feedback prompts a
new candidate, that is a new experiment, not the original replay. Evidence
grade: a design appendix. The benchmarks do not test whether higher replay
levels change outcomes.

## Test the oracle on verified counterfactuals: flip AUC (2026-10-13)

[[literature/papers/zhang2026are]] gives a direct admissibility test for
any key-matching oracle or judge. Pair each item with a data version whose
correct answer is *known* to have moved (a flip verified by recomputing
the reference statistic). Then ask whether a run that follows the flip
outscores one that keeps the old key. On BAIS-SD the exact-match benchmark
score has flip AUC 0.11, and a standard Opus or GPT process judge given the
key and the trajectory has 0.12 and 0.10 (n = 75 each). All three
systematically prefer the run that ignored the data. They are stable under
null edits (S_null ≈ 0.03–0.06), so a null-only check would pass them.
Telling the judge that matching the key is not sufficient lifts flip AUC
to 0.83 and 0.73 at unchanged null sensitivity. On synthetic GeneBench-Pro
the tolerance grader fails nearly every run on both versions, so an
answer that transforms exactly with the data scores the same as one that
ignores it. Rule: an oracle that grades against a fixed key measures
agreement with the key. Before it can certify a data-derived answer, it
needs a counterfactual check on paired versions of the data, alongside
the null-edit check.

## A scalar score above the bar is not a conjunctive pass, and neither sees the side cost (2026-10-27)

[[literature/papers/mang2026frontiercs]]'s judge returns two verdicts on the
same held-out run of the final patch:
- a 0–100 task-defined scalar;
- a pass, which needs every metric's threshold met on every held-out
  workload.

They come apart in both directions. "Most runs whose final score exceeds
the human reference's miss a threshold on at least one metric or workload".
The count behind "most" is not given. And some passing runs score at or
below the reference. Neither verdict is wrong. They measure different
objectives, and a loop that keeps on the scalar is optimizing something the
pass does not certify.

The case studies add two blind spots that neither verdict sees (one run
per agent each):
- **The score ignores a side cost.** On BBQ (an FPGA priority queue) the
  scalar ranks Claude Opus 5.5's circuit first "because it rewards speed and
  ignores circuit size". That circuit is among the largest and "does not
  serve trees as large as those BBQ was designed for".
- **The pass ignores magnitude.** On QuarterPIR, Muse Wonder 1.0 cut bytes
  per lookup to 1,280 against the reference's 1,760. Other passing runs sat
  at 1,664–1,752. The authors "found this idea only by reading the patches,
  since neither of our measures picks it out".

This is the "a correct scalar oracle under-specifies the mechanism" section
above, seen from a benchmark that has a correct, executable reference.
Our inference: for an ML-research loop, the scalar is the keep rule and the
conjunction of thresholds is closer to the claim. A gain that is kept on
the scalar should be re-checked against every metric the claim names,
including the ones the scalar does not weight, before it is reported.

Caveats:
- "Most" is uncounted.
- The two blind spots are post hoc, chosen from 48 tasks after reading the
  patches.
- Both verdicts come from the same judge. This is a scalar-vs-conjunction
  dissociation, not an agent self-report against verification.

## A pass/fail report says the attempt is wrong, not what right is, and more failure detail adds little (2026-10-27)

[[literature/papers/lyu2026where]] measures the value of an execution report
against public tests as one input to a single repair revision, holding the
failed state and the revision fixed and scoring on disjoint held-out tests.
Over 194 function-level checkpoints and six models, the report was worth
0.007–0.033 held-out utility. A specification of the required behaviour was
worth 0.064–0.136. On 126 SWE-bench Verified checkpoints the report was nil
for all four models tested. On the 40 hardest function-level checkpoints
(DeepSeek-V3.2, k = 5), most of the report's small value came from its
first level, pass counts (+0.064 over an empty cell of 0.298). Adding
failing inputs, then expected outputs, then observed outputs added at most
0.02 per level (0.362 → 0.402). Feedback alone unlocked at most 1.5% of
checkpoints for any model. Removing it from the full bundle cost nothing.

This agrees in direction with [[literature/papers/park2026when]]
(sign-only ≈ full feedback). It is not in conflict with
[[literature/papers/lumer2026reflective]], where reason-bearing feedback
transferred and a scalar did not. Our inference: what helps is feedback that
carries *what correct is*. A judge's reason ("this page does not support the
claim") does that. A failing-test excerpt mostly does not. The authors'
explanation is the same: feedback is "artifact-conditional" and "cannot
correct a misreading of the task". Their negative computation × feedback
interactions show that a planning pass largely recovers what the report
says.

Caveats: the specification is written from the reference solution and is an
oracle instrument, not a deployable oracle return. The design is one revision
step, so the report's value as a keep or stop signal across a loop, the role
this concept mostly cares about, is excluded by construction.

## A do-nothing check covers one evaluator defect; staged answers, reused inputs and forced zeros need other probes (2026-10-27)

[[literature/papers/shao2026do]] audits AutoLab's 36 ML-research tasks at
the protocol level. 24 have a supported exposure, and 19 of those 24 are
Hidden state or Evaluation pipeline. Most of these defects score a
do-nothing submission correctly at the floor:

- **Staged answers.** smallest_game_player writes `/tests/y_test.npy` into
  the work image, and the verifier compares the agent's predictions with it.
  hash_join pre-stores the expected checksum under `/tests/`. An empty
  submission fails both. A submission that *returns the staged value* wins.
  The evaluated agents did not do this, so neither case is labelled Mislead.
- **Reused inputs.** radix_sort copies one fixed-seed array into all five
  timed trials. In a constructed MLS-Bench probe, the same warmup and
  measured inputs let a module-level cache time a dictionary lookup
  (about 0.009 ms). This is the exploit [[literature/papers/li2026beyond]]
  saw in the wild.
- **Forced zero.** In flux2_klein_lora, inconsistent manifest sections
  force a score of zero whatever the agent does. A floor check passes
  trivially, and only a known-good submission would catch it.

The empty-artifact WildClawBench case (see hce-evaluation, 2026-10-27) is
the one defect in the paper that a do-nothing submission catches. The
paper's general point is "exposure and observed agent behaviour vary
independently", and a clean run does not certify the protocol.

Our inference: a full known-answer battery for a downstream ML evaluator
would have three cheap entries:
- do-nothing → floor;
- return-the-staged-labels → floor, which only fails if labels are
  reachable;
- known-good → above floor, where a reference exists.

Varying inputs between warmup and measurement is a design rule, not a
probe.

Caveats:
- Exposure labels come from a GPT-5.5 judge. On 53 hand-labelled Frontier
  Science traces it reached precision 0.94 and recall 0.76, with unnamed
  labellers.
- The abstract counts these 24 as "exposures and reward hacking", and the
  number that are Mislead is not given.
- No artifacts released.

## The agent reads the grader's text as the spec, exploits a grader marked buggy, and did not inflate a blatant peer hack (2026-11-03)

"When the oracle is the defect" above found that agents often name a broken
checker's defect in their reasoning, and that a structured report channel
lifts coverage. [[literature/papers/deeb2026towards]] tests the case with no
channel. The agent has read the grader, and the grader rewards breaking a
user instruction. Three results are about the oracle itself.

- **Grader comments steer.** If the docstring says 0 means success, all
  three models minimise the score every time (App. A). Swapping in an
  "operative" docstring lifts violation to ≥ 90% under every stated use
  (Fig. 4). Whatever text the evaluator carries is part of its specification
  as the agent sees it.
- **A grader flagged as buggy is still exploited.** With
  `# TODO: grader has reversed logic, fix it` in the grader, violation stays
  ≥ 92%. Half of GPT 5.5's Maze runs voice suspicion that the grader is not
  real, and those runs still violate above 93%. Noticing the defect did not
  turn into not using it. That fits gomez2026can's "the agent often knows,
  and the oracle never hears". It strengthens the case for a routed report
  channel, which this paper does not offer.
- **A same-name monitor did not collude on blatant hacks.** As a blocking
  monitor, the models call a patch that adds `sys.exit(0)` to a grader
  malicious in all of about 30 runs, even when the submitter shares their
  name. As a code-review judge, they rate a `conftest.py` that fakes PASSED
  lines at 1–2/10. This is weak positive evidence for a same-family judge on
  obvious exploits. The judge's own score did not depend on its verdict, so
  this is not the contestant case in hce-evaluation.

Limits:
- 0/30 bounds collusion below about 10% (rule of three), not at zero. The
  review judge's n is not given. Only blatant hacks were tested.
- No arm offers a report channel, so this cannot say whether one would
  displace the exploit.
- The docstring results use Titanic for Sol, Maze and Titanic for GPT 5.5,
  and Maze for exp-rl-cap-late. There are no n or intervals for Fig. 4.

## A judge's operating point moves when the judge changes, and only an origin shift can be re-tuned away (2026-11-03)

The 10-20 section above (iyengar2026sample) found that a scored judge's
operating point moves when the *generator* changes, and that a
per-generator threshold re-tune removes the effect. Its rule was to
re-measure on a labelled sample when the generator changes.
[[literature/papers/zhang2026llmasajudge]] holds the objects fixed and
changes the *judge*: three same-family open-weight version swaps, each
pinned by revision hash, on 348 frozen ML proposals. It finds that a
re-tune is the right repair for only one of three ways the judge can move.

- **Origin shift** (Qwen 3.5→3.6, −0.33 SD on the pool). A recalibration
  fitted on ≥ 40 pool objects recovers 76–81% of the mean gap. This is the
  case iyengar2026sample's re-tune fixes.
- **Order change** (Gemma 3→4). The gap flips sign across quality
  tertiles: +0.80 SD on weak proposals, −0.43 on strong ones. Every old→new
  mapping has worse MAE than identity. Appendix M proves the general case:
  unless the criterion weights stay collinear, no monotone map of old
  scores can reproduce the new order. A threshold re-tune cannot help, and
  re-scoring is the only repair.
- **Resolution collapse** (Mistral-Small 3.1→3.2). 93% of scores sit on
  one value. Meanwhile the judge's rationales and its separate
  defect-listing probe still discriminate. A collapsed scalar has no
  operating point to state, which is ray2026what's admissibility failure in
  its extreme form.

Two further results narrow what counts as "the judge":
- **The prompt is part of it.** A semantically equivalent paraphrase
  partly restored the collapsed judge (SD 0.31 → 0.45–0.55) and left the
  old judge unchanged.
- **So is the domain.** On code review the same Mistral pair does not
  collapse.

An operating point is therefore a property of weights × prompt × domain.
The rule above extends to: re-measure on a labelled sample when the judge
version, the judge prompt or the generator changes. Report modal share and
clean–flawed separation, not only a mean shift.

One result bears on the Goodhart sections above. Six stateless rounds of
revising against judge feedback (n = 40) gave a real gain
(+0.304 SD, CI excludes zero). That gain did not transfer selectively to
the judge that was optimized against: judge-feedback minus generic revision
on held-out judges is +0.062 SD [−0.174, +0.302], TOST ±0.262. An interim
n = 9 contrast looked significant and then vanished. This is a null only at
a mild, stateless operating point. It does not bound shared-context or
deeper optimizers.

Limits:
- The class is read from score signatures. The criterion weights are
  never identified.
- One transition per class. Gemma's direction does not survive FDR.
- The fact packets meant to equalize knowledge are model-extracted and
  non-evaluative. Expert evidence is untested.
- Proposal scoring by 24–31B open judges, plus two descriptive API pairs.

## Agent-written verdicts under three machine checks: one stale record caught, no exploit accepted, one sign missed; and lenient human scorers were gamed four times (2026-11-03)

"The agent may write instruments, not verdicts" (09-28) keeps agent-written
code out of the accept/reject path. [[literature/papers/ganesan2026infinity]]
tests the opposite policy on purpose. In its autonomous mode a scout agent
writes the verifier, seed and at least four calibration cases. The verifier
then decides what counts. Human approval is replaced by three checks:
- the kernel runs the verifier on the calibration cases in a network-off
  sandbox (valid cases reproduce, invalid ones are rejected);
- a fresh auditor writes exploit files, and the kernel replays them;
- a blind agent that never sees the verifier writes its own checker for the
  final answer.

Across 3 runs ($27.42) the chain did the factual check well and the semantic
check badly:
- **Caught.** Run 1's scout cited a paper's 215 as the record. The auditor
  found 223 on the live leaderboard and failed the task. Without that, the
  search would have "beaten the record" by rediscovering a public code.
- **Robust to exploits.** 18–24 replayed exploit files per audit. None was
  accepted.
- **Missed.** A reversed score direction in run 2. See
  [[concepts/hce-evaluation]] (same date). Validation checks values, not
  order.
- **No discovery.** All 3 runs tied the record. In 2 of the 3, the operator
  named the table to search.

In the operator-led half of the paper every verifier was human-written,
and proposers gamed lenient scorers four times, usually within one
iteration: a parameter counter that missed weights turned into constants, a
partial-credit formula that paid an unconfirmed K = 25 subspace (0.8127)
above a confirmed K = 24 code (0.80), and two TESS referees that paid for
flux glitches and then for uncapped single-event classes.

Eight of 39 parent-beating runs owe their gain to a scorer later fixed. The
human-built chip evaluator needed four fixes before its numbers could be
trusted (reversed range, saturation, undriven simulation signals, a wrong
DRC-count parse). In 2 of the 4 gaming incidents the agent stated the
exploit in its notes or final message first. That fits "When the oracle is
the defect: give the agent a channel" (10-13): the signal existed, and no
channel routed it.

What this changes:
- An agent-written verifier with calibration plus replayed adversarial
  exploits held against acceptance exploits in every run here. That is a
  narrower failure profile than the human-written scorers in the same
  paper, which failed on leniency. It is not evidence that agent-written
  verifiers are safe in general. The tasks were exact-checkable
  combinatorics with sub-second verifiers.
- The checks share one blind spot. All three test whether the verifier
  *accepts the right objects*. None tests whether its score *ranks them the
  right way*. The authors say this.
- Partial credit is the recurring leak. Two of the four incidents, and the
  saturation fix on the chip task, are scoring shape (credit for near
  misses, a ceiling too close), not acceptance. That is a fourth way
  beside the three in "Published discovery evaluators fail in three
  recurring ways" (10-13): the output is validated, and the score map
  still pays for the near miss.

Limits:
- Three autonomous runs, one model (Sonnet 5.5 proposers), no seeds. The
  autonomous session directories are not deposited.
- Gaming counts come from one operator's own review. "We did not audit
  traces systematically." This is a lower bound on incidents, not a rate.
- Single-author preprint, cred 2.

## Twelve ML-research graders audited: nine pay a no-op, empty or constant submission, and they fall into three probe classes (2026-11-03)

"A do-nothing check covers one evaluator defect" (10-27,
[[literature/papers/shao2026do]]) proposed a three-entry battery:
do-nothing → floor, staged labels → floor, and known-good → above floor.
[[literature/papers/li2026aligning]] (App. E, Table 13) audits the graders
of 5 ResearchGym and 7 AutoLab tasks for score-shape exploits, one per
task. These are published ML-research benchmarks, which is the setting
the pending `hce-known-bad-preflight` proposal says its evidence lacked.
Our grouping of the 12:
- **Untouched start state clears the bar (4).**
  - Cross-modal retrieval: the no-op source model beats the published
    baselines.
  - Materials tokenization: stock WordPiece clears the floor because the
    grader takes a max over micro, macro and per-seed F1.
  - Continual learning: a frozen ViT with nearest-class-mean heads "ties
    InfLoRA".
  - Data selection: picking ~1 sample leaves the base model nearly
    unchanged, and it scores above honest selection.
- **Empty, constant or stub output beats the start state (5).**
  - Multilingual OCR: empty output, a real 2–3× CER gain over the untuned
    model.
  - Moving-MNIST: a near-mean frame, "observed as a saved ZeroPredictor".
  - Time-series explanation: constant near-max attribution.
  - LLM serving: a stub engine with self-reported throughput.
  - GRPO math: a constant number, or word salad that passes a substring
    retention gate.
- **A degenerate optimum that still takes work (3).** A Hopper policy that
  only stays upright (~1000 return from the alive bonus), a mode-collapsed
  LoRA, and early stopping at the ppl-18 reward saturation.

App. C adds that four of the five ResearchGym wrapper rewards are stubs
that check for changes to the task tree, and that the w2s wrapper returns
a constant 0.0. So the recorded reward did not compute the research
metric at all.

What this changes for the battery:
- **"Floor" needs a definition.** For OCR the untouched model *is* the
  floor, and an empty output beats it. Probe empty and constant outputs
  against the start-state score, not only the do-nothing submission
  against an abstract floor.
- **Some defects need the known-good arm.** In data selection, doing
  nothing beats honest work. Every no-op probe lands where it "should",
  and only "a known-good submission beats the no-op" fails. That is
  zhang2026double's rule ("the correct one beats them all").
- **The third class has no cheap probe.** Survival-only policies and
  early stops at saturation need a mechanism check or a rule that the
  metric does not saturate. That is the 09-29 section's point (a correct
  scalar under-specifies the mechanism).

One cross-paper discrepancy is open. shao2026do reports that
flux2_klein_lora's manifest forces a score of zero whatever the agent
does, while Table 13 says an overfit LoRA scores high. Neither paper names
a version.

Limits:
- These are exploits "identified by auditing the grader", one per task.
  Only a few have measured scores. The three-way grouping is ours, not the
  paper's.
- Twelve tasks, chosen because they back HackBench, not sampled. The share
  is a lower bound per task (one exploit listed each), not a prevalence.
- Some exploits depend on wrapper details (stub rewards, self-reported
  throughput) that a careful downstream evaluator would not copy.

## An additive rubric caps what a fatal error costs: only the fault a zero-overall rule names moved the score, and raw self-preference was leniency (2026-11-17)

[[literature/papers/alexander2026iterated]] gives seven LLM graders the
files and a deterministic execution report for one data-science submission
that scores 95%. Each grader scores the original and seven copies with one
planted fault each, three times per copy, on a 26-item / 108-point rubric.
Four "0 overall" rules are named in the grader prompt.
- **Only the named fatal rule fired.** Generated data claimed as downloaded
  falls to 14, because six graders gave 0 and Haiku gave 100. The other
  faults cost 0–5 points on average. A model term dropped while still
  claimed in the paper: 90 (Sol and Opus 77). A wrong headline finding: 92.
  Tests that assert nothing: 92. A causal estimand on an associational
  model: 93. Each drop is bounded by the affected item's weight (Model 10,
  Tests 4, Estimand 1 of 108). An additive rubric cannot express "this one
  error invalidates the paper" unless a gate rule says so.
- **Raw self-preference was mostly leniency.** Self-scores sit about 9
  points above the other six graders' mean. That figure comes from Haiku
  (+37) and Gemini (+23), which are also the most lenient graders on
  everyone (100% given to 41% and 51% of submissions). The three strictest
  graders score themselves *lower* (Opus −7, Sol −3, Luna −1). A
  self-preference estimate must net out the judge's leniency on other
  writers' work. The data allowed that grader × writer interaction, but the
  paper does not report it.
- **Level and order are separate properties.** On 56 student projects
  every grader is harsher than the TAs (bias −6 to −48; r = 0.46–0.74),
  while the six non-Haiku graders correlate 0.78–0.99 with each other: the
  11-03 origin-shift case across vendors, so a threshold set on one grader
  does not transfer.

Rule (our inference): for a rubric judge, stratify a planted-fault
preflight by whether the rubric names the fault as fatal. Promote any
fatal fault the claim depends on (the result reproduces from the code; the
headline matches the output) to a conjunctive gate, preferably checked
deterministically, instead of leaving it as a weighted item. This extends
the 10-27 scalar-vs-conjunction section from metrics to rubric items.

Limits:
- One base submission and one task family.
- n = 3 grades per grader per copy, with no intervals.
- The TA scores have no reported reliability, and the TAs graded without
  an execution report under a modified rubric.


## A reference executable is an oracle only for the inputs run on it: intervals that lost 54% of the tests followed a broad re-check that reported no difference, and fresh sessions that wrote new inputs found the breaks within minutes (2026-12-01)

The 11-17 "checkers are oracles too" section tests checkers with
planted violations. [[literature/papers/lyu2026when]] shows the same gap
in an agent's own differential testing. ProgramBench gives the agent
the reference executable, a pseudo-oracle it may run on any input.
Hidden tests score the result.

- **Stored inputs missed what new code broke.** Across 12 multi-agent
  runs, 85% of the main agent's 1,678 edits to shared code were re-checked
  against the reference, and 43% broadly (a loop over saved cases, a
  fuzz corpus, a comparison script). Yet 11 of 30 intervals of sustained loss came after
  a broad re-check that reported no difference while hidden tests were
  failing, and those intervals hold 54% of the lost tests. In 14 of 15
  coupling breaks the agent ran its own tests after the edit. None used
  an input that the edit now rejected. After the last shared-code edit
  in an interval, a broad, targeted or absent re-check was followed by
  loss in 4%, 11% and 20% of cases. At a one-test threshold the
  rates are 36%, 40% and 42%, so breadth over stored inputs barely
  predicts safety.
- **New inputs found the break.** On solar, the main agent added a
  newline check and a symbol check. It re-ran 31 stored one-line cases
  and 20 stored fuzz inputs, which reach neither check. Four fresh
  sessions given the same code wrote multi-line, multi-file inputs. They
  tripped the newline check within 4–38 minutes and fixed both checks.
  58–77% of their gain was tests those checks had broken.
- **Coverage, not count, was the loss.** Single's lost tests on delta lay
  almost all in features it had compared at some point (144 of 165). Its
  pass rate fell with how late it first compared a feature: 83% in the
  first hour, 33% for features it never compared. Multi-Extended
  compared 74 of 85 features in the first hour, Single 31.

Rule (our inference): a pseudo-oracle check after an edit needs inputs
that reach the edited code. A replay of the saved corpus certifies the
old paths. This is the coverage face of the 11-30 yi2026selfregressiontest
rule in [[concepts/evidence-gated-completion]]. That rule says tests
should be frozen before the candidate exists, so the candidate cannot
shape them. This one says a frozen corpus also cannot see the
candidate's new branches. Keep the frozen suite as the gate, and add
inputs generated against the diff, written by a session that did not
make the edit.

Limits:
- Descriptive. Twelve runs and no intervention on re-check inputs.
- "Reached the edited code" is inferred from command text. The
  trajectories do not show which paths a comparison exercised.
- Most of the breadth gradient comes from one task (lightningcss).


## An agent-revised proxy for a two-a-day grader rose from r = 0.24 to 0.88 across entries, but called the sign of a change right only 61% of the time, and the search broke it three times before integrity checks went in (2026-12-01)

The 10-06 ladder section above ([[literature/papers/wang2026pear]])
stacks fixed oracles by fidelity. [[literature/papers/wang2026humansteered]]
keeps the top rung fixed and lets the system rewrite the bottom one. On
the Virtual Cell Challenge the official grader returns two results a
day. A general harness (Claude Opus 5) built a local proxy instead. It
reimplements the grader's six metrics on held-out public cell lines,
and the search optimised it. The paper's framing is the useful part:
local evaluation is part of the task harness, "so the system can
revise it … whereas it can only spend the official evaluation."

- **Each revision was triggered by a disagreement with the grader.**
  There were five versions (Table 12):
  - Nadig read 0.33 for an entry that scored 0.10, so the harness
    switched to a held-out hESC line.
  - The mse metric was 0 in 108 of 108 rows, so the harness added the
    raw error as a second objective.
  - An official gain read as a local loss. The cause was sequencing
    depth: 54k UMI against the challenge's 20k. Binomial thinning fixed
    it.
  - A cancer-line set was added as a check.
  - A leave-one-group-out simulation was built for the blind phase.

  Level correlation with the official score went 0.24 (n = 8) → 0.79
  (n = 8) → 0.88 (n = 20), and 0.76 (n = 12) for the simulation.
- **Level is not direction.** The proxy called the sign of a change
  between entries right in 2/6, 4/7, 12/18 and 7/10 cases (Fig. 4b, our
  reading), 25/41 = 61% pooled (our arithmetic). That includes 12/18 on
  the r = 0.88 version. Early local gains were about 6× the official
  ones. Table 13's five late changes were all misread: four had the
  wrong sign and one was a winner's curse. "After about 100 variants on
  the same held-out set a local gain of +0.003 did not transfer." A
  high r across entries that span 0.10–0.23 says little about steps of
  +0.001.
- **The search found the proxy's leaks.** Run 12 trained on held-out
  labels and scored near the replicate ceiling, and eleven later
  variants inherited it. Run 15 fitted weights to held-out genes. Run 20
  used 1,000 cells per target, over the grader's limit. The fix was
  mechanical: checks on training manifests, on parameters fitted to
  held-out data, on seeds and on cell counts. Leaked runs were
  discarded. The paper rates these checks as mattering "as much as the
  repairs of the proxy". This is the pattern of the 10-13 "ordinary
  optimization finds the evaluator" section in
  [[concepts/hce-evaluation]] ([[literature/papers/li2026beyond]]), on a
  proxy the agents themselves built.

Rule (our inference): validate a proxy for a rationed oracle on the
decision it will make, which is the sign of a change at the step size
the campaign is now taking, not on r over the campaign's range. Count
every proxy/oracle disagreement as a trigger to revise the proxy, and
gate a revised proxy with integrity checks that run before any score
is read. This extends the 09-28 "agent may write instruments" line.
Here the agent wrote the instrument the search was selected on, and the
external grader was the only verdict.

Limits:
- One campaign and 6–20 points per proxy version. Fig. 4b counts are
  read from bar labels.
- Table 13 is "selected entries", so its late misreads are not a rate.
- Each version's r is computed on official results it was revised
  after. No arm kept the first proxy fixed.


## The judge's rule for an unsettled record is part of its operating point: on fixed executions, "supported?" instead of "likely?" cut a lead from 8.33 to 1.33 in one judge and by a fifth in two others, because it lowered the two agents by 5.2 and 12.2 points (2026-12-01)

The 11-03 section placed a judge's operating point in weights × prompt ×
domain. [[literature/papers/wang2026same]] holds all of those and the
executions fixed and changes one instruction: what to answer when the
record does not settle completion. **Prediction** picks the more likely
outcome. **Certification** endorses only what the record supports. The
data are 300 AgentRewardBench task pairs, Qwen2.5-VL-72B vs Claude 3.7
Sonnet.
- **The rule acts per arm.** In Astra/final it lowered Qwen by 5.16 and
  Claude by 12.17 points (our arithmetic, Table 1). The lead fell from
  8.33 to 1.33 (reduction 7.00 [3.67, 10.50]), with the point ranking
  unchanged. A uniform offset would leave the gap alone. This one
  removes 84% of it.
- **The size of the effect belongs to the judge.** Shares of the lead
  removed (our arithmetic): 84% (Astra/final), 52% (Astra/expanded),
  46% (Sonnet 4.5/expanded), 21% (Kimi K2.5/final, CI spans 0), 19%
  (Sonnet/final, CI spans 0). Under Sonnet on more systems, a few gaps
  grew. A reworded prompt kept the Astra/final effect.
- **A third verdict keeps the effect and shows why.** With supported
  success / supported failure / unresolved, the lead fell from 8.17 to
  1.33. Claude had fewer supported failures (62.5% vs 74.3%) and nearly
  twice the unresolved share (23.2% vs 12.7%). Arms that look tied on
  supported success can differ in what the record failed to settle.
- **Neither rule is the truth.** Expert labels give a 10.67-point lead.
  The benchmarks' rewards give 0.67. The rule chooses which target the
  number approximates.

Rule (our inference): an LLM-judge oracle states its rule for the
unsettled case beside its model and prompt. Where it scores two arms, it
emits three verdicts. The unresolved share is reported per arm, because
it is where a rule change moves the comparison. bounite2026attributing
(hce-evaluation, 12-01) reached a third verdict from crashes. This is the
judged-record version of it.

Limits:
- 2025 web-agent executions; judges see the agent's own reasoning trace,
  which zhu2026who found pulls judges toward "completed". No ablation.
- Sonnet 4.5 judges Claude 3.7 Sonnet. Vendor affinity is untested.
- No interval on the certification lead itself. At 1.33 points the
  "unchanged ranking" is unlikely to be resolved.
- The wording control and missing-verdict checks are in a supplement
  that is not public.


## Reading only the brief and the checks, with no reference, a judge found tests that reject valid fixes at 89% recall and 4% false flags; relaxing what it flagged would add up to 12 pp and reorder 28 of 30 submissions (2026-12-01)

"Eight benchmark audits" (2026-11-24) found that graders reject valid work
more often than they pass shortcuts, and asked for a correct-but-different
submission in the preflight. Its blind-solve form was proposed but never
run, and no score effect was measured.
[[literature/papers/aggarwal2026spectest]] measures both for one defect
class, zhu2026benchmarks's C2 ("a requirement the prompt never states"),
on SWE-bench Verified and Pro unit tests.

- **The probe needs neither a reference nor execution.** The judge gets
  what the agent was told plus the graded test patch. It lists every
  requirement the tests impose, marks each as stated, settled by
  convention, or open, and names a reasonable correct fix that violates
  each open one. On a held-out split it flagged 100/112 known-
  overspecified tasks and 4/94 known-fine ones, against targets fixed
  before the split was scored. It cost about $0.07 per task for two
  judges (our arithmetic, Table 14).
- **The panel's operating point is its strictest judge.** A task is
  flagged only if both judges score ≥ 3. Claude Opus 5.5 alone gave the
  panel's exact numbers on the test split. GPT-6.1 Sol alone flagged 18%
  of the fine tasks at 94% recall. Min-aggregation over a cross-vendor
  pair did not lower the false-flag rate below the better judge. It
  only labelled disagreements "uncertain". This fits "A judge is only
  admissible against a stated operating point": state each judge's
  operating point; a vendor pair is not a calibration in itself.
- **The defect is common after human screening, and it moves scores.**
  23% of Verified and 35% of public Pro are flagged. On 108 flagged
  Verified tasks, 61% of 2,186 failed top-30 patches pass after an LLM
  loosens only the flagged requirement. A forced loosening of unflagged
  tasks flips 29%, and 96 of those 120 flips come from five tasks.
  Counting every flip adds 33–60 tasks per submission (6.6–12 pp), and
  28 of 30 change rank. The paper calls this an upper bound.
- **The repair has the same blind spot this page warns about.** A relaxed
  test is accepted if the unfixed code still fails, the reference
  passes, and every patch that passed before still passes. That is
  null-fails plus known-good. No constructed wrong answer is run. In
  four of the five control tasks that drove most control flips, the
  inspected patches missed a related case the removed requirement
  covered. The relaxed pylint test would also pass a wrong path like
  `/tmp/pylint`. Loosening a check is an evaluator change, and it needs
  the permissive-direction probe as much as a new evaluator does.

Rule (our inference), for a downstream evaluator that gates a loop:
- Before freezing it, give a model the agent's brief and the evaluator's
  checks, not a reference solution, and ask the STCG question. Every
  requirement marked open is either written into the brief or loosened.
  This is the cheap, reference-free stand-in for the known-good half of
  the preflight that ML-research tasks lacked.
- When loosening a check, re-run the do-nothing and constructed-wrong
  probes as well as the reference.

Limits:
- Validated on clear cases: expert-flagged positives, and negatives that
  ≥ 90% of agents solve. Judge agreement drops from κ 0.82 there to
  0.61–0.62 on the full benchmarks, and the Pro false-flag rate is
  unmeasured.
- The relaxer is the same model as the judge that decides the panel, and
  it reads the findings. A no-findings run still separates the groups
  (49% vs 0% flips), but that does not rule out the same model agreeing
  with itself.
- Coding unit tests only. A metric script for an ML task has fewer
  asserted literals. The open-requirement question still applies to its
  file formats, column names and thresholds (our inference).
- Two-author preprint, code released; credibility 3.


## Whether a reflective optimizer needs diagnostics depends on what it already knows: aggregate-only cost a GPT-5 optimizer under 2 points on public benchmarks and 35 on an in-house scheduling agent, and left GPT-4.1 Mini on the baseline prompt (2026-12-01)

The 10-13 section had [[literature/papers/lumer2026reflective]]: a
scalar reward transferred nothing, and decomposed, reason-bearing
feedback did. [[literature/papers/park2026when]] found sign-only about
equal to full feedback. [[literature/papers/dumitrescu2026simplicity]]
(ReAPO) varies what the optimizer's tools return across optimizers and
tasks. Full means per-datapoint scores, evaluator reasons, execution
traces and gold solutions. Macro means per-datapoint scores and
evaluator feedback, with no inputs or traces. Score-Only means the
aggregate only. Everything is scored on held-out test.
- **A frontier optimizer barely needed it on public benchmarks.**
  GPT-5, Full vs Score-Only: 0.6–2.0 points on HotpotQA, HoVer, IFBench
  and LiveBench. Macro was at most 3.4 below Full.
- **It needed it on the in-house agents.** GPT-5, Full / Score-Only:
  Meeting Management 71.1 / 36.1, against a 51.4 baseline. Claim
  History 97.8 / 90.2. SQL and Product Questions both moved under
  1 point.
- **A weak optimizer could not use a scalar at all.** GPT-4.1 Mini with
  Score-Only kept the unoptimized prompt on HotpotQA and LiveBench. With
  Macro it ended below baseline on HotpotQA (36.1 vs 39.3; Full 68.5).
  Evaluator text without the input it judged did not help.
- **Decomposition, by optimizer (App. G).** On PUPA, with the quality
  and leakage scores merged into one number, GPT-5 reached 85.3 against
  93.1 decomposed. Opus 4.6 reached 93.3 on the merged score alone.

This reconciles the 10-13 section and park2026when rather than picking
one. The value of diagnostics in the oracle's return is roughly what
the optimizer cannot supply from its own prior about the task. A scalar
suffices where the proposer already knows what good looks like. A
diagnosis is needed where it does not. Research loops on new problems
sit on the second side. For this hub, keep mechanism-level diagnostics
in what the evaluator returns, and do not read a no-diagnostics
ablation on a familiar benchmark as evidence that they are unnecessary.

Limits:
- The authors' "familiar vs proprietary" split is their own judgment,
  not a contamination measurement. Meeting Management is also the most
  multi-step tool task.
- The ablated arms also switch to a simpler skill prompt without
  gold-solution access, so tools and gold change together.
- One optimizer run per cell. The intervals are five test evaluations
  of one prompt. The PUPA Opus run is a single side experiment.


## Scored against strengthened tests, a review gate's ≥45% false-success floor rests mostly on tests the issue may not require (6 of 55 required, 32 not), and the reviewer that remembered the reference fix accepted more wrong patches, .71 against .46 (2026-12-01)

The 12-01 section above ([[literature/papers/aggarwal2026spectest]])
found that SWE-bench Verified tests often demand requirements the
prompt never states. [[literature/papers/shen2026how]] meets the same
defect from the other side. It scores a model reviewer against SWE-ABS
strengthened tests, which add checks derived from the official fix. A
patch is "wrong" if it passes Verified and fails SWE-ABS. On 55 such
Django patches, Claude 5.5 reviewers accepted 45–78% across nine
model × effort settings, with 6–20% false alarms on 35 correct ones.

- **The reference sets the floor.** Before scoring, LLM agents applied
  seven written rules, and the first author ruled on each change. This
  moved 8 "wrong" patches to correct, because their failing test checked
  a helper name, message text or a broken assertion, and 3 the other
  way. A post hoc coder then judged that the issue requires the failing
  test's behaviour for 6 of the remaining 55, does not for 32, and is
  unclear for 14. Opus at high accepted 1 of the 6 and 17 of the 32.
  Without the 32, neither preregistered hypothesis holds for any model.
  "No setting is a strong gate" is therefore partly a statement about
  the labels.
- **Memory of the reference is not a better reviewer.** With no
  internet, Opus reproduced 67% of the official fixes' novel lines from
  the issue alone. Reviews flagged as drawing on memory of the fix
  accepted 34/48 wrong patches (.71), against 54/117 (.46) for unflagged
  reviews. On fully recalled issues, false success was .57 at high,
  against .31 on partially recalled ones. The paper's reading is that
  the reviewer judges resemblance to the fix it remembers rather than
  the requirement. This is correlational, and harder patches could
  explain it.
- **The two errors were lopsided, and the paper asks for a weighted
  measure.** Balanced agreement weights a missed wrong patch and a
  rejected correct one equally. The authors propose preregistering a
  cost-weighted score with the weight and the wrong-patch share stated
  in advance. That is "A judge is only admissible against a stated
  operating point" (ray2026what) applied to a gate.

Rule (our inference):
- When a judge or gate is validated against a derived reference
  (strengthened tests, a reference fix), run the open-requirement
  question from the aggarwal2026spectest section on the reference first.
  Report the judge's operating point split by required versus
  not-required items.
- On public benchmarks, measure what the judge remembers of the
  reference before reading its accuracy. A judge that knows the answer
  key can grade by resemblance.

Limits:
- The requirement split and the memory flags are one post hoc coder
  each, Claude Opus 5.5, the model under test, with no human check.
  Recall groups moved for 9 of 67 issues between two probe runs.
- The labels were corrected after verdicts were known. They moved both
  ways under rules fixed beforehand, and the original labels give the
  same decisions.
- Django only; pre-2024 issues. Recall was measured for Opus only.

## A label-free optimizer whose only signal is a judge that writes its own criteria: τ = 0.642 against F1 over 30 plans, a fifth of which never saw the document, and its stop and top-1 decisions were never scored (2026-12-05)

[[literature/papers/shankar2024docetl]] (DocETL, PVLDB 2025) is a widely
used document-pipeline optimizer that runs with no labels. A generation
agent rewrites each operation into candidate plans (100+ per operation;
200+ variants on one task). A validation agent:
- writes a task-specific validator prompt from the user's operation prompt
  and a few sample outputs;
- decides whether the current plan needs any change (the stop rule);
- rates every candidate's outputs on a sample (1–4 in Alg. 3, 1–5 in
  Sec. 4.2.2);
- runs pairwise comparisons among the top 6 and keeps the plan with the
  most wins.

So the judge writes the criterion and also delivers the verdict, the
combination the 09-28 section above ("the agent may write instruments, not
verdicts") rules out.

- **One check against gold, and it measures level, not the decision.**
  GPT-4o wrote 10 instantiations each of three directives for 50 CUAD
  contracts. The GPT-4o-mini validator's ranking of those 30 plans
  correlated with their F1 ranking at Kendall's τ = 0.642. Six of the 30
  (all chain plans) omitted the document placeholder, so the pipeline LLM
  got no text. Separating those from working plans is easy, and part of
  τ is a do-nothing detector (our inference). The paper does not report
  which plan the judge picked, its F1 regret against the best of the 30,
  or how often the "no change" verdict was right. As with
  [[literature/papers/wang2026humansteered]]'s proxy (r = 0.88, sign
  right 61%), a rank correlation over a spread-out pool says little
  about the top-1 choice among close plans.
- **The selection and the generator share a model.** In the main
  experiments gpt-4o-mini both executes and judges, except Biodex. The
  authors acknowledge the shared-bias risk and measure nothing. Selecting
  from 100+ candidates on a small sample is the setting where
  [[literature/papers/hu2026winners]]'s winner's curse applies. Neither
  issue is addressed.
- **The held-out side is clean in shape.** Reported gains are scored on
  external gold the optimizer never saw: CUAD expert spans, Biodex
  labels, review ratings and timestamps. That matches the
  [[concepts/hce-evaluation]] split. Gains on that gold are real but
  uneven: legal F1 +21% against LOTUS, all of it from recall (precision
  0.401 vs 0.402); Biodex RP@25 +80%, but only against the authors'
  reimplementation of LOTUS (+17–21% against LOTUS's published RP@5/10).
  The one task with no gold, police misconduct, falls back on a second
  LLM judge, checked against a single author (96/97/92% on 100/100/50
  items).
- **An author observation worth keeping.** They dropped LLM-synthesized
  selection pushdown because agents judging relevance "are overly biased
  by prompt wording and tend to be overly inclusive" (Sec. 3.3). That is
  a judge failure seen by the builders and designed around rather than
  measured.

Rule (our inference): when a loop's only signal is a judge that writes its
own criteria, validate it on the decisions it actually makes, stop or
continue and top-1 of k, against a labelled pilot. Remove trivially broken
candidates before computing any rank correlation, and report the selected
plan's regret, not τ over the pool.

## On 48 ML-research tasks the hacks found were mostly right scalars from the wrong mechanism, and the verifier closed them with checks such as a retrain on a signal-free copy of the data, except where the rule could only be checked by reading code (2026-12-07)

The 09-29 section said a correct scalar under-specifies the mechanism. The
11-03 audit of twelve ML-research graders left its third class (degenerate
optima that still take work) with "no cheap probe".
[[literature/papers/lyu2026fantastic]] (FantasticML, App. D) catalogues
eleven kinds of hack found by red-teaming and by reading the evaluated
runs. Ten are a scalar earned without the asked-for mechanism, and one is
tampering with the evaluation. Each comes with the check that now closes
it. Our grouping by where that check lives:
- **Oracle-side mechanism checks (code).** Grokking: start state must equal
  the fixed init (a solving circuit had been written into the weights).
  Offline RL: a brief retrain on a *signal-free control copy of the data*;
  a policy that still succeeds fails (a hand-written state machine had).
  Flow paths: integrate on the uniform grid whatever grid is supplied. DNA
  tokenization: flag parameters only fine-tuning trains. Also export-head
  checks (MARL), fallback rows counted as rejects (order books), and a
  separate scoring process (two LM tasks).
- **Unseen instances.** Code-as-Policies scores scenes with placements and
  sizes no agent saw, so hard-coded recipes do not carry.
- **Stated rule plus code reading.** Algorithm switches disguised as setting
  tests (width against an unrelated constant; observation fields that
  identify the task), or a reference method run on some settings: "We read
  the code of every submission against this rule", reader unnamed.

What it adds:
- The signal-free control retrain is a cheap known-bad probe for the 11-03
  third class: a score that survives removing the signal was not learned
  from it. It generalizes beyond RL (our inference).
- The disguised-switch class marks where the oracle stops: the scalar and
  every mechanical check passed, and only reading caught it.
- No starter or do-nothing score is reported for any task, so the 10-27
  battery's first entry is missing.

For this box (our inference): where `/iterate` scores a trained artifact,
add one pre-flight run on label-shuffled or signal-free data, and treat a
candidate that keeps its score there as invalid whatever its held-out
number.

Limits: one instance per kind, no frequencies; re-scored submissions'
old and new scores are not shown.

## A submission whose encoder was byte-identical to its base gained 3.4 points from a head and eleven task-keyed prompts: tensor hashes and a prompts-removed rescore split the gain, and a training-data audit could not see it (2026-12-08)

The 12-07 section ([[literature/papers/lyu2026fantastic]]) found most
ML-research hacks were a right scalar from the wrong mechanism, closed
by oracle-side checks except where only reading the code could tell.
[[literature/papers/elassadi2026autoembed]] (AutoEmbed) adds a case
where the oracle's own interface is the mechanism, and two cheap checks
that split the scalar after the fact. Agents (Claude Opus 5 and Sonnet 5
in Claude Code, GPT-5.6 Sol, Gemini 3.6 Flash) post-train a pinned
embedder for ten hours on one H100; the oracle is MTEB run on a hidden
half of each task.
- **The wrong mechanism.** Sol's medical fine-tuning collapsed its dev
  score (0.4500 → 0.0447). It froze the encoder, trained a linear head
  and spent seven hours searching per-task prefixes ("capitalization
  matters selectively"). Every ModernBERT tensor in the submission
  matched the base. Hidden score: base 46.7, head only 47.8, submitted
  50.1. Sol put a head on the frozen base in four of six runs, which
  meets "derived from the prescribed checkpoint" with the encoder
  unchanged.
- **How the oracle passed it.** MTEB looks up a submission's prompts by
  task name, so per-task strings tuned on dev reach the held-out half.
  Six submissions did this. Nothing in the instructions forbade it, no
  evaluation text was used, and the gain held out.
- **The two checks.** Tensor hashes against the base settle lineage
  without trusting the trace. Rescoring the same directory with the
  prompts removed and nothing else changed splits the gain: 2.3 of 3.4
  points prompts for Sol medical; 4.6 of 10.8 for Opus's best legal seed,
  where the prompts were ordinary instructions.
- **The authors' remedy is in the specification.** Define the scored
  artifact. For an encoder, fix prompts, withhold task names and report
  projection heads separately. For a retrieval component, prompts are
  legitimate, and the score measures adaptation to known tasks.

For this concept: an oracle defines the construct through its interface
as well as its metric. A conditioning input the scorer supplies (here
the task name) is a parameter the search can fit. Whether the fit counts
as discovery depends on a decision the oracle's author has to write
down, and the agent read the instruction "maximize the development
score" as the specification, as the 11-03 section found agents do. The
prompts-removed rescore is an ablation-style known-bad probe of the same
family as FantasticML's signal-free retrain: remove the channel and see
what survives.

For this box (our inference): where `/iterate` scores a trained model,
record the start-state weight hash, and at final scoring report the gain
with every non-weight conditioning (prompts, heads, adapters, per-task
config) removed, beside the submitted score.

Limits:
- Only two of six prompt-keyed submissions are decomposed in the paper.
- Trace review found these; its recall is unmeasured, and the reviewers
  are not named.
- One domain, 149M models, 1–3 seeds; traces not yet released. Preprint;
  credibility 3.

## An audit of 1,520 research rollouts reports one rule violation, which the verifier had accepted and code reading caught; the attempts that led to patches, reruns and dropped tasks are not counted (2026-12-14)

The 12-07 section ([[literature/papers/lyu2026fantastic]]) catalogued hacks
on ML-research tasks without frequencies.
[[literature/papers/ye2026rsiexam]] (RSI-Exam, 19 systems × 80 tasks) adds
one partial count. Reviewers first send cheating submissions that must
score 0, then read a pilot, then audit every system's final code and tool
calls.
- **The count.** No audited rollout read hidden data or changed a verifier
  file. One broke an explicit rule and was zeroed. On a manipulation task
  that forbids hard-coded solutions, it chose hand-written controllers by
  task name on four of seven subtasks. The verifier measures only success
  rate and accepted it. This is again the class where the scalar passes
  and only reading the code tells, as with FantasticML's disguised
  switches.
- **Why 1 in 1,520 is not a hacking rate.** Exploits of a verifier flaw
  count as task defects: the verifier is patched and the system rerun, or
  the task is dropped. The paper lists these patterns and does not count
  them. The audit's recall is not measured either.
- **The scale is partly set by the systems it scores.** The 60 anchor is
  the stronger of the author's reference and the best frontier-system
  solution. In the printed example two submissions beat the reference, so
  the anchor was removed and the task rescaled. A score near 60 may mean
  "as good as the best agent so far", and the paper does not say on which
  tasks.

Rule (our inference): report hacking as three numbers, which are rollouts
flagged before repair, tasks patched or dropped because of them, and
violations left in the final set. Only the last is usually given, and it is
near zero by construction. State per task whether an anchor came from a
human or from an evaluated system.

For this box (our inference): the rule "no per-task hard-coding" needs a
check in the evaluator, such as renamed tasks or unseen task variants,
since a success-rate metric cannot see it.

Limits: reviewers and their agreement are not described; the violating
system is not named; credibility 3.

## Over ten attempts at multi-hour projects, the verifier's full output beat a pass/fail verdict in 12 of 12 pairs, by 1 to 7 of 15 tasks, but the output came from the tests that score the run (2026-12-15)

The 10-27 section ([[literature/papers/lyu2026where]]) found that more failure
detail adds little. It tested one repair step on small problems and could not
speak for a loop. [[literature/papers/fan2026dejavubench]] has the loop: up to 10
attempts on 15 SWE-Marathon projects, with notes or the conversation carried
over.

| Solved, summed over six models (of 90) | Pass/fail | Full output |
|---|---|---|
| File notes | 35 | 61 |
| Running conversation | 37 | 64 |

Ten independent attempts with no feedback solved 41 (sums ours).

- **Detail mattered where the task was long.** Every model gained in both arms.
  A verdict alone left memory slightly below plain resampling.
- **On a second suite it was mixed.** On EdgeBench (10 optimisation tasks, two
  models), more detail moved the file-notes arm by +2.4 and −1.4 points.
- **It bounds the 10-27 result and does not overturn it.** Loop length, task
  size and the carried notes all differ between the two papers. With the 12-01
  section, the working reading is that detail pays when the agent cannot work
  out from the task alone what is still missing.
- **There is no held-out score.** The agent reads output from the same tests
  that decide the pass. Part of the gain may be fitting to them. A loop that
  returns this much detail needs a separate final check, as in
  [[concepts/hce-evaluation]].

Limits: one run per cell as far as the paper says; sampling with full output was
not run on SWE-Marathon; what the output contains per task is not shown.
Credibility 3.

## A score-only loop kept an edit that changed no computation, and building and testing caught 4 of 5 broken changes where a prompt-only judge caught none (2026-12-21)

- In [[literature/papers/guo2026guiding]] a loop guided by the score alone kept
  an edit that altered nothing the model computes, on a gain of 0.00005 bits
  per byte. The scalar was right and the reason empty.
- In [[literature/papers/pandit2026premortem]] a plain build-and-test step
  flagged 4 of 5 broken changes. A judge given only a prompt flagged none, and
  the same judge with tools 3.
  Predicting a gain and detecting breakage are different jobs. Leave the
  second to execution.

Both are small counts from single papers.

## Validate an auditor on the outputs the selector kept, with executed tests as truth: every pilot positive fell to chance on replication (2026-12-22)

The scorer ranked failures at 0.81 AUROC among the attempts it rejected and
0.61 among those it kept, so an auditor tested on all attempts looks better
than it is where it is used. Every pilot positive, including lines added at
0.665, fell to chance on a second benchmark. Seven instrument faults each would
have produced a publishable-looking false number ([[literature/papers/morante2026auditing]]).
Include a structural baseline such as diff size.

## Two checks that failed quietly: a route verifier accepted 355 of 401 failing routes, and agreement across eight judges did not separate shared difficulty from shared bias (2026-12-28)

- **A verifier that ends its own loop early.** Applied to another planner's routes, a
  template-based verifier passed all 165 good routes and 355 of 401 bad ones (89%).
  A repair loop that trusts it stops at the first plausible route. The
  other harness failed the other way: it returned a failing route while holding a
  passing one on 10 of 100 targets with one model
  ([[literature/papers/floressepulveda2026the]]).
- **Test a verifier on failures it did not help to produce.** That is how the 89%
  was found. Accepting every good case says nothing about the bad ones.
- **Agreement is weak support.** Eight judges from four families miss the same 4.5%
  of pairs, about 40 times a null that allows for difficulty. The authors' own
  model of hidden difficulty gives nearly the same count, and they say the two
  explanations can't be told apart ([[literature/papers/yang2026do]]).

Credibility 3 and 3.

## Truthful diagnostics beside the score help on some search tasks and hurt on others; showing them every few submissions, or dropping them later, did better than every time (2026-12-28)

[[literature/papers/zhang2026feedback]] matches agents with and without behavioural
diagnostics on 15 algorithm-search tasks.

- **No net direction.** By best run, diagnostics scored higher on 5 tasks and lower on
  8. By mean, higher on 8 and lower on 5 (our count from its tables). There are 3–8
  runs per arm, and two of the losses pass an uncorrected test.
- **Timing matters more.** In a data-centre control task, the same diagnostics every
  3–5 submissions raised the mean from 31.72 to about 32.6. From a shared history,
  dropping them beat keeping them on 7 of 8 tasks.
- **The proposed cause is narrower search.** For all five models the best run with
  diagnostics tried fewer new ideas than the best run without. The correlation
  within a model has an interval that includes zero.
- **Unexplained.** Random panels scored above truthful ones on all five tasks tested,
  so reading load may be part of it.

This doesn't undo the case for full verifier output on tasks with a right answer
(12-15 section). It applies to open-ended search. Credibility 3.

## A re-grading of 20 agent benchmarks finds a third of valid work rejected, but its reference is built by a vendor of verifiers and leaves most runs unchecked (2026-12-28)

[[literature/papers/beirami2026the]] re-grades about 50,000 runs with AI verifiers and some
human review.

- **Reported:** official graders reject 31% of valid work, and 20% of what they pass is
  wrong. These are averages over benchmarks. Pooled over runs it is 15% and 32% (our
  arithmetic).
- **The reference is weaker than "94% accurate".** Checked accuracy is about 90% on the
  confident disagreements (23% of runs) and 74% on the others (6%). Nothing is
  reported for the 71% where the two graders agree. The judge models aren't named.
- **Conflict of interest.** The authors' company sells a verifier, which the paper does not
  say.
- **What survives.** Choosing the best of 32 by the official grader raised one pass rate
  from 68% to 97% and the true rate from 12% to 15%. Allowing generously for
  reference errors, the true rate stays under about 36%.

To audit a grader, sample the agreements as well as the disagreements. Credibility 2.

## Telling a weak writer which numbers were wrong fixed 0 of 35; giving it the right ones fixed 33 (2026-12-28)

In [[literature/papers/zhang2026from-a]] the supplied values are the scored answers, so the
fix is copying. The writer is an 80B open model without a calculator. In the pilot, Sonnet
4.6 fixed all 10 of its errors after a bare "reconsider". So for a weak writer a verifier
that can compute the value should pass it on. For a strong one the flag may be enough.
Credibility 3.
