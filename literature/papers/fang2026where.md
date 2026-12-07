---
kind: paper
title: "Where Self-Evolving Memory Systems Lose Their Gains: Failure Modes of the Evolution Loop"
authors: ["Bowen Fang", "Xiaobin Wang", "Tianshu Xiao", "Kangning Zhang", "Xiaoqing Zhang", "Liang Wang", "Xiaonan Shi", "Junming Chen", "Pengjun Xie"]
institutions: ["Institute of Automation, Chinese Academy of Sciences (NLPR)", "University of Chinese Academy of Sciences", "Zhongguancun Academy", "Alibaba Group (Alibaba Token Hub)", "Shanghai Jiao Tong University", "Zhongguancun Institute of Artificial Intelligence"]
year: 2026
venue: "arXiv 2611.39847 (cs.AI), v2 2026-12-02 (11-page main text, 52 pages with appendices A–H); no venue stated"
peer_reviewed: false
url: "https://arxiv.org/abs/2611.39847"
code_url: null    # Reproducibility statement: "We will release the harness code, the analysis scripts, and the question-level records of every evaluated version." No URL in the PDF.
citations: null
source: "raw/papers/fang2026where.pdf"
added: "2026-12-07"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/pass-at-k]]"
  - "[[concepts/evolutionary-expansion]]"
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/skill-library-lifecycle]]"
tags: ["self-evolving-memory", "evolution-loop", "acceptance-rule", "evaluation-noise", "rerun-unchanged-control", "loop-rerun", "repairs-and-regressions", "shared-component-regression", "failure-attribution", "replay-probe", "gold-evidence-probe", "paired-acceptance", "development-set-resolution", "winners-curse", "judge-sensitivity", "evolvemem", "mempro", "autoresearchclaw", "gepa", "locomo", "mem-gallery", "longmemeval"]
---

# Where Self-Evolving Memory Systems Lose Their Gains: Failure Modes of the Evolution Loop

## TL;DR

A measurement study of four self-evolution loops for conversational
memory systems: EvolveMem ([[literature/papers/liu2026evolvemem]]),
MemPro, AutoResearchClaw (ARC, an autonomous research loop, in eight
configurations) and GEPA. They run on LoCoMo, caption-only Mem-Gallery and
LongMemEval_S. Every question's outcome is recorded on every version, and
each loop is tested with interventions the agent never sees: re-evaluating
unchanged versions, rerunning whole loops, replaying failures and
answering from gold evidence. Three findings:
- **Evaluation.** Re-evaluating an unchanged version flips about 3%
  (F1-scored loops) to about 10% (judge-scored) of outcomes, and 44–96%
  of accepted steps lie inside 2σ of that noise.
- **Revision.** Edits aimed at the bottleneck stage repair more, but
  break correct questions at the same 4–6% rate, mostly through
  components every query shares.
- **Retention.** Late repairs fall to the level of an unchanged system's
  flips while regressions persist.

The proposed fix adds a stable/fragile ledger, repair rounds and paired
acceptance to MemPro. It raises development accuracy and narrows
run-to-run spread, but **its held-out gain over unmodified MemPro is not
significant** (Welch p = 0.08 in the 5-run matched controls). It also
costs about 2.8× the agent tokens. The abstract's "held-out accuracy also
improves by about 3–5 points" is a gain over the root, which unmodified
MemPro also makes (+3.79 pp).

## Claims

- Self-evolving loops rest on three assumptions: evaluation identifies
  failures, edits repair them, accepted repairs persist. Each fails
  measurably (§1, abstract).
- "At least half of the accepted single-step gains fall within this
  evaluation noise" (abstract). §3 qualifies it: "Such gains need not be
  spurious, but a loop that evaluates each revision once cannot tell
  them from a re-evaluation of its parent."
- Targeting the bottleneck stage "raises the chance of a gain while
  leaving its price, the broken questions, largely unchanged", "largely
  because revisions change components shared by all queries" (§4).
- "Repairs decline toward the level of answer flips observed in an
  unchanged system, while regressions persist" (§5).
- Verified feedback, repair rounds and paired acceptance each reduce the
  loss they target, and held-out accuracy improves "with much lower
  run-to-run variation" (§6).
- The repair / regression / no-edit-flip decomposition needs only
  per-item outcomes and repeated no-edit evaluations, so it "applies
  beyond memory systems to other iterative self-improving loops" (§1).

## Methods

- **Loops (§2, App. B.2, Table 6).**
  - EvolveMem tunes the retrieval configuration of a fixed pipeline. Its
    released elitist loop runs ≤7 rounds from BM25-only, k = 5.
  - MemPro rewrites its own memory program (code and prompts) over 10–15
    rounds. Evolving agent kimi-k3, task model Qwen3-30B-A3B at
    temperature 0.3, judge Qwen3-max.
  - ARC runs on EvolveMem's weak initial pipeline, because ARC's release
    holds only its final system (Omni-SimpleMem). Eight configurations:
    closed (configuration only) vs open (also extraction and answer
    prompts), × diagnoser reads root (r0) vs incumbent (inc), × memory
    handling. ARC was also run on Omni-SimpleMem itself (App. E.2).
  - GEPA optimizes five prompts of MemPro's initial pipeline. It writes
    no diagnosis, so it enters only the feedback and retention analyses.
  - EvolveMem and ARC evolve on all questions of one conversation and are
    scored in sample. Their "held-out" in Table 1b is transfer to other
    conversations. MemPro and GEPA evolve on a random 10% (154 of 1,540
    LoCoMo questions) and hold out the rest, but development and held-out
    questions share conversation histories. Only LongMemEval (100 / 400)
    holds out whole histories.
  - Main runs use Qwen models throughout. App. E.3 substitutes GPT-4o and
    GPT-4o-mini as diagnoser, answer model and ARC agent.
- **Outcome.** Binary y ∈ {0, 1}: nonzero token F1 for EvolveMem and ARC
  (the paper calls it "a lenient criterion rather than a check of
  semantic correctness"), the judge's verdict for MemPro and GEPA.
- **Two levels of repetition (App. B.5).**
  - *Fixed-version re-evaluation* freezes configuration, memory, prompts
    and questions and **regenerates the answers**. Table 1a applies it
    three more times to each loop's selected version.
  - *Evolution repetition* reruns the whole loop four times from the same
    root, drawing new proposals and executions (Table 1b). **The four
    reruns share one extracted memory.**
  - Separately, the stages are repeated one at a time on MemPro's root
    (Table 22): rejudge fixed answers, regenerate answers from fixed
    memory, rebuild memory and answer.
- **Failure stages by intervention (§2, App. C.1).** Each failure is
  first replayed on the same version at temperature 0. One that turns
  correct is *replay-correct*. Otherwise it is answered from its
  annotated gold evidence. One that stays wrong is *gold-unresolved* and
  gets no stage. The rest are *attributable*, and two further
  interventions assign them to extraction (S1), retrieval (S2) or answer
  generation (S3). The bottleneck stage s* is the stage with the most
  attributable failures. Label checks (Table 13):
  - repeated probing agrees 0.90 (EvolveMem, ARC);
  - a GPT-4o-mini probe solver gives the same bottleneck in 14/16 LoCoMo
    rounds and 5/5 Mem-Gallery rounds;
  - 92 hand-annotated failures match the probe on 86%.
- **Repairs and regressions (Eq. 3).** Every executed revision, accepted
  or not, is paired with the parent it actually modified. F counts
  wrong → right questions and B counts right → wrong, so ΔAcc =
  (|F| − |B|)/N exactly. Eq. 4 approximates ΔAcc ≈ (1 − p)φr − ph +
  (ε⁺ − ε⁻): targeted repairs, minus regressions among correct
  questions, plus no-edit flips.
- **Intervention arms (§6, App. C.4, F.4).** The harness evaluates every
  version twice and replays the first evaluation's failures at
  temperature 0. A question is *fragile* if the two evaluations disagree,
  *replay-correct* if both fail and the replay succeeds, otherwise
  *stable*.
  - E1 shows the agent this ledger. E2 adds the failure stages (one
    exploratory run).
  - A repair round gives a separate session only the questions a
    revision repaired and broke, and asks it to narrow the change.
    Question-keyed special cases are banned, and the harness checks the
    diff for them.
  - Paired acceptance (Algorithm 1) counts stable repairs f and stable
    regressions b against the incumbent, excluding fragile questions. It
    accepts if f − b ≥ 1 and z = (f − b)/√(f + b) ≥ 1. The paper says
    "the threshold z ≥ 1 ... is a design choice rather than a
    significance test".
  - Runs: E0 = unmodified MemPro, 4 runs; E1, 3; E2, 1; E1 + repair, 3;
    E2 + repair, 1. All are ten rounds on the seed-2028 split (154
    development, 1,386 held-out questions).
  - Matched controls under a local task model and judge, 5 runs each:
    E0, **E0-2x** (two evaluations per version, select by the mean, no
    ledger, replay or repair) and E1 + repair.

## Results

- **Re-evaluation noise (Table 1a, Table 10).**

  | Loop (LoCoMo) | Flip rate | 2σ of score | Accepted steps within 2σ |
  |---|---|---|---|
  | EvolveMem | 2.7% | 1.4 pts | 7/14 (50%) |
  | ARC closed/r0 | 2.7% | 2.7 pts | 21/31 (68%) |
  | ARC closed/inc | 3.2% | 1.6 pts | 15/27 (56%) |
  | ARC open/r0 | 2.7% | 1.5 pts | 9/17 (53%) |
  | ARC open/inc | 2.4% | 1.6 pts | 9/16 (56%) |
  | MemPro | 8.7% | 4.7 pp | 22/23 (96%) |
  | GEPA | 10.8% | 5.3 pp | 15/17 (88%) |

  - On LongMemEval: flip rates 2.5–5.7% (F1 loops) and 8.7% (MemPro), and
    **44–83%** of accepted steps within 2σ. ARC open/r0 is 4/9, below
    half.
  - On Omni-SimpleMem from its published start, 43 of 59 accepted steps
    are within 2σ (19 of 22 in closed/r0). The gains are +1.4 to +2.0
    pts (Table 16).
  - Re-evaluating MemPro's three roots turns 39 of 117 failures correct
    and 22 of 345 correct answers wrong: a flip rate of 13.2% at a net
    +3.7 pp. **The failure list moves much more than the score.**
- **Where the noise comes from (Tables 12, 15, 22).**
  - MemPro root, three repeats each. Rejudging fixed answers flips 0.43%
    (development) and 0.31% (held-out). Regenerating answers from fixed
    memory flips 7.47%. Rebuilding memory and answering flips 7.79%.
  - EvolveMem: re-extraction alone flips 17% of outcomes on 1,388
    questions, against 3.5% when the same memory is answered twice.
  - Temperature 0 does not help. Two temperature-0 evaluations flipped
    12 of 78 (15.4%). Five identical 9,000-character prompts to
    Qwen3-30B-A3B at temperature 0 gave five distinct outputs, with or
    without a seed.
- **Loop reruns: the direction reproduces, the size does not (Table 1b,
  Table 10, App. B.5).**
  - Every F1-selected loop gains in every rerun. The SD of a
    conversation's endpoint across reruns is 1.3–3.3 pts, against
    0.4–0.5 at the root.
  - Held-out gain mean (SD) over four reruns on LoCoMo: MemPro +3.8
    (2.0) pp, GEPA +0.2 (1.0) with a sign change, ARC open/r0 +0.9 (1.9),
    ARC open/inc +7.2 (4.9).
  - On LongMemEval, MemPro's held-out gain ranges from +4.0 to +12.8 pp
    across its four runs, and ARC open/inc ends two of four runs on its
    root.
  - Per split (Table 31), GEPA on LoCoMo gives +4.18, −0.72, −0.65 and
    −0.79 pp.
- **Most failures the loop reads are not memory defects (§3, Table 20).**
  - Attributable root failures: LoCoMo 40/117 (34%), Mem-Gallery 35/136
    (26%), LongMemEval 10/25 (40%).
  - LoCoMo: 31% replay-correct and 34% gold-unresolved. Of those 40
    gold-unresolved, at least one of four answer models answers 27 from
    the gold turns.
  - Judge choice: rejudging fixed MemPro held-out answers with
    GPT-4o-mini moves seed 2029's gain from +2.74 to −0.15 pp
    (Table 21).
  - Selection metric: a MemPro run selected by F1 gains +5.70 F1 points
    held-out but +0.29 pp judge accuracy. The judge-selected run on the
    same split gains +3.17 F1 and +5.56 pp.
- **Diagnoses miss the bottleneck (§4, App. E.4, F.1).**
  - 56 of EvolveMem's 67 proposals miss it. In 18 of 34 scored
    diagnoses, a retrieval explanation leads to an answer-stage edit.
  - ARC closed/r0 reads the root but edits an evolved incumbent in 47 of
    57 rounds. In 28 of them, this stale reading is where the diagnosis
    first goes wrong.
  - A constant "retrieval" claim would score as well as ARC's diagnoser
    on Omni-SimpleMem (0.63 and 1.00 against 0.57 and 0.82).
- **Alignment buys repairs, not fewer regressions (Table 2, Fig. 3).**
  - Aligned edits repair 34–41% of their parents' failures, misaligned
    edits 8–20%.
  - In EvolveMem and ARC closed/r0, 17 of 28 aligned edits raise the
    score beyond noise, against 1 of 42 misaligned. All 26 edits whose
    repairs and net change both exceed their own 2σ band are aligned.
  - Both groups break 4–6% of parent-correct questions.
  - 14 of 46 misaligned edits repair beyond noise but are offset by
    regressions.
- **Shared components (§4, App. F.1, Table 38).**
  - 59–84% of parent-correct questions receive a different retrieved
    context after an edit, and 427 of 499 regressions fall on those
    questions.
  - ARC open/inc's two answer-prompt edits leave every context intact
    and still lose 12.5% of correct questions.
  - An offline control composes child answers inside the diagnosed
    category with parent answers outside it. It keeps 31% / 26% / 27% of
    repairs, against 34% / 25% / 27% for random category gates of the
    same size. The paper: "an edit's affected query set has to be
    measured rather than inferred from its diagnosis".
- **Gains come from one early upgrade (§4, Table 26, App. E.2–E.3).**
  - All 17 score-raising aligned edits in EvolveMem and ARC closed/r0
    come before semantic retrieval is enabled.
  - Over seven rounds on a fixed 12-recipe menu, a proposer that takes
    the next item for the bottleneck stage reaches +12.3 pts, against
    +7.9 (upstream LLM) and +8.3 (random orders; individual orders end
    at +4.4 to +11.6). Its lead is all in round 1 (+10.5).
  - Under model substitution, stage agreement does not order the gains.
    How early the loop reaches the retrieval upgrade does.
- **Retention (Table 3, Tables 27–30).**
  - Repair volume falls from the early to the late half in **18 of 18**
    method × dataset settings. Late revisions break at least as many
    questions as they repair in **16 of 18**.
  - After subtracting no-edit flips (LoCoMo):
    - ARC closed/r0: adjusted repairs fall from 7.62 to 0.13 pp while
      regressions rise from 0.54 to 1.05. The late net is [−1.26, −0.54]
      pp (conversation bootstrap).
    - EvolveMem: repairs 3.97 → 1.88, regressions 1.34 → 2.30, late net
      [−1.82, +1.17].
  - MemPro on 308 development questions with three evaluations per
    version: 90–95% of single-pass flips are unconfirmed. In the last
    eight revisions, 4 repairs and 7 regressions of 232 flips are stable.
    Stable late repairs run at 0.16 pp per revision, against 0.15 pp for
    the unchanged root.
  - Newly repaired questions are wrong at the next step 28.9% of the time
    (MemPro) and 36.9% (GEPA), against 4.6% and 5.5% for controls. The
    authors note this is partly selection: without any edit, MemPro still
    loses 12/25 just-flipped questions.
  - Along MemPro's LoCoMo lineages, 28.9–41.1% of the 1,386 held-out
    questions change state at least once, for a net +42 to +77 questions
    (Table 32).
- **Interventions (Table 4, Tables 33–37).**

  | Arm | Runs | Stable targets | False repairs | Dev. | ΔHO (pp) |
  |---|---|---|---|---|---|
  | E0 (MemPro) | 4 | 69% | 52% | 86.69 | +3.79 (SD 2.00) |
  | E1 (+ ledger) | 3 | 90% | 64% | 85.50 | +2.60 |
  | E2 (+ stages) | 1 | 96% | 71% | 89.29 | +2.61 |
  | E1 + repair | 3 | — | — | 92.31 | +3.50 (SD 0.29) |
  | E2 + repair | 1 | — | — | 89.29 | +3.05 |

  - The ledger moves the agent's targets to stable failures, yet more
    than half of each child's newly correct questions were fragile or
    replay-correct in its parent.
  - Repair rounds cut stable regressions per revision from 2.5 to 1.4
    (E1 + repair) and from 3.0 to 2.7 (E2 + repair). E2 + repair's nine
    repair children were all rejected.
  - In Table 4, E1 + repair's held-out gain is **below** E0's. The
    differences of E1 and E1 + repair from E0 are not significant, "with
    95% intervals below +3 pp".
  - Matched controls (5 runs each): E0 +3.24 ± 1.40 pp, E0-2x +2.59 ±
    2.12, E1 + repair +4.76 ± 0.84 (Welch p = 0.08). **Evaluating twice
    and taking the mean helped neither gain nor spread.**
  - In E0–E2, a second evaluation of the selected version scores 3–6 pp
    below the first, and still 4.5–11.7 pp above the root. That is the
    selection bias of keeping the highest score.
  - Cost (Table 37): E0 used 132M agent tokens and 28.4 h wall-clock. E1
    + repair used 375M and 67.1 h, and E2 + repair 265M and 69.8 h. The
    arms are matched in rounds, not cost.
- **Development-set resolution (App. E.6, Table 23).**
  - On 154 questions, resampling the split gives 2σ = 6.3 pp, and five
    re-evaluations of the root give 5.8 pp. The root's own two ledger
    evaluations were 72.73% and 79.22%.
  - Accepted steps in rounds 6–10 move 1–2 questions (0.65–1.3 pp).
  - Scaling rule: N ≥ 4ρ/Δ². At MemPro's flip rates of 8.7–13.2%,
    resolving 0.65–1.3 pp steps with single evaluations would take
    roughly 2,000–12,500 questions.
  - On 308 questions with three evaluations per version, held-out
    accuracy rose 77.92 → 83.85%, but only 2 of 15 revisions exceeded
    the 2.54 pp band. Both added date anchoring for temporal questions,
    and the first one's five repairs all stay wrong under gold evidence.

## Critique / open questions

- **The rerun is real, at both levels, with one gap.**
  - Table 1a regenerates answers from a frozen version. It is not a
    re-scoring: re-scoring fixed answers is measured separately and flips
    only 0.43%.
  - Table 1b reruns the whole loop with new proposals and executions.
  - The gap: the four loop reruns share one extracted memory, and
    rebuilding memory alone flips 17% in EvolveMem. So Table 1b's spread
    is a lower bound on what an independent rerun gives. The authors
    say so.
  - The paper's headline "within noise" share is the σ measurement (one
    version re-evaluated). The τ measurement (loop reruns) appears only
    as Table 1b's SDs, over n = 4.
- **"At least half within noise" is a per-step band, not a verdict.**
  - The 2σ band comes from re-evaluating each loop's *selected* version
    and is applied to every accepted step.
  - On LongMemEval the share starts at 44%, so "at least half" holds on
    LoCoMo, not everywhere.
  - Inside-band gains "need not be spurious". The loops' gains do
    reproduce in direction on every rerun. The finding is about which
    individual steps can be credited, not that the loops fail.
- **The fix is weaker than the abstract reads.**
  - Held-out: E1 + repair's gain over unmodified MemPro is not
    significant in either comparison. In Table 4 it is below E0's.
  - The variance claim rests on 3 vs 4 runs (SD 0.29 vs 2.00). In the
    matched 5-run controls it is 0.84 vs 1.40.
  - Costs are unmatched: about 2.8× the agent tokens and 2.4× the wall
    clock. E0-2x matches evaluations, not repair sessions.
  - The repair arm behaved differently across arms: 5 of 7 repair
    children accepted in E1 + repair, 0 of 9 in E2 + repair. The authors
    say "the same repair design has different outcomes across arms and
    runs".
  - The ledger arms target stable failures but do not convert more of
    them. More than half of new repairs were still fragile parents.
  - What is clean: E0-2x shows that more evaluations alone, averaged,
    do not help. The gain, if any, comes from question-level pairing and
    repair, not from a lower-variance mean.
- **"Shared components cause regressions" is observational.**
  - 427 of 499 regressions fall on questions whose context changed. But
    context change also tracks edit size, and the category-gate control
    re-composes recorded answers rather than running a gate.
  - The answer-prompt case (12.5% lost with every context intact) is
    two edits.
  - The mechanism is plausible and fits [[concepts/skill-library-lifecycle]]'s
    shared-artifact framing. It is not isolated by an executed narrow-
    scope arm.
- **Outcome definitions make the F1 loops look stabler than they are.**
  Nonzero token F1 is lenient. Under the judge verdict the stage readings
  hold (Table 14), but the 2.4–3.2% flip rates are specific to F1 > 0.
- **The held-out splits are weak for LoCoMo and Mem-Gallery.**
  Development and held-out questions share conversation histories.
  EvolveMem and ARC are scored in sample, and their "held-out" is
  transfer across conversations. Only LongMemEval holds out histories,
  and there the aligned-edit ledger cannot be computed (about 8
  attributable failures per version).
- **Departures from released systems.**
  - MemPro uses a different evolving agent (kimi-k3), a different judge
    and temperature 0.3, not the paper's 0.7. Its released root already
    contains evolved components (78.50% held-out against the paper's
    72.35%).
  - EvolveMem uses Qwen3-max in place of GPT-4o and disables
    LoCoMo-specific answer flags.
  - The ARC loop runs on EvolveMem's pipeline, not its own discovery
    start.
  - Mostly Qwen-family models, with GPT-4o substitutions only in App. E.3.
- **The domain is conversational-memory QA.** ARC is an autonomous
  research loop, but here it tunes a memory pipeline. The transfer to
  ML-experiment loops (seeded training, continuous metrics) is our
  inference. The noise sources differ: generation and judge here, against
  training seeds and data order there.
- **Against the candidates-file entry (item 2).**
  - Correct:
    - the three assumptions and failure modes;
    - "re-evaluating an unchanged system changes its failed-question
      set";
    - edits aimed at the worst stage raise scores without reducing
      regressions, via shared components;
    - repairs decay toward the no-edit flip rate;
    - the three mechanisms.
  - Slightly over: "at least half" is LoCoMo's 50–96%. LongMemEval's
    range is 44–83%.
  - Missing: the whole-loop reruns (the τ evidence), the noise-source
    split (generation, not judge), the resolution arithmetic, and the
    E0-2x control. Also missing: the fix's held-out effect over
    unmodified MemPro is not significant, and its cost is unmatched.
  - The "second source for the single-run-margin caution" call holds
    (see Follow-up).

## Trust signals

- **Credibility:** 3. CAS Institute of Automation / UCAS with an
  Alibaba group. Unreviewed preprint; harness code and question-level
  records promised, not released.
  - For:
    - Interventions independent of the agent: replay, gold evidence,
      unchanged-version re-evaluation, whole-loop reruns.
    - Label reliability checked three ways: repeat probes, a second
      solver, 92 hand annotations.
    - Findings repeated across three benchmarks, a second model family,
      a query-image variant and the released Omni-SimpleMem.
    - Selection effects acknowledged where they bite (Table 28 new-repair
      loss, the selected version's second evaluation).
    - The authors state the fix's held-out non-significance in §6 and
      App. F.4, and give an E0-2x control that a less careful paper would
      have skipped.
  - Against:
    - Intervention arms at 1–5 runs on one 154-question split.
    - Unmatched cost.
    - Departures from every released system.
    - The shared-component mechanism is correlational.
    - Held-out splits share histories on two of three benchmarks.
    - No code yet.

## Follow-up

- **Relevance:** 4. It measures the keep-if-better step of an autonomous
  improvement loop (including ARC, a research loop), with both a
  rerun-unchanged control and whole-loop reruns. That is material new
  evidence for [[concepts/pass-at-k]] (σ vs τ),
  [[concepts/evolutionary-expansion]] (selection noise in one-incumbent
  loops), [[concepts/hce-evaluation]] (development-set resolution,
  winner's curse) and [[concepts/skill-library-lifecycle]]
  (shared-artifact regressions at admission). Not 5: the domain is
  memory QA with judge-scored outcomes, its remedy is not shown to help
  held-out, and it sharpens existing concepts rather than seeding one.
- **Single-run-margin caution: confirmed as a source**, and stronger
  than [[literature/papers/zhang2026what]] on the rerun question.
  [[literature/papers/dumitrescu2026simplicity]]'s "runs" were
  re-evaluations of one fixed prompt. Here both levels are measured:
  - *Fixed-version re-evaluation* regenerates answers. It is not a
    re-score of fixed outputs: rejudging fixed answers flips 0.43%,
    regenerating 7.47%.
  - *Evolution repetition* reruns the full loop four times from the same
    root, with new proposals and executions. Its result is direction
    reproduced, size not: GEPA's held-out gain changes sign, and MemPro's
    ranges from +4.0 to +12.8 pp on LongMemEval.
  - Caveats: the loop reruns share one extracted memory, so they
    understate τ. n = 4.
- **Possible future concept (held, one source): intervention-based
  failure triage.** Before a diagnoser reads a failure list, replay each
  failure and answer it from gold evidence. Here only 26–40% of root
  failures were attributable to the system, and the rest were chance
  flips or failures no system edit fixes. Wait for a second source.
- **Cheap checks once artifacts are released.**
  - Rerun Table 1b with memory rebuilt per rerun to get the full τ.
  - Run the category gate as an executed arm, not a composition.
  - Rerun E1 + repair against E0 at matched agent tokens.
- **Candidates** (cited, not yet in the graph):
  - Shawn 2026, PACE (anytime-valid acceptance for self-evolving
    systems); cited via [[literature/papers/hu2026winners]].
  - Lin et al. 2026, "Harness updating is not harness benefit" (arXiv
    2605.30621).
  - Zhang 2026, AgentDevel (release gating on repaired and broken cases).
  - Liu et al. 2026e, MemPro; Liu et al. 2026c, AutoResearchClaw.
  - Zhou et al. 2026, module-level decomposition of memory benchmarks.
