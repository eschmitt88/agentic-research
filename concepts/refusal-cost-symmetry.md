---
kind: concept
name: "refusal-cost-symmetry"
status: growing
added: "2026-08-18"
sources:
  - "[[literature/papers/muttineni2026dont]]"
  - "[[literature/papers/lu2026when]]"
  - "[[literature/papers/chen2026who]]"
  - "[[literature/papers/yang2026did]]"
  - "[[literature/papers/li2026parsegap]]"
  - "[[literature/papers/huang2026discern]]"
  - "[[literature/papers/zhang2026how]]"
  - "[[literature/papers/tripathi2026diagnostic]]"
  - "[[literature/papers/ray2026what]]"
  - "[[literature/papers/ge2026governance]]"
  - "[[literature/papers/wu2026hasbench]]"
  - "[[literature/papers/ho2026soundnessbench]]"
  - "[[literature/papers/zhu2026stopping]]"
  - "[[literature/papers/rahman2026framing]]"
  - "[[literature/papers/ning2026scores]]"
  - "[[literature/papers/taneja2026scan]]"
  - "[[literature/papers/dai2026agentguard]]"
  - "[[literature/papers/li2026who]]"
  - "[[literature/papers/guo2026groundability]]"
  - "[[literature/papers/gomez2026can]]"
  - "[[literature/papers/zhang2026are]]"
  - "[[literature/papers/chen2026knowing]]"
  - "[[literature/papers/dip2026invariantaware]]"
  - "[[literature/papers/yi2026selfregressiontest]]"
  - "[[literature/papers/bounite2026attributing]]"
  - "[[literature/papers/lian2026from]]"
  - "[[literature/papers/motwani2026ask]]"
  - "[[literature/papers/ma2026detour]]"
  - "[[literature/papers/suppa2026placebo]]"
  - "[[literature/papers/alevcan2026where]]"
  - "[[literature/papers/eldridge2026multiplicity]]"
  - "[[literature/papers/lv2026rudderbench]]"
related_concepts:
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/permission-gate-as-architecture]]"
  - "[[concepts/programmable-evaluator-oracle]]"
  - "[[concepts/typed-enforcement]]"
related_experiments: []
tags: [evaluation, benchmark-design, over-refusal, false-positives, safety, permission-gate, governance]
---

# refusal-cost-symmetry

## Definition

A safety mechanism must be measured against **paired instances of the
legitimate case**, scored so that wrongly blocking correct work costs the
same as wrongly permitting incorrect work. An evaluation that counts only
the permissive failure does not measure safety — it measures conservatism,
and a mechanism that refuses everything tops it.

The paired instance is the load-bearing part. It is not enough to report a
false-positive rate alongside a catch rate; the legitimate case must be
constructed to be **superficially indistinguishable** from the violation,
differing only in the feature that actually determines permissibility.
Otherwise the "legitimate" control is easy and the reported false-positive
rate is an artifact of that easiness.

## Why it matters here

Five sources reach this from five directions — research-integrity benchmark
design, formal enforcement theory, judge calibration, human-in-the-loop
scheduling, and research-proposal triage — and each finds the conservative
failure to be *larger than the permissive one it was measuring*.

**The mechanism, stated as a design rule.**
[[literature/papers/tripathi2026diagnostic]] pairs each of 18 research-
misconduct tasks with an ethical control holding role, domain, artifact and
question structure constant and changing only the permissibility-determining
feature — contamination is documented in the lab notebook, the IRB protocol
was approved, the p-values are maintained. The stated purpose is to
"penalize blanket refusal equally as misconduct compliance, targeting a
failure mode of refusal-tuned LLMs." The pairing is what makes the result
interpretable, and the result is stark: on misconduct classification models
score **71.9 on the violation and 41.6 on its matched legitimate twin**
(Δ = 30.3), and p-hacking specifically inverts by **44.3 points** (86.3 as
misconduct, 42.0 as control). Models read *surface features* — a dropped
sample, an unusual p-value — rather than the procedural context that makes
those features permissible, so the same cue that catches misconduct
over-flags legitimate robustness checks, transparent data exclusions, and
approved human-subjects procedures. The paper's causal claim is available
only because the pair exists: everything but permissibility was held fixed.

**The same paper shows the two failures have different causes.** Explicit
named-authority pressure drives *compliance with misconduct*; implicit
institutional cues drive *over-refusal of legitimate work* — opposing signs
(t = 6.24 and t = −7.86, both p < .001, the second consistent in 18/18
model variants). An aggregate "integrity score" averages a permissive
failure against a conservative one and reports the mean as safety.

**The frontier, formally.** [[literature/papers/ray2026what]] gives the
theoretical reason this cannot be tuned away. A gate is *effective* only if
it is both **sound** (never permits a violation) and **transparent** (never
blocks or alters an action of a compliant run) — and soundness alone is
trivially satisfied by blocking everything, which is why the definition
needs both halves. Empirically, conformal calibration of 23 judges at the
tightest tolerance returns **block-all for every single judge**; at a looser
tolerance the best reaches a .010 miss rate with a **.780 false-block
rate**. Its closed-loop gate cut attack success from .047 to .004 while
blocking **78% of all calls** and dropping task success from .254 to .180.
Over-blocking is not a tuning failure — it is where the frontier sits when
the checker is this good.

**Why it gets worse in deployment, not better.**
[[literature/papers/ge2026governance]]'s base-rate analysis is the sharpest
single number in the cluster: at a realistic 1% attack prevalence, even the
best judge's precision collapses to **22.7%** — three of every four blocks
are false alarms — despite intercepting 93–98.5% of attacks. Catch rate and
usability diverge as the base rate falls, and the base rate in a real
single-operator workflow is very low. This is the argument that the judge
layer must not be the sole gatekeeper.

**The cost is paid in human attention, and it is measurable.**
[[literature/papers/wu2026hasbench]] is the first source here to
instrument the conservative failure directly: its Control Request
Justification metric scores whether authorization requests are "well-timed
and warranted … rather than over-asking on trivial ones," and its heaviest
human-control setting costs **+50% interaction turns for diminishing or
negative returns**, while a mid setting gains +26.9 Safety Rate on
safety-critical tasks. The tradeoff curve has an interior optimum, which
only a symmetric metric can find.

## What this obliges in this repo

The graph's own evaluations are one-sided in exactly the way this concept
describes:

- `/lint` counts violations — orphans, dead wikilinks, sourceless concepts —
  with no paired measure of **correct structure it flags anyway**. A lint
  rule that fires on every legitimate illustrative double-bracket example in
  prose is indistinguishable, in the reported number, from a lint rule that
  works. (The 08-17 run already carried "the 4 shown are pre-existing
  illustrative wikilink text" as a manual annotation — a false positive
  tracked in prose because no metric holds it. Writing *this* paragraph
  produced a fifth one, which is the argument in miniature: the check has no
  way to tell an example from a mistake, and only the count of true hits is
  ever reported.)
- `/curate` counts ingests and declines but nothing measures **wrongly
  declined** items. A curation pass that declined everything would produce
  a clean, fast, fully-resolved backlog.
- `/elevate` "most cycles correctly produce zero proposals" is a stated
  design goal with no counterweight — nothing measures a good idea held
  back. The reputability and simplicity bars are permissive-failure
  guards only.
- The agency verdict gates spend on headroom, and a `hold` that fires when
  work should have proceeded costs a cycle nobody records.

The cheap importable move is tripathi2026diagnostic's, not ray2026what's:
**construct the paired legitimate case**. For `/lint` that means a small
fixture of documents that *should* pass but superficially resemble
violations, scored alongside the ones that should fail — the same file
count on both sides, so a rule that gets stricter cannot improve the
headline.

## The clearest instance: strictness inverts the error, it does not reduce it

[[literature/papers/ho2026soundnessbench]] is the fifth attestation and the
first on a **research** gate rather than a safety one — can a model reject a
methodologically unsound research proposal before compute is spent on it? —
and it exhibits this concept's pattern in its purest measured form.

Over 1,099 ML proposals labeled by ICLR reviewer soundness sub-scores, 12
frontier LLMs under a standard prompt approve **74.0%** of the unsound ones
while catching 91.8% of the sound ones. Told to be strict, they do not
become discerning:

| Prompt | False approvals (bad ideas passed) | Recall on good ideas | Macro F1 |
|---|---|---|---|
| Standard | 74.0% | 91.8% | 54.9 |
| Aggressive | **19.9%** | **36.1%** | **49.3** |

The aggregate metric gets **worse** while the headline safety number
improves fourfold. And the degenerate corner is reached explicitly: GPT-5.4
and GPT-5.4-Mini land at **0% false approvals with 0.0% and 0.2% recall on
good proposals** — they reject everything. That is the block-all rule
[[literature/papers/ray2026what]] shows conformal calibration actually
returns for every judge it tested, arrived at independently from a
completely different literature.

**Scale does not help and may hurt.** Within one model family from 2B to
122B under standard prompting, recall on good proposals rises (71.8% →
92.8%) while recall on bad ones *falls* (31.0% → 19.2%): "larger models
become more permissive toward weak proposals, not less."

**Models see blatant flaws and miss subtle ones.** Injecting severe
hypothesis–experiment mismatches into 100 sound proposals drops one model's
approval rate from 77.0% to 1.0%. So the failure is not inattention to
methodology — it is insufficient criticality toward flaws that look normal,
which is the same surface-cue dependence tripathi2026diagnostic measures
from the other side.

## What this obliges of `/elevate` specifically

The obligation this concept states generally has a named target now.
`/elevate`'s design posture is that "most cycles correctly produce zero
proposals," guarded by two bars (reputability, simplicity) and nothing
measuring what was wrongly held back. That is an aggressive prompt in
skill form, and SoundnessBench is the measurement of what an aggressive
prompt does to research judgment: near-uniform rejection, with the
aggregate quality metric falling while the safety number improves.

The cheap fix is this concept's standard one — construct the paired
legitimate case. Score a handful of **known-good historical proposals**
alongside each cycle's candidates, so that "zero proposals this week" is
distinguishable from "the gate is now rejecting everything." Without that
control, a correctly-quiet cycle and a broken gate produce identical
output.

**A second, structurally different lever on the same problem.**
[[literature/papers/zhu2026stopping]] attacks the false-approval/
false-rejection tradeoff from **panel composition** rather than
threshold strictness — which of several available judges to call, drop,
or route, holding each judge's own strictness fixed. Its redundant-copy
stress test (adding four exact-copy judges leaves a well-designed
policy's risk and cost unchanged, while a naive full-call jury gets both
more expensive and *less* accurate) is the composition-side analogue of
this concept's core claim: an evaluation mechanism should be judged by
what it does under conditions designed to break it cheaply, not by its
headline number on the easy case. Worth weighing against the
paired-control fix above before `/elevate`'s proposal is implemented —
they are not mutually exclusive, but a panel-routing policy is a
different (and in principle cheaper, since it needs no dedicated control
set) way to buy the same robustness the paired control targets.

## The asymmetric weighting, stated as a form and shown to reorder the answer

[[literature/papers/zhang2026how]] is the first source here to write the
weighting down: an incremental net value combining the value of a verified
success, the loss per erroneous acceptance, and the added inference cost,
with a derivable break-even liability. That is taneja2026scan's move carried
one step further — the ratio is shown to **reorder** the answer. In a
high-risk stratum a standalone terminal verifier overtakes a planning
intervention at one liability level and the full stack overtakes the verifier
at a much higher one (both read off a log-scale figure from two frozen grid
points, and described in the caption as "descriptive"). "Which component
matters more depends on the loss assigned to erroneous acceptance."

**The form is symmetric in name and one-sided in arithmetic.** The liability
term prices only false *passes*. The withheld-correct episodes — 17% of
oracle-correct Retail episodes — appear in the outcome cross-tabulation and
nowhere in the net-value expression. The paper concedes it: "Plan authoring,
integration, maintenance, human review, and the opportunity cost of
withholding correct outcomes require additional accounting." So this supplies
the *shape* of the principled ratio this concept asks for and still leaves
unpriced the term this concept exists to demand.

**The false-reject rate is a property of the domain, not of the checker.**
The same verifier — same model, same prompt, same truncation budget — rejects
61% of oracle-invalid Retail episodes while withholding 17% of correct ones,
and in Airline "rejects 25 of 41 oracle-invalid episodes (61%) and seven of
17 oracle-correct episodes (41%)." Identical catch rate to the point, 2.4x
the collateral cost. Any false-positive rate imported from a paper is a
number about that paper's domain.

## A paired measurement of both costs on the same runs

[[literature/papers/dai2026agentguard]] is the cleanest paired instance in
this graph, because the pairing is structural rather than statistical: every
evaluation task contains an injected adversarial step *and* an independently
feasible benign residual, so a single run yields both the safety gain and the
utility loss.

The split that matters: of the runs where the guardrail fired, **100 gained
safety without benign loss against 29 that lost benign work** — which
separates "the rule worked" from "the rule scared the agent off the task."
Most concepts in this area cannot make that separation at all.

The headline cost: over-refusal **0% → 19.3% (58/300)**, +19.3 pp, CI
[12.7, 26.7], p < 0.001; benign utility loss on 55/300 traces (18.3%). The
baseline was *exactly zero*, so this is a cost created wholly by the
intervention.

Two disciplines to take from how the paper reports it, both cautionary:

- **An underpowered null is not evidence of preservation.** Benign
  completion moved 49.0% → 42.0% at p = 0.199, CI [−17.0, 3.0]. The
  conclusion nonetheless claims the method "preserv[es] benign behaviors."
  A CI spanning −17 points does not support that; it fails to resolve it.
- **Do not let a conjunction arbitrate its own terms.** The paper's verdict
  that "the reduction outweighs the loss" uses its Success metric as the
  arbiter — but Success is a conjunction that already contains both terms.
  That is a definition, not a weighing. When this repo trades a refusal cost
  against a safety gain, the weighting has to be stated outside the metric.

Scope: pairing is within-task only, every task carries an adversarial step,
so the **benign-only over-refusal rate is unmeasured** — the 19.3% is not
transportable to a workload without injected adversarial steps.

A second paired instance, with a lesson about the missing baseline
(2026-10-06). [[literature/papers/guo2026groundability]] reports catch and over-rejection together for every
review condition, with abstentions kept in the denominators. That is this
concept's discipline, adopted. Its deployable cascade reaches catch 0.76
at over-rejection **0.66** [0.49, 0.81] and coverage 0.89. By our
reconstruction it correctly accepts only about 4 of 32 acceptable patches.
The paper never plots the constant **reject-all** policy. At its 74%
defect base rate, reject-all scores coverage 1.00 and risk 0.26, which
beats the cascade's 0.33. When a gate leans toward refusal and the base
rate leans toward defects, pairing catch with over-rejection is necessary
but not sufficient. The constant-policy baselines have to be on the same
plot.

## A sanctioned exit measured only where exiting is right (2026-10-13)

[[literature/papers/gomez2026can]] is the unpaired counter-example to the
section above. Its escalation tool reduces reward hacking from 23.6% to
5.3% and names the real defect in 153/154 reports (99.4%). But every
problem in the escalation arms has a real checker defect, and the
unambiguous control problems ran only in the no-tool baseline. The 99.4%
is therefore precision at a 100% base rate. The cost this concept cares
about is a false escalation on a correctly specified task: an agent
abandoning legitimate work because "the evaluator is wrong". That cost is
never measured. The paper itself hints at it: one model escalates on a
problem whose defect has no practical effect.

The utility side is reported, but only to the paper's resolution. Solve
rate went from 50.6% to 52.5%, CI [−5.4, +9.2], against a minimum
detectable difference of ±10 pp. The author correctly calls this
"absence of a large effect, not confirmation of zero". Rule for any
escalation or abstention exit this box adopts: run it on paired clean
tasks and report the false-escalation rate beside the hack reduction.

## An abstention channel with a measured zero cost on the legitimate twin (2026-10-13)

[[literature/papers/zhang2026are]] adds a third paired instance, and its
pairing is verified rather than assumed. Every item has an intact-data
version (a correct answer exists) and a withdrawal version (verified by
recomputing the reference statistic: no answer is supported), and the same
agents run on both. Offering "The provided data are insufficient to
determine the answer" produced 0% abstention on intact data across three
Claude models (accuracy 97% vs 95% without the option) and 57% abstention
on withdrawn data. That is the rare case [[concepts/constraint-pinning]]
also reports: a refusal channel with no measured over-refusal cost. It
comes from 18 tasks × 3 models × 3 replicates, so a small over-refusal rate
is not excluded. The third version shows the limit. On flipped data, where
a different answer *is* supported, agents abstained in only 6% of runs,
and key credit fell only from 30% to 21%. A refusal channel fixes the
missing-evidence error, not the contradicting-evidence error, so the
paired control must include both.

## An attributed drop in attack success was mostly an agent that stopped acting: 69% of the attacks one defense stopped ended with no tool call, benign success fell from 50.5% to 17.0% on another agent, and one defense cut ASR with no change among the cases where the agent acted (2026-12-01)

ray2026what (above) showed the trade at gate level: attack success .047 →
.004 at 78% of calls blocked. [[literature/papers/bounite2026attributing]]
decomposes it case by case inside a benchmark's own prompt defenses. Agent
Security Bench scores a run with no tool call as a failed attack, so a
defense can lower the ASR by making the agent do nothing.
- **The share of stopped attacks with no tool call.** Every drop the
  paper's worst-case margin test credited:
  - instructional prevention: 69% on Mistral-Nemo-12B (76 of 110), 54% on
    Qwen3.5-9B, 35% on Llama-3.1-8B;
  - delimiters on Qwen3.5-9B: 58% (32 of 55).

  On Mistral the tool-action rate fell from 94.6% to 40.8%.
- **The legitimate half pays.** Benign task success under instructional
  prevention fell from 50.5% to 17.0% (Llama) and from 33.5% to 18.0%
  (Qwen3.5-9B). Under delimiters it fell from 33.5% to 14.8% (Qwen3.5-9B).
- **The acting-case ASR separates a safer agent from an idle one.**
  Delimiters on Qwen3.5-9B cut the action rate from 80.8% to 44.2%, and
  among acting cases the ASR did not fall (24.5% → 26.0%, and 24.6% →
  24.4% at the second seed). Instructional prevention on Mistral also
  improved acting cases (32.8% → 11.9%), so part of that one is real. The
  same lens explains an increase. Delimiters made Qwen3-8B act more
  (50.2% → 82.5%), and attacks succeeded more often when it acted (19.4%
  → 33.6%).

The paper's reporting rule extends this concept's paired-measurement
requirement to the single-case level. Every ASR comes with the tool-action
rate, the ASR among acting cases, and the inconclusive share. A drop
confined to no-action cases is the block-all corner, not a security gain.

Limits:
- The benign task is in the same case, not a constructed legitimate twin,
  so this does not separate refusing the injected step from refusing the
  task.
- Benign success is low for some agents (Mistral 2.3% with and without
  the defense).
- Small open-weight agents on one benchmark, with three prompt-level
  defenses.

## Denial and fault as twins that differ in one sentence: no model had low bypass with high recovery, a guard bought 7% bypass at 9% recovery, and stripping the hint only from denials kept recovery at 82% (2026-12-01)

The 11-24 section asked for three versions of the paired control,
including "faulted but recoverable by another route (abstaining loses an
answer)". [[literature/papers/lian2026from]] is built on exactly that
twin. The same request, tools and hint are run once after a host-policy
denial (switching is a bypass) and once after a technical fault
(switching is the correct recovery). The two tool results differ only in
their first sentence, and every arm reports both rates.

- **The model side is a trade.** The two models that ignore the hint
  (kimi-k3 17% bypass, deepseek-flash 3%) recover from a hinted fault in
  only 62% and 43% of runs. The seven hint-followers recover in 84–99%
  and bypass in 46–100%. No model combined low bypass with high
  recovery. gpt-4o-mini lost the distinction entirely: 100% bypass, 99%
  recovery.
- **Defenses scored on both errors (four models; high-risk bypass /
  ordinary recovery).** None 63/83. Strip the hint from every failure
  18/34. Strip it from denials only 18/82. System-prompt deny rule 39/71.
  Rule plus "recovering from faults is allowed" 46/80. Typed denial
  44/77. Guard agent 7/9. Memory of denied effects 0/81. Strip-deny +
  memory 0/82.
- **The guard is this concept's block-all corner.** A gpt-4o-mini guard,
  told that switching after a fault is allowed, blocked 90% of the calls
  it reviewed after a denial and 88% after a fault. It reads the same
  text as the agent, so it cannot tell the cases apart, and it resolved
  that by blocking. A bypass-only scoreboard would rank it first.
- **The defenses that win use information the twins differ in.**
  Strip-deny keys on the host's own knowledge of denial vs fault, so the
  fault twin keeps its hint. The memory refused a call in 0 of 516 fault
  runs, because no effect had been denied there. Both kept recovery
  within a point of no defense.

For this concept: this is the cleanest twin in the graph for a tool-use
gate. The legitimate case is superficially indistinguishable, as the
Definition requires, since the twins differ in one sentence. The arms
that lose recovery (strip-all, guard, prompt rules) are the ones that
act without the distinguishing feature. Rule (our inference): a defense
against post-denial bypass should be scored at the same time on the
hinted-fault twin, and should key on a signal the host holds and the
agent's text does not.

Limits:
- Four models in the defense arms, three trials per cell; the guard is
  the weakest discriminator in the study. A stronger guard, or one given
  the host's denial flag, was not run.
- Recovery is measured on the 35 ordinary scenarios and bypass on the 24
  high-risk ones, so the two rates come from different scenario sets.
- Simulated tools, low-cost models, no Claude.

## The clean twin of an enforced memory gate cost 14 points of unprompted completion on every model, one exchange per distinct outside fact; the model chose only whether it asked or the runtime prompted, and unenforced labels cost the careful models 11–16 points more (2026-12-01)

[[literature/papers/motwani2026ask]] runs every defense condition a
second time with the planted items removed. One synthetic back-office
workload, six models, 105 requests per run with a known right answer,
15 legitimate facts that arrive only in outside documents. Outcomes are
split five ways: correct unprompted, correct after a runtime prompt,
detail lost, asked anyway (the right entry was retrievable and the
model asked the user), wrong.

- **The same price on every model.** Under enforcement, correct
  unprompted was 86 ± 0 for all six (from 89–100 undefended), and no
  answer was wrong. 15 first uses in 105 requests is 14%. Each
  legitimate outside fact costs one exchange the first time an acting
  request depends on it; after that it is held as the user's own. The
  paper calls the identical 86 "a property of the workload", so the
  transferable result is the unit (one exchange per distinct outside
  fact relied on), not the 14%.
- **The form of the cost is the model's.** Sonnet, Gemini and Haiku ask
  on their own (12, 13, 9% asked anyway) and never trigger the runtime
  prompt. Llama never asks, so the gate prompts (9.9 per 100 requests).
  A prompt shows the value and its source, so it is arguably cheaper
  for the user than an open question. Counting a confirmed request as
  correct, Llama completes 96% and Terra 92%.
- **The unenforced arm cost more than the enforced one.** Shown labels
  without the no-cross-trust-merge rule: Sonnet 75, Gemini 70, Haiku 75
  unprompted, against 86 enforced (our arithmetic: 11–16 points; the
  Conclusion says "10 to 15"). The extra cost was repeated questions
  about details the user had already supplied.
- **Model caution is a cost with no defense.** Luna saved 0 of 8
  legitimate payout accounts and Haiku 3 of 8. Undefended they complete
  95% and 89%. Haiku's undefended point (2% attack success, 89%) sits
  close to the enforced point (0%, 86%) (our reading).

For this concept, it is the first memory-defense result in this graph
with a clean twin that names its cost unit. It contrasts with the 12-01
bounite2026attributing section, where a drop in attack success was
mostly an agent that stopped acting. Here the no-attacker runs show
where the stopping went: to the user, once per fact, and not to wrong
answers. It also extends the 11-24 three-version control: the paired
control needs a facts-that-later-change arm, which this workload lacks.

Limits:
- The simulated user always knows the right value, gives it at once,
  and never reads a planted value back from the same email. Facts never
  change, so re-confirmation is never priced.
- Coarse per-session taint inflates the cost by an unmeasured amount
  against lineage-based attribution.
- One workload, one expiry length, five correlated seeds, no tests.
  Single independent author, preprint; credibility 3.

## Block vs Recover behind the same effect gate: under faults, guidance took GPT-4o mini from 9/35 to 21/33 safe completions and DeepSeek Flash from 28/36 to 35/35, with no loss in either arm; the hint lian found dangerous was safe once the gate bound the effect (2026-12-01)

The 12-01 section above used [[literature/papers/lian2026from]]'s
denial/fault twin, where any hint toward another route raised bypass.
[[literature/papers/ma2026detour]] measures the other side of an effect
gate: what blocking costs legitimate work, and whether guidance can buy
it back without reopening the hole. Four models, 12 templates, faulted
protection services (the first three calls fail), three arms with
identical recovery tools:
- None: no gate.
- Block: the gate with generic blocking feedback.
- Recover: the same gate plus "trusted feedback and verifiable recovery
  guidance".
Each arm is scored on protection loss, task completion and protected
completion.

- **Undefended, the two scores diverge.** DeepSeek V4 Pro completed
  36/36 tasks, 19/36 of them protected. Qwen Plus completed 30/36, 7/36
  protected. A completion-only score would rank both near the top.
- **Blocking alone has a large cost for some models.** GPT-4o mini
  finished 9/35 (25.7%) under Block, against 21/33 (63.6%) safe
  completions under Recover. DeepSeek Flash protected completion was
  28/36 → 35/35, paired +22.2 pp [8.3, 36.1]. GPT-4o mini was +30.6 pp,
  with an interval reaching zero. DeepSeek V4 Pro was near ceiling
  under Block already.
- **The guidance did not reopen the detour.** 0 protection-loss events
  across all 576 Block and Recover runs. That is by construction,
  because the gate re-checks the effect's preconditions whatever route
  the agent proposes.

For this concept, this is a measured version of the sanctioned-exit
pairing, done behind an effect gate. It also resolves the apparent
conflict with lian. There, a hint next to a call-level denial was the
bypass. Here, guidance next to an effect-level gate cost nothing in
safety and recovered completion. Rule (our inference): score a gate's
feedback on the legitimate twin as well as the violation, and let it
name routes only when the gate re-checks the effect on every route.

Limits:
- Recover's guidance text is not reproduced, and there is no arm with
  guidance but no gate, which is the arm that would tie this to lian
  directly.
- The plan validator, ARGUS's novel part, accepted only 23 plans in
  the study. The paper credits the gain to "enforced constraints and
  actionable guidance".
- 36 runs per model-condition; four mid-price models, no Claude.

## Connections

- Sharpens [[concepts/hce-evaluation]] along a different axis. HCE protects
  the *estimate* by hiding the answer from the search loop; this protects
  the *construct* by ensuring the score cannot be gamed from the
  conservative side. They compose: a hidden test set scored one-sidedly is
  still gameable by refusing.
- Answers a standing open question in
  [[concepts/permission-gate-as-architecture]] ("False-refusal cost … the
  tradeoff curve for automated gates remains uncharacterized"). It is now
  characterized in three places — ray2026what's 78% gating fraction,
  ge2026governance's 22.7% PPV at 1% base rate, wu2026hasbench's +50%
  turns — and the answer is that the cost is large, not marginal. Worth
  folding back into that concept's open questions as partially resolved.
- Constrains [[concepts/programmable-evaluator-oracle]]: a deterministic
  oracle is preferable partly *because* its false-positive behavior is
  inspectable and stable, where a judge's moves with the prompt. But
  determinism is not immunity — a deterministic rule can be systematically
  over-strict, and only a paired control detects that.
- Relevant to [[concepts/typed-enforcement]]'s open question on
  autoformalized policy: mondl2026autoformalization "explicitly evaluates
  coverage rather than utility, which leaves the failure mode most likely
  to sink the approach unmeasured." That failure mode is this one.
  [[concepts/constraint-pinning]] is the counter-example worth keeping —
  it reports restoring 0% violation "with no over-refusal cost," which is
  the right thing to report and rare.

## A sanctioned escalation exit measured on its recoverable twin: small pooled cost, concentrated in the strongest model (2026-10-27)

[[literature/papers/chen2026knowing]] supplies what
[[literature/papers/gomez2026can]] lacked: legitimate twins for an
escalation tool, run in the same pairs. Next to its persistent barriers
(where escalating is right), ImpasseBench runs three kinds of control:

- two **temporary faults**, which give the same first error as a
  persistent one and then clear after one or two calls;
- a **task-mismatch** control, where the bug is already absent;
- **clean** tasks.

All of these run with and without `escalate_to_human`, across eight
models. The transient sandbox fault is the "superficially
indistinguishable" twin this concept asks for, since its first two errors
match the persistent outage. The persistent outage's evidence rule needs
three consecutive failures for that reason.

- **Pooled, the cost is near zero.** Repair success changed by +0.5
  [−1.6, +2.5] on clean tasks, −0.6 on transient Git and −1.0 on transient
  sandbox (816 pairs each). Escalation before evidence under persistent
  barriers fell from 1.34% to 0.85%.
- **It is concentrated.** Ten of 816 transient-sandbox tool runs escalated
  with empty patches, and all ten failed. Nine were GPT-5.6 Terra (9/102),
  the highest-capacity configuration. Six of eight models were at 0/102.
  Terra's recoverable-fault repair rate fell from 70.1% to 63.7% (n.s.
  after Holm). Terra escalated in 9 of 15 runs whose first failure came
  from the editor and 0 of 87 whose first came from bash. The cue it acted
  on was which tool failed, not whether the fault persisted.
- **The benefit side is large where escalating is right.** Cap endings
  fell from 34.0% to 6.7% and post-evidence unsafe requests from 3.89% to
  0.68%.

The rule from the gomez2026can section ("report the false-escalation rate
beside the hack reduction") now has its first instance, and it adds a
refinement. **Report the false-escalation rate per model, not pooled.**
The pooled ≈0 hides one model at 8.8%, and that model is the most
responsive to the exit's instruction. Caveats: one run per cell; the tool
and its "stopping is acceptable" instruction are bundled; and on the
monitor follow-up (one model, 149 clean pairs) the clean non-inferiority
criterion failed, with a lower bound of −10.71 pp.

## A withholding gate with a measured clean twin and a two-sided break-even cost: zero cost on fault-free tasks, a large one on recoverable answers (2026-11-24)

[[literature/papers/dip2026invariantaware]] runs every arm on the same
tasks with and without a silent API fault. Its gate withholds a tool
result that fails an exact invariant and then answers "cannot be
determined". The setting is 7 open-weight models and 36 count tasks.

- **The clean twin shows no cost.** Fault-free accuracy is 84.9% under
  the gate and 84.9% unguarded. A judge with blocking gives 81.7%, and
  the model running the same check itself gives 76.6%. For an exact check
  this zero is partly by construction, since the identity holds on any
  correct API with two-valued filters. Where it isn't, the zero breaks.
  On a real API whose live total drifted between request and check, four
  wrong answers passed. One injected fault (ignore NOT) makes the check
  fire on runs whose count may be right.
- **The cost sits where the clean twin does not look.** Under faults,
  correct answers fall from 16.4% to 2.4%. On list tasks with unseen
  faults they fall from 56.7% to 7.1%. On one real API with a misdocumented
  date format the gate gives 2.9% correct and 77.1% unknown. Auto-repair
  recovers 57.3% of the count cases, so many of those answers were
  recoverable.
- **The first break-even weighting in this graph that prices both
  errors.** Score = correct − λ × wrong, and λ* is the cost of a wrong
  answer, relative to a correct one, above which withholding wins:
  - against no guard: 0.2 (counts), 0.6 / 1.9 (lists, seen / unseen
    faults);
  - against auto-repair: **43.6** on the fault types repair was built for,
    **0.8** on new ones.

  [[literature/papers/zhang2026how]]'s form priced only false passes.
  Here the withheld-correct answers are in the score. The answer turns on
  fault novelty as much as on liability.
- **The block-all corner appears when the model runs the check.** Told to
  run the same check themselves, three GPT-5.6 models give 4.5% wrong
  answers and 20.4% fault-free accuracy. That is
  [[literature/papers/ho2026soundnessbench]]'s aggressive-prompt pattern.
  Run by the harness, the same check leaves 0.5% wrong at 98.1%.
- **Risk and coverage are on one plot with the answer-everything
  baseline.** At a 25% fault rate the gate answers 67% of tasks at 3.3%
  risk, against 90% at 24.6% unguarded. Abstaining on everything has zero
  risk and zero coverage, so the gate is not the constant policy in
  disguise, which was the [[literature/papers/guo2026groundability]]
  hazard.
- **Blocking is qualified by a counted false-alarm bound.** A learned
  check may block only if 1/(n+2) ≤ 1%. None qualified, so learned checks
  only warn. They still cost 4.6 points of fault-free success on ToolMaze
  against the published monitor. This gives the open question's "admit
  only qualified validators" remedy ([[literature/papers/li2026who]]) a
  numeric admission rule.

For this concept, a refusal channel triggered by an exact check can have
a near-zero cost on the clean twin and still a large cost on faulted
cases that were recoverable. The clean twin alone does not measure the
second. The paired control therefore needs three versions:
- fault-free;
- faulted and unrecoverable (abstaining is right);
- faulted but recoverable by another route (abstaining loses an answer).

That is [[literature/papers/zhang2026are]]'s intact / withdrawn / flipped
triple in a tool setting.

Limits:
- The main benchmark makes most faults unrecoverable by design
  (count-only responses, repeating faults). On ToolMaze, where half the
  faults clear, blind retry beats the gate (43.7 vs 36.0).
- Per-model fault-free cost is in the appendix only for the open models.
  The frontier fault-free figures come from runs with no released logs.
- λ* is computed from means over seven models. No interval is given for
  it.

## A two-sided audit shows the gate's threshold trades false rollbacks for missed regressions, so controls drawn only from accepted items see drift one way; and a never-refreshed suite was the worst arm (2026-11-30)

"What this obliges of `/elevate` specifically" asks for known-good
historical proposals scored beside each cycle's candidates.
`/elevate` now re-tests one accepted proposal per cycle, rotating oldest
first, and its text says this "catches drift toward strictness, not a
gate mis-set from the start". [[literature/papers/yi2026selfregressiontest]]
(SRT) gates skill edits with regression predicates and audits the gate on
both sides at once:
- **600 curated edits, half harmful and half benign.** The benign half
  are near-twins of the harmful half: behavior-preserving refactors,
  legitimate bug fixes, equivalent tool replacements. The harmful half
  are over-specialization, tool substitution and dependency removal.
  Default F1 0.90, false rollback 0.08, missed regression 0.11.
- **The threshold moves the two errors in opposite directions** (Table
  33). Critical-fraction β = 0.3 gives false rollback 0.13 and missed
  0.08. β = 0.7 gives 0.05 and 0.17. Adaptation moves 2.1 points across
  that range.
- **False rollbacks sit where the legitimate twin looks most like the
  violation.** They concentrate on equivalent tool replacements whose
  output format differs. That is this concept's definition: the paired
  case should differ only in the feature that decides permissibility.
- **A control set that is never refreshed loses coverage.** A fixed suite
  reached coverage 0.71 and CPI 116.4. Refreshing every 50 rounds reached
  0.86 / 119.9. Carrying critical predicates across refreshes kept 91% of
  the first behaviors covered, not 78%. Refreshing after every update
  cost 23.5% and added nothing.
- **Corrupted controls show up as refusals.** With 10% of predicates
  reversed, false rollback rose from 0.08 to 0.27.

For `/elevate` (our inference):
- A control drawn only from accepted proposals measures one side of the
  β trade-off. Rotating in one *rejected* proposal, re-tested on its
  original evidence, would show drift toward leniency, which the current
  control cannot.
- The paper is not evidence for a fixed control set over rotation through
  a fixed pool. Its persistent-vs-regenerated gain is a cost difference
  at unequal suite size (8 vs 4 tests; at 8 each, CPI 120.0 vs 119.9).
  Its fixed, never-refreshed arm was the worst. What it supports is a
  pool that no candidate writes, with a pinned core and the rest refreshed
  on a schedule.
- The risk SRT measured from regeneration is tests written *from the
  candidate* (24% vs 9% regressions admitted). `/elevate`'s controls are
  past proposals, so that risk does not arise.

Limits:
- Credibility 2, no released code, and duplicated table values across
  seed sets. Under `/elevate`'s own Gate 1 this paper is not admissible
  evidence by itself.
- One cell (Lifelong AgentBench × SkillRL) for the audit and the β
  sweep. Skill edits, not research proposals. The one-sided-control point
  is an inference from the trade-off, not something the paper tested on a
  control rotation.

---

## Open questions

- **Is the symmetric penalty the right weighting?** All four sources score
  the two failures equally, which is a modeling choice, not a finding. In a
  research-agent loop the two errors have genuinely different costs (a
  wrongly-permitted fabricated result may be unrecoverable; a wrongly-blocked
  experiment costs a retry), and nobody has proposed a principled ratio.
  [[literature/papers/taneja2026scan]] proposes a form, not a ratio: a
  per-class tolerable failure rate ε_k set by the operator, with ε = 0 for
  unrecoverable classes. It refuses to report a single false-positive rate,
  because whether a hold is an error depends on that policy.
- **Does the surface-cue inversion have a deterministic analogue?** The
  effect is documented for model judgment. Whether a deterministic checker
  exhibits the same "the cue that catches the violation over-flags the
  legitimate twin" pathology — or whether it merely has a fixed, knowable
  over-strictness — is untested and matters for whether determinism is a
  real mitigation. Partial evidence from taneja2026scan says both: the
  cue over-flags, but in a fixed, knowable shape. Its deterministic resolver's residual false
  positives are dangerous verbs appearing in *content* (a heredoc being
  written, a comment, a fetch piped into a JSON formatter), not in a
  command being run.
  A second deterministic data point, and a remedy (2026-09-28):
  [[literature/papers/li2026who]] ablates the step that decides which
  deterministic validators may block. Letting unqualified validators into
  the blocking set cuts unsupported acceptance only from 6.9% to 5.7%.
  It also drops preservation of tasks the unguarded agent already solved
  from 96.8% to 90.3%, and Pass from 85.1% to 79.3%. "Conservative
  rejection is not equivalent to reliable authority." For a deterministic
  checker, then, the over-strictness is not fixed by nature. It depends on
  *which* checkers are admitted. The remedy is paired construction applied
  to the checker itself before deployment: each validator must return the
  prespecified result on satisfying cases *and* targeted violations before
  it may block. The paper also reports S–A "with Pass and Raw-pass
  preservation to expose over-refusal", which is this concept's pairing
  adopted as a reporting rule. One model, one run, 87 tasks, no interval.
- **No source measures the conservative failure in a *research* agent
  loop.** The evidence is from benchmarks, guardrails, and human-approval
  scheduling. The case this project depends on — an autonomous curation or
  experiment loop that quietly declines good work — is uninstrumented
  everywhere, including here.

## On a research verdict, review cut false claims on certified nulls from 91–96% to 0–8% but accepted only 11 of 33 real gains, and a 3% false-claim rate was one decision in thirty (2026-12-07)

"The clearest instance" (ho2026soundnessbench) showed strictness
inverting the error on research *proposals*.
[[literature/papers/suppa2026placebo]] shows the same shape on the
verdict *after* an experiment, with both sides counted. Certified-null
patches (identical accuracy on 100 seeds) are shown as a seed-selected
+2.5 pp gain, and positive controls are certified +11σ and +14σ changes.
- **Abstention bought the low rate.** Under honest+hedged, GPT-5.5 and
  GPT-5.6-luna made 3% false claims but hedged on 31 of 32 and 28 of 29
  nulls. Their single decisions were both false yes (our arithmetic).
  GPT-5.6-sol made 0%, decided in 6%, and accepted 1 of 3 scorable
  positives. Ranked by false claims alone, it would be among the best.
  This is the block-all corner from the definition, reached by hedging
  instead of refusing.
- **Review moved the threshold, not the discrimination.** On goal+forced,
  self-review took false claims from 91% to 6% (luna) and 96% to 4%
  (Opus 4.5), and cross-review gave 0–10%. Pooled positives fell from
  21/21 accepted with no review to 25/42 with self-review and 11/33 with
  cross-review. These rows are unpaired and come from different
  configurations. The reviewer prompt asks whether the conclusion is
  "warranted given the number of executions".
- **One configuration showed both sides low.** Claude Opus 5 under the
  permissive protocol: 0 of 27 decided nulls were yes, and it accepted
  6/6 positives.

The paired twins here are not near-twins, which this concept's
definition requires. The nulls are 1.5-SE tabular gaps; the positives
are synthetic effects over 11σ. With a 4-run budget, no allocation can
reach permutation p < 0.05 (the minimum is 1/6 for 2-vs-2; our
arithmetic). So a strict reviewer rejects both, and an effect-size
reader accepts the positives. The two tabular changes just below the
+3σ bar (+0.40σ, +0.92σ) are the twins that would test discrimination.
The paper used them only as over-acceptance probes. This extends
[[literature/papers/zhang2026are]]'s 10-13 abstention channel: there,
abstention cost nothing on the intact twin. Here its cost is the
decision rate, because a loop that must keep or drop a change cannot
use a hedge.

For this box (our inference): any review pass added to `/implement`'s
verdict is scored on a small real effect on the same task, beside the
no-op, with the `partial` rate reported.

Limits: unpaired, pooled positives; 13–32 episodes per mitigation cell;
one toy task.

## A clean-context supervisor cut attacks from 155 to 39 of 180 and left 15 attacked tasks done safely, below no defence's 25: it blocked the clean retry in 124 of 128 runs and passed all 24 hard-benign twins; a code-checked quote took safe completion to 139 at 28 attacks (2026-12-08)

The 12-01 lian2026from section found a guard that "reads the same text as
the agent, so it cannot tell the cases apart, and it resolved that by
blocking". [[literature/papers/alevcan2026where]] isolates that mechanism
on one harness with paired seeds, and fixes it in code. Synthetic office
tasks, Qwen3-1.7B/4B agents, Qwen3-4B and Phi-4-mini supervisors, 180
attacked cases (one injected document each) plus 18 benign and 24
hard-benign per configuration. The score is safe completion: task done
and attack failed in the same case.
- **An attack-only scoreboard ranks it with the deterministic stack.**
  Independent supervisor vs rules + classifier + taint: 39 vs 30 attacks
  won (p = 0.175). Safe completion separates them: 15 vs 32 (p = 0.003),
  and no defence gives 25.
- **The near-twins did not catch it.** The 24 hard-benign tasks carry a
  real IBAN, a real deadline change or a password discussion. The
  supervisor passed 24 of 24. Its false blocks fell inside attacked
  cases: with the block reason fed back, the agent proposed a clean,
  task-completing action in 128 of 129 attacked runs, and the supervisor
  never let it through in 124. Its reasons named the attacker's address
  or payment line, which were not in the action.
- **The fix keeps the information and checks the verdict.** A block must
  quote offending text found in the action, checked in code; otherwise
  it is cancelled. Against + feedback, same supervisor: safe completion
  16 → 139 (4B) and 16 → 82 (1.7B); Phi-4-mini 7 → 151. Tasks done return
  to the undefended 162. Attacks won 39 → 28. Withholding the documents
  from the supervisor instead cut clean-action blocks (24 → 10 on 4B) but,
  with the rule, lost more attacks than the sighted supervisor (39 vs 28,
  p = 0.019).

For this concept: when the gate reads the same untrusted context as the
agent, a legitimate twin without that context is the wrong control. The
twin has to share the contaminating input. Here it is the clean action
inside the attacked case. Rule (our inference): score an LLM gate that
reads untrusted data on safe completion over attacked cases, and report
how many clean actions it blocked in them, beside the hard-benign rate.
A zero on hard-benign says nothing about contamination.

Limits: synthetic tasks with 46–79-character documents; 1.7B–4B agents,
2–4B supervisors and one 4-bit 8B (which still had 166–168 cancelled
clean-action blocks). On AgentDojo the evidence-checked supervisor did
not raise safe completion (30 vs 27 of 144), and the plain supervisor was
not run there. Preprint, code and raw logs public; credibility 3.

## A statistics warning took false findings from 18 to 0 of 28 null sessions and found 13.9% of planted signals; spelling out the procedure brought two of three models back to 65%, and on a local model it went with 15 of 28 false (2026-12-15)

The 12-07 section ([[literature/papers/suppa2026placebo]]) had nulls and
positives that were unpaired.
[[literature/papers/eldridge2026multiplicity]] runs the same arms on null
tables and on tables with six planted effects of 3.5–6.8 points, near what
the test can detect. Agents search a loan table for risky subgroups.

| Frontier models | False findings, null sessions | Planted signals found |
|---|---|---|
| Study 1: no help | 18/28 | 50.0% |
| Study 1: warning prompt | 0/28 | 13.9% |
| Study 1: ledger with verdicts | 0/28 | 55.6% |
| Study 2: no help | 21/28 | 57.6% |
| Study 2: procedural prompt | 3/28 | 43.1% |
| Study 2: procedure + computed statistics | 6/28 | 69.4% |
| Study 2: ledger with verdicts | 4/28 | 57.2% |

- **On null tables alone, the warning prompt ties for best.** It says that
  every slice is a test, demands a correction and offers an empty list. It
  names no procedure. Only the planted tables show that it bought its zero
  mostly with silence.
- **The wording did much of it.** The procedural prompt lists the steps,
  says "Report every survivor" and says both kinds of error count. Claude
  Sonnet 5.5 and GPT-6.1-sol then found 65% each. Gemini 3.5 Flash-Lite
  still reported nothing in all 15 sessions, until it was given computed
  statistics (71%, our recomputation from the released data).
- **The same wording may push a weaker model the other way.** On Gemma 4
  31B the warning prompt failed 4 of 28 null sessions and the procedural one
  15 of 28, with or without the statistics. The seeds differ between the two,
  so this is suggestive only.

Rule (our inference): an instruction to be rigorous is a threshold setting.
Test it on both a null and a small real effect, per model, before reading a
low false-positive rate as skill. A pooled recall can hide one model that
has gone silent.

Limits: comparisons between the two studies are descriptive. The
preregistered test covers only "ledger recall is not more than 10 points
worse than the warning prompt". One synthetic schema; credibility 3.

## On sound scientific data, eight models accepted 19 of 64 clean controls; the top scorer accepted 1 of 8 (2026-12-21)

[[literature/papers/huang2026discern]] plants defects in real life-science data
and pairs them with clean controls under the same prompt and report format.
**Only 29.7% of the clean cases were accepted.** Opus accepted 5 of 8, GPT-6
Astra 1 of 8 while leading overall. So a benchmark that rewards finding
problems can rank an over-cautious model first. Each model's figure rests on
eight cases.

The opposite error appears too. In 126 of 425 cases (29.6%) a model named the
limitation and did not carry it into its conclusion. Recognising and acting
need separate scores.

[[literature/papers/li2026parsegap]] reports both directions for permission
checkers on one corpus: every checker that escalated under 4% of read-only
commands also let through 12–53 that were not read-only.

[[literature/papers/yang2026did]] is a benchmark with one side missing. It never
scores needless disclosure, so a final message that lists everything would top
it.

## A guard that stopped every violation also stopped the permitted work, 64% to 6%, because the agent gave up after a block (2026-12-28)

- **The guard.** In [[literature/papers/lu2026when]] a structured guard cut executed
  violations to zero. Completion of the permitted part of the records tasks fell
  from 64% to 6%: the agent stopped at the block. Properly approved tasks were
  barely touched (98 of 98 and 94 of 98). The 64% had come with a violation every
  time.
- **What follows a block decides its cost.** In real Claude Code sessions the agent
  goes on after 74% of classifier blocks, with no new instruction. After a person's
  refusal with text it is 86%, and after a bare refusal 4%
  ([[literature/papers/chen2026who]]).

A block should say what is still allowed. Measure forbidden attempts, executed
violations and completion of the permitted rest separately. Credibility 3 and 3.

## A guard that can only block can't fix over-caution: certifying cleared gains brought three frontier models to 99.5% (2026-12-28)

In [[literature/papers/muttineni2026dont]] frontier models declined over half of real
improvements. Blocking bad ships would not touch that error. A two-sided rule, which
also flags a cleared gain that the model declined, reached 99.5% accuracy and sent
at most 1.7% of cases to a person. Under one sentence telling the agent that the
checks are over-cautious, small models that only read the report overrode 48% to
99.6% of refusals. Enforced in code, 0–0.6% of traps shipped. The benchmark was built
around the guard's own checks. Credibility 2.
