---
kind: paper
title: "Certifying That an Agent Skill Helps: Anytime-Valid, Resubmission-Proof and Verifiable Admission for Skill Registries"
authors: ["Sai Praveen Chettupalli", "Narahara C. Dingari"]
institutions: ["Independent researcher", "Worcester Polytechnic Institute (Department of Data Science)"]
year: 2026
venue: "arXiv 2611.40028 (cs.AI), v1 2026-11-29 (59 pages, JMLR-style template, no venue named). LLM assistance (Claude) for code, analysis scripts and drafting, per the paper's disclosure"
peer_reviewed: false
url: "https://arxiv.org/abs/2611.40028"
code_url: "https://github.com/ncdingari/skill-admission-gate"    # nixigate package, experiment scripts, params.yaml, ledger + transcripts + verifier for every live study; study-1 SkillsBench job folders in a separate archive linked from DATA.md. Not opened at ingest.
citations: null
source: "raw/papers/chettupalli2026certifying.pdf"
added: "2026-12-08"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/skill-library-lifecycle]]"
  - "[[concepts/pass-at-k]]"
  - "[[concepts/hce-evaluation]]"
tags: ["skill-admission", "skill-registry", "anytime-valid", "e-values", "betting-test", "futility-margin", "e-lond", "online-fdr", "alpha-spending", "resubmission", "lineage", "commit-reveal", "public-beacon", "hidden-variants", "parametric-task-generator", "stale-baseline", "placebo-control", "paired-design", "skillsbench", "swe-skills-bench", "recomputable-credential", "winner's-curse"]
---

# Certifying That an Agent Skill Helps: Anytime-Valid, Resubmission-Proof and Verifiable Admission for Skill Registries

## TL;DR

A skill registry that lists skills on a with-and-without run is running a
hypothesis test sequentially, across many skills, for authors who can
resubmit. The paper assembles a gate valid under all three: a paired exam
on hidden variants drawn from a generator whose seed is committed before a
public beacon value exists; a betting test (Waudby-Smith–Ramdas, level-tuned
grid mixture) with a futility margin; e-LOND online FDR control across exams
with alpha-spending over a skill's resubmission lineage; and a credential
binding both arms' transcripts so anyone can recompute the decision. In
simulation, re-checking a t-test after every variant admits 20–35% of
useless skills, and a **stored (stale) comparator breaks every gate, valid
or not (65–99%)**; a useless skill resubmitted 20 times passes a per-exam
gate 42.4% of the time and 2.4% under lineage spending. On released data,
a one-off fixed-sample BH analysis certifies 21 of 87 SkillsBench skills and
they replicate on held-out configurations, but sequential online control
over 18 units certifies 2.4 on average; no betting test admits any
SWE-Skills-Bench cell from 10 units. Certifying the median helpful curated
skill would take about 56 variants per exam (135 with library-wide control).
Live studies with Claude Haiku 5.5 and Nemotron 3.5 Super VL mostly run on
single-call task families the authors built so the skill helps a lot; there
the gate admitted helpful skills in 28–52 variants and refused placebos, a
planted leak and wrong-instruction skills, but it also admitted a
same-activity placebo that genuinely raised the pass rate, and on DeepMind's
mathematics generator no published math skill helped.

## Claims

- Skill admission is a sequential, multiple and resubmittable test; a
  registry needs four properties at once: validity under optional stopping
  (R1), FDR control over its history (R2), bounded false admission over a
  resubmission lineage (R3), recomputability by a third party (R4) (§3).
- The components are not new (betting CS, e-LOND, classical lineage
  spending); the combination for admission under resubmission is (§1).
- "Stop each exam at 1/α, then apply e-BH" admits nothing: a stopped
  wealth sits just above 1/α, so e-BH needs most of the window to cross
  (Remark 2).
- Theorem 7: resubmission-proofness costs an honest author at least
  H(π)/K_inf extra variants (entropy of their attempt-count law over the
  per-variant information), attained by spending by π; a mismatched
  schedule adds KL(π‖q)/K_inf (§5).
- In a registry past ~50 exams with online FDR control, the e-LOND level
  is the binding one in all but ≤ 0.52% of exams, so lineage protection is
  "nearly free"; the entropy price binds for a new registry or one that
  budgets lineages separately (E19, simulation).
- Current per-skill evidence is too thin for sequential certification at
  library scale; parametric generators can supply the hundreds of paired
  units needed, and also control leakage (§7.1, §7.3, §8).
- Running both arms concurrently on the same variants matters more than
  the choice of test (§7.2).
- The stopped estimate overstates the lift; credentials should lead with
  the anytime-valid lower bound (§4.4, §7.5).

## Methods

- **Exam (§3).** Agent a, skill s, comparator s0 (no skill or incumbent).
  Variant i from generator G(σ, i) with a deterministic verifier; r attempts
  per arm, arm order randomized; D_i = mean paired difference in [−1, 1].
  Null H0: conditional lift ≤ δ for every i (stated conditionally because a
  marginal null can be gamed: the paper's one-coin example admits with
  probability 1/2). Requires i.i.d. variants from unpredictable seeds,
  stateless calls (no shared memory, caching or batching across variants),
  index-order consumption, no repeated seeds, arm-blind exclusions.
- **Gate (§4).** Skill digest logged at b0; proctor commits H(σp‖ρ‖θ) at
  b1; seed = H(σp‖β_b2) from a drand-style beacon at b2 > b1; reveal after.
  Betting wealth K_n ≥ 1/α admits; a downward futility bet at δ_f = 0.05
  rejects; else reject at N_max = 600. Level α_t from e-LOND
  (α·γ_t·(R_{t−1}+1)), lineage attempt k at min(α_t, α·γ^lin_k). Every
  commitment consumes an index whether or not it finishes, so abandoning an
  exam cannot reset the level. Credential: Merkle roots of both arms, θ,
  N, Δ̂, LCB, decision; verifier re-runs only the deterministic graders.
- **Released data (§6).** SWE-Skills-Bench: 98 skills × 4 configurations ×
  10 requirement batches = 392 cells, D = batch pass-rate difference (69%
  zeros). SkillsBench: 87 tasks × 18 configurations, 3 trials per arm,
  D = (passes with − without)/3 (mean 15.8 pts, 54% zeros; the released
  registry gives 15.8 pts and a 36.6% no-skill rate against the paper's
  published 16.6 and 33.9%). The 18 configurations are harness-model
  pairs, treated as stand-ins for variants.
- **Simulation (§6).** Logit model with variant difficulty, per-variant
  skill effect and common random numbers; defaults have no published
  values and are swept, plus a moment-matched fit to SkillsBench (s_θ =
  s_g = 2.25, ρ = 0.95, at the grid edge). Seven gates (fixed-n t at n =
  137; t re-checked each variant; 95% CI re-checked every 10; discordant
  SPRT; mSPRT; PrPl betting; grid betting). Null cells 20,000 replicates,
  power cells 4,000. E1–E25.
- **Live studies (§7.6, App. C).** Study 1: OpenHands + Haiku 5.5 on all
  87 SkillsBench tasks, 3 trials per arm. Studies 2–5: direct API calls
  with the skill as prompt text, not an agent harness. Families: access
  logs with two undocumented conventions (study 2), order exports with a
  test-order channel code (3), AP style / Sentry commit messages / APA 7
  with published skills used byte for byte (4, 4b, 4c), DeepMind's
  mathematics generator, primality and large division (5). Each study and
  model is its own registry history; Nemotron via OpenRouter pinned to the
  bf16 endpoint, 16,000-token limit. Studies 1–3 committed PrPl (cap 1/2);
  4–5 committed the grid bet.

## Results

- **SWE-Skills-Bench (E8).** The source paper's uncorrected sign-flip rule
  marks 5 of 392 cells (4 skills) golden; 0 survive BH; no betting test
  admits any cell (the grid bet needs 7 straight wins; no cell's wealth
  passed 7.6 of the 20 needed). Pooling a skill's 40 units: 10 pass
  uncorrected, 1 after correction, 1 by grid betting. Uncorrected calls
  carry signal: flagged cells show +7.9 pts on the other three
  configurations, positive 80% vs 48% baseline.
- **SkillsBench (E9).** With 18 units: t-test 27/87, BH 21, grid betting
  17 per exam, e-BH on final wealth 10. Skills admitted on a random half
  of configurations (22.8 on average) show +45 pts on the other half,
  positive 92%; BH admissions 14.8, +57 pts, 99% positive. **Online
  e-LOND in random arrival order: 2.4 on average** (0–5 over 90% of
  orders; Bonferroni α/87: 2; PrPl: none).
- **False admission under nulls (Table 1, %).**

  | Gate | Boundary | Worst case | Stale baseline | SWE null |
  |---|---|---|---|---|
  | Fixed-n paired t | 4.9 | 4.3 | 65.4 | 3.3 |
  | t re-checked each variant | 32.0 | 34.5 | 98.7 | 30.3 |
  | 95% CI re-checked every 10 | 18.1 | 18.9 | 96.8 | 15.4 |
  | Discordant SPRT | 4.3 | 4.2 | 69.7 | – |
  | mSPRT | 1.3 | 1.3 | 75.6 | 0.5 |
  | Betting, grid (deployed) | 2.7 | 2.8 | 66.3 | 2.8 |

  Stale baseline: comparator stored from an earlier snapshot, provider's
  model since improved by 0.5 logit (about +8.4 pts on the 33.9% base
  under the default difficulty spread; our arithmetic), skill has no
  effect.
- **Design departures (E21, Table 8).** Grid gate: 2.9% under the design;
  ≤ 5.1% for mild departures; 15.5% when a model change hits only the skill
  arm; 11.5% with shared effects over blocks of ten variants; 7.4% / 9.9%
  at 20% repeated seeds / excluded skill-arm losses; 22.2% with an
  exam-level ±0.05 lift shift. The fixed-n test fails in the same cells.
- **Cost (Table 2, E18).** At 80% power and a 10-pt lift: fixed-n 137,
  grid 148 variants (227 on a useless skill). At 95%: 239 vs 167. At the
  16.6-pt curated lift: 55 vs 57 (80%), 96 vs 64 (95%). The futility
  margin cuts a useless skill's spend from 570 to 362. With a margin δ =
  0.05 the betting gate has 44% power vs 81% for a margin-planned fixed-n
  test; the discordant SPRT is cheapest where it applies.
- **Library (Table 3, E3; 10 windows × 20 candidates, 80% null).** Per-exam
  betting without correction: FDR 10.1%, power 95%. Stop at 1/α then e-BH:
  power 0. e-LOND (γ ∝ t^−1.6): FDR 0.1%, power 82%, 356 variants; uniform
  γ over a planned horizon: 1.0%, 88%. Stopped e-BH (E20): 91% power, 1.7%
  FDR, the better rule when exams run side by side on independent data.
  SWE-like library (94% no effect, E5): 52% of fixed-n admissions useless,
  75% for the re-checked CI, 35% for per-exam betting, 0% with e-LOND, at
  23,702 agent runs per truly helpful admission.
- **Resubmission (E3, Fig. 5).** Useless skill to a per-exam betting gate:
  admitted within 5 attempts 12.7%, within 20 attempts 42.4% (98.1% with
  the re-checked CI). Lineage spending: 2.4%.
- **Variants per certified skill (E24).** Resampling SkillsBench's 18
  per-configuration differences: median helpful curated skill 56 variants
  at per-exam α, 135 at α/87 (bootstrap 31–75, 62–178); only 81%
  certified within 600 at α/87; e-LOND median 127. Selection-flattered:
  selecting on nine configurations and costing on the other nine gives 109
  vs 75 in-sample.
- **Reporting (E4, E6, E7, E15).** Stopped estimate overstates the lift by
  67% at Δ = 0.05; anytime-valid LCB covers ≥ 98.1% but sits just above
  zero at admission. Planted lookup tables caught by normalized + decoded
  matching, no clean-skill false positives; a skill shipping the generator
  is not caught. Verification 0.05 s for a 600-variant credential, 936
  bytes of log per exam. A static security scan of the 87 SkillsBench
  skills was uncorrelated with lift (Spearman −0.16); one real concern in
  8 flags.
- **Live study 1 (SkillsBench, OpenHands + Haiku 5.5).** 56 tasks excluded
  for harness failures and 2 never run, leaving 29 scorable; D̄ = 0.13 (9
  positive, 2 negative), wealth 2.25 of 20, LCB −0.32: nothing admitted.
  About US$75. One amendment raised the budget after the first batch was
  seen (valid under Prop. 1, logged).
- **Live studies 2–3 (author-built families).** Helpful skills admitted at
  τ = 28 (Haiku, 28/0 passes) and 52 (52/26); Nemotron 29 and 50.
  Placebos, the planted leak (answers for 300 public seeds, 12/12 with and
  without) and harmful skills stopped for futility. In family 2 the
  no-skill rate was 6%, so the harmful skill could not show harm. In family
  3 the harmful skill lowered the pass rate in 12 of 12 discordant variants
  (post-hoc p = 0.0002), but the anytime-valid upper bound was still 0.166,
  so it was refused, not certified harmful. The five placebo resubmissions
  had D = 0 throughout with Haiku: by the paper's own account an
  implementation check, not evidence for lineage spending. Costs US$2.33,
  3.69 (Haiku), 9.95 (Nemotron).
- **Live study 4 (published skills).** Selection rule fixed in advance
  (first shortlisted skill with Haiku calibration lift in [0.05, 0.40]):
  APA 7 (lift 0.20). Admitted at 72 (71/61) with Haiku and 64 (62/49) with
  Nemotron. AP style (lift 0.80) and Sentry commit (0.90) ran outside the
  rule as 4b/4c and were admitted in 11–16 variants. The APA placebo was
  stopped for futility with Haiku and ran to N_max with Nemotron (471/457
  over 600). In the Nemotron APA arm, HTTP 429 errors excluded 171 of 774
  placebo pairs and 230 of 294 skill pairs (arm-blind by rule; 168 vs 180
  failed calls). **Study 4b's placebo was admitted on both models** (Haiku
  44 variants, 9/1; Nemotron 68, 8/0): generic newsroom advice made Haiku
  write "over" for "more than" in 12 of 31 briefs (0 without).
- **Live study 5 (DeepMind mathematics, external family).** All three
  published math skills had negative lift (−5.0 to −18.8 Haiku, −2.9 to
  −19.6 Nemotron) and were stopped for futility within 161 variants; the
  placebo too. With Nemotron the "harmful" skill lifted +5.7 pts over 600
  variants (LCB −2.1) and ran to the cap: it cut token-limit hits from 35%
  to 1%. Replays of the 602 pairs admit by 600 in 18%, median 1,205
  variants, 81% by 2,000. US$6.58 total.

## Critique / open questions

- **The live admissions are on families built for the skill to win.**
  Studies 2–4 use task families the authors designed (study 4's are graded
  on rules the skill states); helpful skills went 28/0 and 11/1. The one
  external family (study 5) produced only refusals. The paper says so: it
  has shown the gate refusing on an external family, not admitting on one.
- **"Agent skill", single-call evidence.** Only study 1 runs an agent
  harness, and it admitted nothing with 29 of 87 tasks scorable. Studies
  2–5 are API calls with the skill as prompt text. Multi-turn agent runs
  share state across steps (caching, memory), which is exactly the class
  of departure E21 shows breaks the conditional null.
- **"Admitted every skill whose lift could be certified within budget" is
  close to a tautology.** The informative parts are the refusals (leak,
  placebos, wrong instructions) and the admitted placebo; the false-
  admission rate itself rests on simulation, not on the handful of live
  exams.
- **The stale-baseline column is a demonstration, not a measurement.** A
  0.5-logit drift is about 8 pts of pass rate under the default model
  (our arithmetic), close to the 10-pt design lift, so any test reads it
  as lift. Only that one drift size is run. The direction is the point;
  the 65–99% is set by the chosen drift.
- **The 18 "units" are configurations, not variants.** Cost and
  certification figures on SkillsBench treat harness-model pairs as
  exchangeable exam variants, which the paper says it cannot test; they
  are planning estimates, and optimistic (skills selected on lift).
- **"Nearly free" is conditional.** Resubmission protection is cheap only
  because online FDR control already sets a stricter level; the entropy
  price binds for a new registry. It is a simulation result (E19).
- **A refusal is not a verdict of harm, and a futility stop is not a
  verdict of uselessness.** The harmful skill was refused with an upper
  bound of 0.166; the Nemotron "harmful" skill helped and was capped out.
  Flagging harm needs its own test and error budget.
- **Same-activity placebos are not inert.** Study 4b is a methodological
  finding in its own right: matched length and presence are controlled,
  task framing is not. The paper's fix: a control that cannot help comes
  from an unrelated activity; a same-activity placebo tests whether the
  specific rules add to general advice.
- **Model-conditional.** Credentials are conditional on the served
  snapshot (F0); token-budget truncation (Nemotron 8–35% of calls) is part
  of what is certified.
- **Against the candidates-file entry (item 11).**
  - Correct: arXiv 2611.40028, 2026-11-29, 2 authors; the four components;
    "nearly free in a mature registry"; "no betting test admits a skill
    from 10 paired units"; "2.4 of 87 SkillsBench skills from 18". No
    wrong number or ID; the summary tracks the abstract.
  - Slips: the 10-unit result is SWE-Skills-Bench only (392 cells), not
    both benchmarks; "nearly free" is a simulation result conditional on
    online FDR already binding; the 2.4 is a mean over random arrival
    orders and the 18 units are harness-model configurations.
  - Missing: the one-off BH analysis certifies 21/87 and replicates on
    held-out halves (signal real; the thinness is for sequential online
    certification); the stale-baseline result (65–99%, every gate); the
    re-checked t/CI rates; lineage 42.4% → 2.4%; live studies mostly on
    author-built single-call families; the admitted placebo; study 5's
    all-refusal.
  - The Why is above the text. (1) PACE (2606.08106) and SAGE
    (2609.36043) have no notes in the graph: both are cited-only
    candidates (PACE in zeng2026resolution, gao2026trustworthy,
    so2026masked, hu2026winners and as a TRUST baseline in
    [[concepts/budget-as-ceiling]]; SAGE in so2026masked only), and this
    paper cites neither. The registry-level problems are already in the
    graph from other sources: cross-round FDR via e-LORD
    ([[literature/papers/gao2026trustworthy]]), near-copy resubmission
    ([[literature/papers/qu2026propose]]) and discard-and-retry
    ([[literature/papers/bacon2026evidencetree]]). (2) "At current sample
    sizes, almost no skill can be certified to help" overstates the
    paper: a fixed-sample BH analysis certifies 21 of 87, with held-out
    replication. What fails is sequential, online certification. (3) The
    11-30 reanalysis ([[literature/papers/zhang2026what]]) is about losses
    and a level gate at ≤ 3 trials (no single loss survives FDR; only
    losses above ~24 pp detectable), not certification of help. The
    pairing that holds is "≤ 18 paired units cannot support a per-skill
    decision in either direction".
  - Verdict: summary at the full text (abstract-faithful, two scope
    slips); the Why is above it.

## Trust signals

- **Credibility:** 3. Two authors, one independent researcher and one WPI
  data-science faculty member; arXiv preprint, not peer-reviewed, with an
  LLM-assistance disclosure. Weighs up: code, params.yaml, hash-chained
  ledgers, transcripts and a verifier released for every live study;
  pre-committed selection rules, power plans and exclusion rules with
  deviations logged; theorems with proofs; the paper reports its own
  admitted placebo, capped-out skill and benchmark-study failure. Weighs
  down: author-built task families for every admission, simulation-borne
  error rates with unpublished nuisance parameters (fit at the grid edge),
  a small live sample, two models.
  - For:
    - Every live decision recomputable from released ledger and
      transcripts; tampering with one grade makes the verifier fail.
    - Negative and messy results reported (4b placebo, study 5 cap, study
      1's 56 exclusions, three protocol deviations).
    - Robustness sweeps (E14 moment-matched model, κ correlation, E21
      design departures).
  - Against:
    - The 18-configuration resampling assumes exchangeability it cannot
      test.
    - Live studies are single-call prompts, not agent runs, apart from
      study 1.
    - No external family with an admission.

## Follow-up

- **Relevance:** 4. Material new evidence for
  [[concepts/skill-library-lifecycle]]'s admission gate: what a valid
  with-and-without decision costs (≈ 50–135 paired variants per certified
  skill), that a same-activity placebo can itself help, and that a refusal
  is not a harm verdict. Second source for
  [[concepts/pass-at-k]]'s "a level from an earlier collection is not a
  baseline" (wang2026harness) and third source, with qu2026propose and
  bacon2026evidencetree, in [[concepts/hce-evaluation]] that retrying
  until a pass needs an error budget over the attempts. Not 5: mostly
  simulation and author-built single-call families.
- **Box check (our inference).** claude-system skills change through
  /elevate proposals and human review; no skill change on this box has a
  paired exam behind it. At the paper's costs (tens of variants for a
  large lift, hundreds for a 10-pt one, run concurrently), a skill edit
  judged on a handful of sessions is uncertified, and should be labeled
  so, not "helps". A task with a parametric generator is the only place
  such a gate is affordable.
- **Cheap checks.**
  - Open the repository's ledger for study 4 and confirm the Nemotron
    APA skill exam's 230-of-294 exclusions are arm-balanced pair by pair.
  - Re-run the stale-baseline cell at drifts smaller than the design
    lift (the paper sweeps only 0.5 logit), to find where a stored
    comparator starts to matter.
  - Run the gate on one external agent benchmark with a generator (not
    single-call prompts).
- **Concept candidate waiting for a second source.** *Committed-seed
  renewable holdout*: exam items drawn from a parametric generator whose
  seed mixes a committed secret with a public beacon value that did not
  exist at commit time, so each exam is fresh, a skill cannot carry
  answers for it, and the decision is recomputable from logged
  transcripts. bacon2026evidencetree overlaps on the ledger and on "fresh
  resource" replication, not on the commit-reveal seeding, so for now it
  stays a section under [[concepts/hce-evaluation]].
- **Candidates** (cited, not yet in the graph):
  - Yin, Liu & Qi 2026, "When Is Enough Enough in Self-Evolving LLM
    Systems?" (arXiv 2610.04756). Anytime-valid paired detector for when a
    self-evolving system stops improving; the paper's closest neighbour.
  - Gao et al. 2026, BB-EDGE, anytime-valid LLM leaderboards (arXiv
    2609.32248).
  - Li et al. 2026b, SkillsBench (arXiv 2602.12670); Han et al. 2026,
    SWE-Skills-Bench; Yang & Ding 2026, WebDev-Skills-Bench (arXiv
    2608.23067).
  - Ying et al. 2026, OpenSkillEval (arXiv 2605.23657): 30 community
    skills, many do not beat no skill.
  - Li 2026, "Who Drifted: the System or the Judge?" (arXiv 2606.15474).
