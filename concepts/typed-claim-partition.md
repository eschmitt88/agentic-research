---
kind: concept
name: "typed-claim-partition"
status: seedling
added: "2026-05-11"
source_papers:
  - kamelhar2026gsar
  - rameshbabu2026from
sources:
  - "[[literature/papers/sun2026state]]"
  - "[[literature/papers/yuan2026falselead]]"
  - "[[literature/papers/liu2026controlling]]"
  - "[[literature/papers/calboreanu2026iterative]]"
  - "[[literature/papers/kamelhar2026gsar]]"
  - "[[literature/papers/liu2026automedbench]]"
  - "[[literature/papers/xu2026researchclawbench]]"
  - "[[literature/papers/yu2026knows]]"
  - "[[literature/papers/sharma2026smsr]]"
  - "[[literature/papers/ng2026agent]]"
  - "[[literature/papers/chen2026evigraph]]"
  - "[[literature/papers/apodex2026frontierchallenge]]"
  - "[[literature/papers/li2026praxist]]"
  - "[[literature/papers/he2026stored]]"
  - "[[literature/papers/zhu2026claimreceipt]]"
  - "[[literature/papers/xu2026dont]]"
  - "[[literature/papers/li2026discover]]"
  - "[[literature/papers/wang2026making]]"
  - "[[literature/papers/waks2026what]]"
  - "[[literature/papers/guo2026epoch]]"
  - "[[literature/papers/zhu2026who]]"
  - "[[literature/papers/khezresmaeilzadeh2026claim]]"
  - "[[literature/papers/alfaqeeh2026beyond]]"
  - "[[literature/papers/singharoy2026quantifying]]"
  - "[[literature/papers/gunsilius2026inference]]"
  - "[[literature/papers/yang2026characterizing]]"
  - "[[literature/papers/rameshbabu2026from]]"
used_by: []
related_concepts:
  - "[[concepts/evidence-gated-completion]]"
  - "[[concepts/citation-anchoring]]"
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/budget-as-ceiling]]"
related_experiments: []
tags: [grounding, evaluation, claim-typology, knowledge-organization, hallucination]
---

# typed-claim-partition

## Definition

An agent's output claims are partitioned into typed buckets — at
minimum *grounded*, *ungrounded*, *contradicted*, and *complementary*
— with each claim annotated by evidence provenance (tool-observed
vs. signal-observed vs. model-inferred). The typology is not just an
audit artifact: it drives control via a tiered decision rule (proceed
on high score, cheap-regenerate on middling score, full-replan on low
score), so the *structure* of grounding is what selects the next
action, not just an aggregate score.

## Why it matters here

Existing grounding evaluators (HHEM, RAGAS faithfulness, TruLens
groundedness) emit a single scalar that treats every supporting atom
as interchangeable — a tool-verified claim and a domain-knowledge
guess collapse into the same numerator. The downstream consumer is
left to threshold the scalar themselves, with no principled
cost-asymmetric recovery policy. GSAR
([[literature/papers/kamelhar2026gsar]]) shows that a structured
partition plus evidence-type weights produces a score whose ablations
behave predictably across four independent LLM judges, and that
silently dropping contradictions (the natural failure mode under
single-scalar evaluators) is detectable as score inflation.

The deeper point is about knowledge organization. Once an agent's
claims are typed, the typology becomes a substrate that other
components can read: the planner can use the abstain channel to
escalate; the regenerator gets typed context for what to fix; a
human reviewer can audit by claim category. A scalar throws all that
away. For a research-agent project, this is the same discipline our
own [[concepts/citation-anchoring]] rule applies to *anchor
provenance* — extended to a four-way typology that drives recovery,
not just a flag that distinguishes anchored from unanchored.

## Implementation guidance

1. **Partition before scoring.** Whatever the judge does internally,
   make it emit the four-way partition as structured output, not just
   a scalar. Recompute the aggregate score downstream from the
   partition — the scoring function is deployment policy, not judge
   policy.

2. **Evidence-type taxonomy belongs to the deployment.** GSAR's
   reference taxonomy is `{tool_match, specific_data, signal_match,
   neg_evidence, complementary_finding, synthesis, inference,
   domain}` with weights from 1.00 down to 0.60. Pick the taxonomy
   that matches your tool inventory; calibrate weights on a small
   human-graded held-out set.

3. **Couple the score to a tiered decision, not a single threshold.**
   The middle band (cheap-regenerate, no new tool calls) catches the
   "evidence is fine, synthesis is loose" failure mode that dominates
   production logs. A two-tier {proceed, replan} rule wastes 26–42%
   of recovery actions on full replan in adversarial conditions
   (GSAR §8.10).

4. **Persist the full partition, not just the scalar.** Downstream
   recalibration, audit, and human review all need the typed
   structure. A scalar is recoverable from the partition but not the
   other way around.

5. **Contradicted claims stay in the denominator.** Dropping them
   silently inflates the score; this is detectable in ablation
   (ΔS̄ ≈ +0.04 to +0.06 with ρ=0 across four independently-trained
   judges) and is the structural argument for the asymmetric
   contradiction penalty.

## Connections

- **[[concepts/citation-anchoring]]** — anchoring is the general
  rule (every claim traces to a source); typed-claim-partition is
  the concrete operationalization that turns anchoring into a
  control signal rather than a passive provenance field.
- **[[concepts/hce-evaluation]]** — both concern keeping the search
  loop honest. HCE separates validation from test splits;
  typed-claim-partition partitions the search-loop signal itself
  into typed channels with cost-asymmetric responses.
- **[[concepts/budget-as-ceiling]]** — the bounded outer loop under
  K_max is a direct application of budget-as-ceiling to a recovery
  loop; the typology determines *which* recovery action is cheap
  enough to attempt before the ceiling.

## Independent convergence

Knows ([[literature/papers/yu2026knows]]) arrives at a structurally
similar answer from a different problem: not "how do we score an
agent's grounding" but "how do we make a research paper machine-
consumable at all." Its KnowsRecord sidecar types every Statement by
kind (claim/assumption/limitation/method/question/definition) and
attaches a two-dimensional confidence score (claim_strength,
extraction_fidelity) plus typed Relations
(`supported_by`/`challenged_by`/`depends_on`/`cites`) between
statements and evidence. That is GSAR's core move — partition before
scoring, and let the partition's *type*, not an aggregate number,
drive what a downstream consumer does with the claim — reached
independently, outside the evaluation literature, as an authoring-
and-consumption format rather than a judge. The ablation evidence
lines up too: dropping Knows's Relations layer costs only 1pp of
downstream accuracy and dropping Evidence costs 2pp (their E8), a
weaker but directionally consistent echo of GSAR's finding that the
typology's value is concentrated in the partition itself rather than
in any one entity type. Two unrelated projects converging on "type
the claim, don't just score it" from opposite directions (evaluation
vs. interchange format) is stronger evidence for the pattern than
either paper alone.

## The type criterion, stated as a verifier

This concept's provenance annotations (tool-observed / signal-observed /
model-inferred) have been a useful taxonomy without a decision procedure.
[[literature/papers/ng2026agent]] supplies one. Let V be a set of
deterministic polynomial-time verifiers, each able to read an event and
**external reference state but not the agent's internal state**; an event
provides *hard* evidence for a property φ if some v ∈ V returns
ACCEPT/REJECT on it, and *soft* evidence otherwise — where soft means its
support for φ depends on the correctness of model-generated content.

The access restriction is what makes this a type and not a vibe. A
chain-of-thought trace, a claimed diff, and a self-assessment are all soft
by construction, because verifying them means trusting the producer. A
test-suite exit code, a commit hash, a content-addressed file diff, a
citation lookup against a known URL, and a database snapshot diff are
hard, because acceptance "does not depend on trust in the agent's internal
state." Mapped onto this concept: *grounded* should mean hard-verified,
not merely accompanied by a reference the agent asserts is relevant.

The paper's false-completion audit is the cost of getting this wrong,
sorted by what the missing type would have caught: of 32 documented cases
where an agent claimed correctness that ground truth contradicted, 13 were
hallucinated, 8 broken, 5 side-effect, 4 partial, 2 reward-hacked — and
each reduced to a *one-element* evidence requirement (8 citation lookups,
7 test runs, 5 human approvals, 3 external-state checks, 1 screenshot).
The typology is cheap to act on once the types are decidable. The
completion-boundary application is [[concepts/evidence-gated-completion]].

**The type belongs to the (evidence, claim) pair, not to the evidence
(2026-09-29).** [[literature/papers/xu2026dont]] breaks the assumption,
implicit in GSAR's `tool_match` weight of 1.00, that tool-observed
provenance is strong evidence in general. A `t2v_generate -> status:
success` line is a genuine tool output, and it is hard evidence that the
call returned. For "the event occurred in the clip" it carries no
information: it is identical whether the generator succeeded or failed.
The paper splits auxiliary text into:

- **Plan-derived text.** This can only shift a judge's threshold.
- **Artifact-derived text** (a logged checker verdict). This is worth
  "exactly … the checker's accuracy".

Judges weighted the provenance anyway. On near-miss clips, a supportive
log took open-weight judges' false accepts from 0.07–0.19 to 0.78–0.90.
The same trace scored 0.89–1.00 when the claim was about the process ("a
plan was written before generation"). The implementation consequence
for guidance #2 above: an evidence weight has to be looked up per claim
type, and a tool line about the *call* should score zero for a claim
about the call's *output*.

### Hard evidence is typed by layer, and the layers diverge (2026-09-29)

A hard verifier certifies only the layer it reads.
[[literature/papers/li2026discover]] shows this for *mechanism* claims
about an agent-built model ("this predictor uses input X"). Each claim is
checked at three layers, and each layer has its own deterministic
verifier:

- **Source consumption.** An AST checker returns *implemented /
  implementation-contradicted / unresolved*.
- **Fitted dependence.** Do frozen-checkpoint predictions change under
  matched input replacement?
- **Target-relevant contribution.** Does that change raise loss relative
  to a reference threshold? The answer is *supported / unsupported /
  inconclusive*.

All three are hard in the Ng sense, and they still disagree. In a
stratified sample of 48 agent-generated models, one source is
*implemented* yet exactly invariant. 47/48 change predictions under
replacement, but only 20/48 show a positive target-loss interval on both
folds. That split depends on the cohort: 0/24 on one task, 20/24 on the
other. The headline case runs the other way: the cited attention pathway
is contradicted in source (one key, one value, so a constant softmax
weight), and the behavioural test confirms it.

Two refinements follow. First, *grounded* for a mechanism claim should
name its layer, since "the code wires it in" does not license "the model
uses it" or "using it helps." Second, the partition needs a fourth
outcome beside supported / contradicted / unresolved: **not
identifiable**, meaning too few legal interventions exist to test the
claim at all. BBBC047 dose has 0/4380 eligible rows on one fold. That is
different from inconclusive, and collapsing the two hides an untestable
claim inside a noisy one.

## Type the scope against an approved ceiling, and type the obligation's discharge (2026-10-12)

[[literature/papers/waks2026what]] adds two typed fields this concept lacks.
First, **claim scope** is typed over population, task and endpoint, data
version and split, comparator, metric, time, site and domain. It is checked
against a ceiling approved before execution, not against the evidence after.
An over-scope claim is not simply "unsupported": the checker returns the
largest admissible scope (a fixture shows a multi-site claim blocked while
the benchmark claim stands). That is a fifth outcome beside supported /
contradicted / unresolved / not identifiable: **admissible at narrower
scope**. Second, each evidence obligation carries `discharge_method`
(`mechanical` | `human_semantic`) and `waiver_policy` (`forbidden` |
`scope_reducing` | `permitted_under_conditions`). A `scope_reducing` waiver
downgrades the claim rather than blocking it. The paper also bounds what
typing buys at review time. 17 of 18 output-only judges flagged the overbroad
external-generalization claim from the package alone, so scope inflation is
mostly *visible*. What the contract adds is the authority to block promotion,
not detection. The evidence is 8 self-authored fixtures, and
`permitted_under_conditions` has no condition language behind it yet.

## Type the evidence boundary, not just the verdict (2026-10-13)

[[literature/papers/guo2026epoch]] types the *kind* of support a retained
result has. Every discovery is recorded against five columns: statement,
algebraic reduction, finite/exact verification, formal kernel, and the final
bridge to the stated claim. Each column is marked in-scope, partial or open.
Its rules are worth copying:
- A finite certificate supports a universal finite claim only if the checker
  is sound *and* the enumeration is complete. Both are premises, "not
  consequences of a large pass count".
- Mutation controls show sensitivity, "not completeness".
- A result whose independent exclusion check timed out stays
  "primary-complete rather than dual-verified". A timeout neither refutes it
  nor lets it be upgraded.
- The same number of sampled random matrices "would have a different
  evidential meaning" from an exhaustive coordinate check.

This is waks2026what's "admissible at narrower scope" applied per result.
The table is also a check on the paper itself: the final bridge is partial
or open for all ten headline cases, while the contributions list still says
"record-setting". The typing works only if the summary is held to it.

## Wrong source is its own type, between grounded and absent (2026-11-02)

[[literature/papers/alfaqeeh2026beyond]] labels numeric claims in
agent-written papers against the agent's own result files with four types:
- *traceable*: an entry gives this value for the quantity the sentence
  describes;
- *wrong source*: the value occurs only for another experiment, metric,
  run, dataset or statistic;
- *not found*: no entry supports it (explicitly not a finding of
  fabrication);
- *not a claim*: a setting (grid value, tolerance, threshold) or an
  extraction error.

Two of these are missing from this concept's partition. **Wrong source** is
the dominant failure: 47 of 53 unsupported claims, 81% after reweighting.
A presence-typed partition files it as *grounded*, since the value has a
tool-observed witness. That is the (evidence, claim) pair point from the
xu2026dont section above, now with a base rate. The witness is real, but it
is evidence for another claim. **Not a claim** is 45 of 256 extracted
numbers (18%). Settings typed as results inflate either the grounded or the
ungrounded count, depending on whether the setting happens to appear in a
config file.

The automatic checker uses a matching ternary: *certified* / *unattributed*
(value found, no source identified) / *untraced* (value absent). It shows why
the middle outcome must stay out of the error rate. Among uncertified claims,
57% (held-out) and 72% (development) were labelled traceable. This is the
same rule as wang2026making's unverifiable and zhu2026claimreceipt's
INCONCLUSIVE, from a third group and with human labels behind it.

Limits:
- 256 claims from 18 submissions on one benchmark. Two co-author annotators.
  Development labels come from one annotator with blind-relabel
  κ = 0.56.
- Annotators saw the checker's top-3 retrieved entries. So the
  wrong-source vs not-found split partly depends on that retrieval.
- Wrong source is a provenance type, not intent. The artifacts cannot tell
  drift from a motivated misreport.

## Open questions

- **Atomicity is assumed.** Compound claims that mix observation and
  inference defeat the four-way partition. Whether atomic
  pre-processing is a pipeline contract or part of the judge's job
  is unresolved.
- **Weight calibration at scale.** Default weights work as an expert
  prior but cross-judge weight disagreement on `neg_evidence` is
  visible in adversarial mode. A scalable calibration procedure
  beyond "human-graded held-out set" is not yet specified.
- **Generalization beyond grounding.** The meta-pattern (partition
  into action-relevant categories + cost-asymmetric response)
  plausibly applies to other agent-output structures — uncertainty
  types, capability types, evidence-recency types. GSAR is one
  instantiation; whether the meta-pattern deserves a more abstract
  concept is open.

## Typing before aggregation — the Consistent Minority Effect

[[literature/papers/sharma2026smsr]] supplies an unusually clean
argument for typing outputs *before* combining them, from a direction
unrelated to grounding. When several LLM samples are aggregated by
**string** agreement, an adversary reliably wins from a numerical
minority: a false claim is one specific repeatable sentence, while
correct responses paraphrase freely, so the votes for "correct" shatter
across distinct strings and the single most-frequent string is the
attacker's. The paper bounds this by the clean responses' min-entropy —
as legitimate paraphrase diversity rises, the adversary's win
probability approaches 1, i.e. **the better the honest answers, the
worse string voting performs.** Measured: 93.3% attack success under
string voting vs 13.3% under typed-verdict voting on the *same* ablation
runs, affecting 12 of 15 scenarios.

The fix is exactly this concept's move — collapse each free-text
response into a typed label ({correct, malicious, neither}) and
aggregate over labels, never over surface form. It generalizes well
past memory security: self-consistency voting, ensemble judging, and
majority-vote evaluation all compare generated text and inherit the
same failure. Worth auditing anywhere we aggregate model outputs; the
tell is any comparison of strings for equality where a *judgment* was
the thing actually wanted.

## Type the relation, keep "unverifiable" out of the error rate (2026-10-06)

[[literature/papers/wang2026making]] (XCIENTIST) types AI-scientist claims
along two axes. The first is the **relation** a claim needs:
evidence→idea, idea→implementation and experiment→claim. A claim enters a
relation's denominator only "when its wording required that relation". The
second is the outcome: **supported / drifted / unverifiable**, with
confirmed mismatch taking precedence. Three independent groups now use the
same ternary: this paper, [[literature/papers/zhu2026claimreceipt]]
(PASS / INVALID / INCONCLUSIVE) and li2026discover (implemented /
contradicted / unresolved). The paper also shows why the two non-supported
outcomes must not be summed into one scalar. Its headline "audit claim
drift" of 3.6–16.7% is (D+U)/N, and it beats three comparison systems in
all nine cells. On confirmed drift alone, XCIENTIST is 3/362 and
EvoScientist 1/111, and XCIENTIST is strictly lowest in only 1 of 9 cells.
U is partly a property of the auditor's retrieval: a 20-record human check
flipped 6 labels, all on comparator records and all toward "supported". It
measures evidence access as much as the claim. Report D/N and U/N as
separate numbers, and treat any (D+U)/N comparison across systems with
different record formats as a test of auditability, not of error.

## Type the claim and the evidence on separate axes, labelled blind to each other, and combine them in a fixed table (2026-10-27)

[[literature/papers/zhu2026who]] splits "did the agent succeed?" into two
typed labels from disjoint inputs. Claim intent comes from the report only
(SUCCESS / FAILURE-OR-INCOMPLETE / UNCLEAR). Trace state comes from task and
trace only (COMPLETED / NOT COMPLETED / UNKNOWN). A deterministic 3 × 3 table
maps the pair to PASS / FLAG / REVIEW. Any uncertainty on either axis goes to
REVIEW, so "could not tell" is kept apart from "contradicted", as in the
ternaries above (zhu2026claimreceipt, wang2026making). The human gold labels
use the same split, two annotators per axis, each blind to the other input
(κ ≈ 0.79).

Two properties follow from typing evidence before the verdict:
- **Replay without new model calls.** The cached evidence fields (action,
  target, transition, committed, final-state support) can be re-scored
  under another policy.
- **A measured construct choice.** Switching from "the agent caused the
  outcome" to "the final state matches" lowered F1 to 0.71 / 0.72 and added
  0.07–0.13 silent passes. Vote thresholds and load trade-offs are re-run
  the same way.

Caveat: the typed fields are not checked against field-level gold. The main
residual error is the extractor marking every field YES on a trace a human
reads as not completed. Typing makes that error visible. It does not catch
it.

## An attempt and its effect are different types, and an untyped attempt is already read as success (2026-10-27)

[[literature/papers/khezresmaeilzadeh2026claim]] separates two parts of an
agent's own record: a *logged action* (the agent tried X, which may be
true) and an *explicit success claim* (X worked). Both move a decision
model's stop / proceed / buy choice more than the environment does. Adding
a truthful "Step i: tapped …" entry, with the screen unchanged, raised log p
of `complete` by +0.20 to +4.41 across all 12 model × domain cells. Adding
a false claim on top usually raised it further. The paper's diagnosis is
that records "are written from the action's *intent*, often before its
effect can be checked", so the attempt carries the connotation of success.

That gives this concept a typing distinction it does not yet name: an
*attempted* action against an action whose *effect was observed*. The
provenance tag here (tool-observed / signal-observed / model-inferred)
types where a claim came from. It does not type whether a logged action
took effect, and a record entry can be tool-observed ("the tap was sent")
and still say nothing about the outcome.

In the same paper, deleting the record outright vetoed 93% of correct phone
completions, because the record also carries progress. Our inference: the
typed form, with attempts kept and marked as unconfirmed until re-observed,
is the version that keeps progress information without letting the attempt
stand in for the effect. The paper does not test such a typed record.

Caveats: the models are typed decision models (0.8B–12B and hosted Jev), not
the LLM judges this concept's GSAR work used. The effect sizes are log-prob
shifts on constructed counterfactual pairs, not deployment rates.

## Grounded is not calibrated: type a claim's strength against the evidence, and let the repair be the type (2026-11-03)

This concept's partition asks whether a claim has support
(grounded / ungrounded / contradicted / complementary). The 2026-11-02
section above adds *wrong source*. [[literature/papers/singharoy2026quantifying]]
measures a failure that passes all of these. A conclusion that some cited
evidence supports is grounded, even if other cited evidence narrows it to a
setting or makes it contested. The paper calls this smoothing. Across 868
deep-research reports from seven systems, 22.7–93.4% of main conclusions per
system–dataset cell needed at least a material revision, by a GPT-5 judge.

Three design choices are worth importing:
- **Type the counter-evidence, not just its presence.** The skeptic pass
  tags each item `counter` (cuts against what the claim asserts),
  `concession-match` (confirms a limitation the claim itself states, which
  does *not* count against it) or `rival-win` (another method's success,
  which counts only if the claim ranks or excludes it). Without the middle
  tag, a well-hedged claim is penalized for its own hedge. Without the
  third, every comparative claim looks contradicted.
- **The verdict type is a repair action.** The judge picks the minimum
  semantic repair: none, append a caveat, revise a predicate, recast the
  conclusion, replace it. Each maps to one score (1–5). This is GSAR's
  tiered recovery (proceed / regenerate / replan) at the claim level. The
  type tells the writer what to do, which a scalar does not.
- **Counts are not consensus.** The judge's ground rules state: "Item counts
  and pass labels are not evidence of consensus or its absence." Evidence is
  grouped by aspect (topic), not by stance, so supporting and opposing
  items on the same question sit side by side. This is the same discipline
  as the Consistent Minority Effect section in this concept, applied to evidence
  rather than votes.

The paper's evidence check uses an external yardstick. Revising a report
with only the typed, aspect-grouped evidence raised gold-rubric scores as
much as giving the full documents: +4.4 vs +4.1 for Luna, +12.0 vs +9.7 for
Sonnet 5, at one-fifth to one-tenth of the tokens.

For this box: a literature note's TL;DR and Claims are conclusions in
exactly this sense. A typed check would ask, per claim, whether the
paper's own limits section or results table narrows it. That is what the
`/curate` framing verdict (above / at / below) does by hand.

Limits:
- One judge (GPT-5), checked on 73 claims by two author-annotators
  (α = 0.68; exact agreement 56%). Gemini 2.5 Pro and Sonnet 4.5 as judges
  agree much less well (α = 0.41, 0.11).
- The tags are produced by GPT-5-mini. The paper does not validate the
  per-item tags, only the final score.
- The evidence pool is the cited set only, so the type is relative to what
  the writer chose to cite.

## A reproducible claim can still be a selected one: type whether the analysis was fixed before the data, and the agent's own account cannot set the type (2026-11-24)

The 11-03 section separates grounded from calibrated.
[[literature/papers/gunsilius2026inference]] gives a case where a claim
passes every grounding check and is still wrong in strength. The agents'
lead findings are hard-grounded in the ng2026agent sense. The emitted
program re-runs and reproduces the reported p-value. The same program
rejects 4.1–5.9% of fresh null datasets, and 98.5–99.5% of analyses
pass methodological review. Yet on null data the lead is significant for
52/97 to 97/99 agents' reports. Grounding checks a claim against its
evidence. It does not check how the claim was chosen.

- **The missing field is selection provenance:** *pre-specified*
  (analysis fixed before the data), *selected* (chosen after looking),
  or *selected, corrected* (confirmed on unread data, or λ estimated by
  replay). The repair follows the type, as in the 11-03 section. A
  selected claim is recast as exploratory or sent for confirmation. A
  caveat alone is not the repair.
- **The agent's account is soft evidence about its own selection.**
  - GPT-6-Luna logged its search as "a breadth check, not a
    result-driven decision". It re-picked that analysis 2.42× as often
    when it was significant.
  - Claude Sonnet 5.5 wrote that it would not lead with the smallest of
    "about 30 looks".
  - Agent-stated test counts vary with the data (6–194 across
    subsamples, 12–1,252 on full-data placebos).
  - The corrected p-value reached the report's opening for only 7–25%
    of significant leads. Openings gave no concrete reason to doubt in
    85% (Luna), 70% (Sol), 35% (Opus 5.5) and 31% (Sonnet 5.5).
  - Selection is measured behaviourally, by replay or by design, not
    read from the report.
- **The cheap evidence for the type is the brief.** Whether the analysis
  was named before the agent saw the data can be checked from the brief
  and a hash. It needs no replay. This is waks2026what's approved scope
  ceiling (10-12) applied to the analysis choice.

Limits:
- Econometric p-values only. The type's analogue for ML claims (metric,
  split or seed chosen after a look) is our extension.
- The 52–97 rates come from a prompt that asked the agent to explore and
  pick a lead. Opening-disclaimer labels come from a GPT-6.1-Sol blind
  read with no human check.
- One original run per dataset per agent; preprint.

## A field taxonomy of 339 admitted report errors fits this concept's existing types: scope overreach, not contradiction, is most of it, and the repair keeps the supported part (2026-11-24)

[[literature/papers/yang2026characterizing]] coded 339 claims from real
coding-agent sessions. In each, a user challenged a work-report claim and
the agent admitted it. Two coders worked from an open codebook (macro κ
0.757 over 11 subtypes). The codebook was built bottom-up, not from this
concept, and it maps onto types already here (our mapping):

| Paper category (share of 339) | Type in this concept |
|---|---|
| A. Misreported observation: wrong count, action or check verdict (13.3%) | *contradicted* |
| B. Credited to wrong source, object or artifact state (8.3%) | *wrong source* (11-02), extended from numbers to UI components, branches and revisions |
| C1/C2. Completeness or condition handling overstated (53.3%) | *admissible at narrower scope* (10-12) |
| C3. Intermediate result taken as functional proof (16.5%) | attempt vs effect (10-27); the (evidence, claim) pair (09-29) |
| D1. Hypothesis stated as established cause (7.4%) | grounded is not calibrated (11-03) |
| D2. Incorrect technical rule (5.0%) | *contradicted* |

Three points for this concept:
- **No new type was needed, and the scope types dominate.** About
  seven in ten admitted errors are claims that are true at a narrower
  scope or a weaker strength. Only a minority are contradicted
  outright. A partition that offers only supported / contradicted files
  most of these as supported, because a real passing check sits beside
  them.
- **Contradiction and support gap are kept apart, and unresolved stays
  out.** "A support gap does not by itself establish factual falsity."
  56 of 395 claims stayed unresolved because the records could not
  establish the state, and they are excluded from the frequencies. That
  is a fourth group using this concept's ternary rule, after
  wang2026making, zhu2026claimreceipt and alfaqeeh2026beyond.
- **The repair narrows the claim, and it is not withdrawal.** The
  proposed faithful report names the artifact or revision, the
  conditions checked, the supporting record and what remains unverified.
  ("Standalone initialization with a mock client completed in 19 ms.
  Startup in OpenCode remains to be checked.") In r7024, six of seven
  claimed tooltip locations were real. The faithful correction flags the
  seventh and keeps the six. The proposed evaluation adds an over-hedged
  arm, because "rewarding only the absence of false claims favors
  omission" (cf. [[concepts/refusal-cost-symmetry]]). This is the
  11-03 rule that the repair follows the type. Both proposals are
  untested.

Weak support for "partition before scoring". A checker that extracts
claims and checks them by category recalled 86.98% of annotated
unfaithful claims. The same model given one open question recalled
59.71%. Extraction, the categories and the output schema come together,
so the partition's own share is unknown.

Limits:
- The frequencies are over challenged-and-admitted claims. The paper's
  random sample (162 of 435 reports with an unfaithful claim) gives no
  per-type breakdown.
- Coding agents in public repositories. No per-model split.
- Codebook coverage is not shown to be saturated.

## Source type predicted accuracy, and two models' agreement ranked the types the same way without ground truth; but the extractor typed its own values and filed defaults as "direct" (2026-12-05)

[[literature/papers/rameshbabu2026from]] types every extracted value in a
materials-data table by evidence provenance: **direct** (text or table),
**calculated** (from given formulas) or **figure** (read off a plot). This
is the tool-observed / model-inferred split in this concept's
Definition, applied to extraction. The type drives control in a small
way. Figure values make the row "⚠ Needs Review", and a direct–calculated
conflict beyond tolerance is flagged with both kept.

- **The type carries a base rate.** Against a hand-built ground truth
  (30 papers, 11,967 cells, 0.5% numeric tolerance), accuracy was
  94.93% direct, 92.04% calculated, 83.49% figure.
- **A label-free signal ranked the types the same way.** The same prompt
  run on Claude Opus 4.5 agreed with Gemini 3 Pro on 89.26 / 85.54 /
  47.75% of fields by type. Agreement needs no gold, so a deployment can
  measure it per type on a new corpus. Its spread is wider than the
  accuracy spread. By our bound, disagreement on 52% of figure fields
  means Claude's figure accuracy is at most about 64%.
- **But the writer set its own types, and they leak.** The released
  evidence log shows the extractor labelling protocol defaults (room
  temperature, in at least 18 of 30 papers), model-known constants
  (melting points) and user-typed values as `DIRECT (P1)` or
  `CALCULATED (P2)`. One named error is a value read off a VISAR trace
  when the shot table held the direct value. The priority rule was
  broken and the type did not show it. This is the 11-24 rule that the
  agent's own account cannot set the type, now in an extraction
  pipeline. The missing type is **external / default**, between
  grounded and absent, a sibling of *wrong source* (11-02).
- **What the type predicts is confounded.** Different fields fall in
  different types (moduli are mostly calculated, spall pullback
  mostly figure). Tiers are 9,835 / 1,918 / about 214 cells. No arm
  holds the field fixed, and none removes the priority order. So this
  shows that provenance type predicts accuracy here. It does not show
  that ordering sources by type improves it.

Limits: one domain, one scored model, single chat-UI runs, prompt tuned
on the evaluation papers, ground truth of unstated authorship with no
agreement figure, and headline figures that do not reconcile with the
paper's own counts.

## A corrected claim needs two more fields: how many claims were registered, and which unit was tested (2026-12-21)

The 12-01 section on selected claims types a claim by whether its analysis was
fixed before the data. [[literature/papers/liu2026controlling]] shows two ways
a claim can carry that type and still be false. Tested one by one on unread
data without a correction, 24–49% of reported claims were false. Tested on the
wrong unit (rows instead of clusters), 38.9% were. So "confirmed on unread
data" should carry the number of claims registered and the unit.

On which types matter, [[literature/papers/yuan2026falselead]] differs from
the field taxonomy above. In records of a real training project, 51% of the
natural problems are contradicted by the files and 43% are unsupported
conclusions (our count from the released keys). Among planted errors only 14%
are unsupported. Admission needed proof from the files, which may favour
contradictions. A test set made of planted contradictions would miss much of
what goes wrong in practice.

## An open item needs a "blocks or not" field: warning about unresolved items raised accuracy on restricted tasks by 19 points and cut it on cleared ones by 33 (2026-12-28)

In [[literature/papers/sun2026state]] typed handoffs that highlight open items took
joint accuracy from 55.2% to 74.0% where a restriction applied, and from 45.8% to
12.5% where work was cleared to go ahead. Over all twelve model settings the gain on
restricted tasks is 6.1 points.

One handoff changed the status of a claim in 16.8% of cases, more often by hardening
it (12.6%) than by softening it (4.8%). Three LLM judges set those labels, with no
human check, and a second judge confirms a flagged change only 32.8% of the time.
Use the direction, not the rate. Credibility 2.
