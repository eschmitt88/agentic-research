---
kind: paper
title: "Illusion of Progress: How a Single Bit of Feedback Can Overfit a Fixed Benchmark"
authors: ["Mateusz Gniewkowski", "Tomasz Walkowiak", "Paweł Walkowiak", "Marek Klonowski"]
institutions: []    # the PDF's author block lists names only; no affiliation, email or acknowledgement anywhere in the 31 pages
year: 2026
venue: "arXiv 2612.18423 (cs.AI), v1 2026-12-11, preprint (18-page main text, 31 pages with appendices A–B)"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.18423"
code_url: null    # "We will make the experiment code, run configurations, and result files publicly available upon approval." No URL in the PDF.
citations: null
source: "raw/papers/gniewkowski2026illusion.pdf"
added: "2026-12-14"
relevance: 4
credibility: 2
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/information-firewall]]"
tags: ["adaptive-overfitting", "selection-noise", "winners-curse", "keep-if-better", "holdout-reuse", "one-bit-feedback", "random-labels", "no-signal-control", "non-adaptive-candidate-list", "ladder-mechanism", "validation-set-size", "public-private-gap", "fresh-validation-batches", "rotating-validation", "synthetic-validation-data", "llm-generated-labels", "code-writing-agent", "qwen3.8-27b", "banking77", "small-n"]
---

# Illusion of Progress: How a Single Bit of Feedback Can Overfit a Fixed Benchmark

## TL;DR

A benchmark that decides which model is kept is a validation set, even if
the developer only learns "better or not". The paper tracks benchmark
accuracy against independent test accuracy, round by round, in
keep-if-better searches that try **one candidate per round**. Proposers
are random edits, a list fixed in advance, or Qwen3.8-27B writing
classifier code. The selection sets are tiny: 12 examples in the
BANKING77 runs, 32 in the random-label headline, 48 in the agent runs,
and never more than 256.

Four results matter for this graph:

1. **On random labels with n = 32, benchmark accuracy goes 48.93% →
   57.13% in 8 rounds, 60.35% in 32 and 64.26% in 256.** Test stays at
   chance. At n = 128 the gap added by reuse is 8.26 points, against
   14.02 at n = 32.
2. **The gap falls quickly with n.** After 64 rounds it is 10.54 points
   at n = 16 and 2.08 at n = 256 with a fixed-size train set (App. A.4).
   In our arithmetic it is close to one standard error of a single
   accuracy at every size tested.
3. **The candidates need not adapt to the scores.** On BANKING77 a list
   fixed before scoring inflates as much as edits to the current winner
   (+6.58 vs +6.44 points; difference −0.14, 95% CI [−1.49, 1.21]).
4. **Honest scores did not mean better models for the agent.** Fresh
   synthetic batches cut the agent's synthetic gap by 2.17–4.24 points on
   all five tasks. All five intervals for real test accuracy include zero.

## Claims

- If B selects, the kept model's score is the running maximum over every
  candidate tried, s_k = max{s_{k−1}, Acc(c_k, B)}. One bit per round is
  enough to carry test information into the choice (§3.4).
- For a list fixed independently of the sample, E[max p̂] ≥ max p, so the
  winner's score is biased upward without any adaptivity (§3.4).
- "How much adapting the submissions adds to this effect remains
  uncertain" (§4.2).
- A stricter acceptance rule limits inflation "but can keep a search at
  its starting point" (§7).
- Rotating through a finite pool lowers the gap on the first batch, but
  "the search can still adapt to the pool as a whole" (§1, §6.2).
- With an independent sampler from the target distribution, each new batch
  is an unbiased test of a model chosen on earlier batches, "even after an
  adaptive search" (§6).

## Methods

- **Loop (§3).** Each round proposes one change, scores the current model
  and the candidate on the same validation examples, and keeps the
  candidate only if strictly better. Test set A is scored after the loop.
  **The number of candidates per round is never varied.**
- **Gap.** Benchmark (or validation) accuracy minus accuracy on A,
  averaged over runs. "Gap added by reuse" subtracts the gap of a search
  that drew a new batch each round, with both scored on the same B.
- **Transformer simulator (App. A.1).** Eight tokens, binary label from a
  majority rule with 10% flips, or a fair coin. Edits: width, depth,
  learning rate, dropout, seed. 50 optimizer steps (200 in one setting).
  4,096 test examples. A repeated configuration reuses its trained model.
- **BANKING77 (App. A.2).** Six intents, TF–IDF and logistic regression,
  144 training examples, **12 validation examples**, 32 rounds, 128 paired
  runs, one shared 240-example test set. Fresh batches use 384 labels.
- **Ladder arm (§5).** Blum & Hardt's paired rule: accept if the gain
  exceeds one SE of the paired changes. On 12 examples this amounts to two
  net corrections.
- **Agent, public scores (§4.4, App. A.5).** Qwen3.8-27B writes a
  scikit-learn-style pipeline expression for 16 rounds on five text tasks,
  32 paired runs each, 144 train / 48 validation / 48 public test
  examples. Both arms see exact validation scores; one also sees exact
  public test scores. The agent picks the final model. Duplicate or broken
  proposals get up to four retries.
- **Fresh batches (§6.3–6.4, App. B.3–B.4).** Text examples are generated
  by Qwen2.5-3B-Instruct, tabular ones by SMOTE-style interpolation.
  Random proposals run at n = 4–12 per batch. In the agent version a
  48-example **synthetic** batch is an *extra* score beside a real
  validation set that stays fixed in both arms.
- **Statistics.** Pointwise paired 95% t-intervals across runs. No
  multiplicity correction and no preregistration.

## Results

- **Rounds (Fig. 2; random labels, n = 32, 64 runs).** Of the 15.3-point
  rise over 256 rounds, 53% arrives by round 8 and 74% by round 32 (our
  arithmetic). Growth then continues slowly. The fresh-batch search ends at
  50.24% on B and 49.85% on test.
- **Size, 256 rounds (Table 1).** Train size and validation size change
  together.

  | n (train = val) | Random labels, gap added | Structured labels, gap added |
  |---|---|---|
  | 32 | 14.02 [12.01, 16.02] | 10.21 [8.54, 11.87] |
  | 128 | 8.26 [7.30, 9.23] | 4.12 [3.46, 4.78] |

- **Size, 64 rounds (Table 13, 48 runs, structured labels, 50 steps).**
  The last two columns are our arithmetic. SE is √(p(1−p)/n) at test
  accuracy p.

  | n (train = val) | On B / test, reused | Gap | Gap with fresh batches | Reused gap in SEs |
  |---|---|---|---|---|
  | 32 | 81.12 / 73.05 | 8.07 | 0.52 | 1.03 |
  | 64 | 82.19 / 76.16 | 6.03 | 0.17 | 1.13 |
  | 128 | 81.95 / 78.05 | 3.90 | −0.26 | 1.07 |
  | 256 | 82.04 / 79.75 | 2.29 | −0.23 | 0.91 |

  **The share of direct-fit gain does not shrink with n** (32.7%, 26.7%,
  32.2%, 38.3%), because fitting B directly also gains less as n grows.
- **Size with the train set held at 1,024 (App. A.4, 96 runs).** The gap
  goes from 10.54 (n = 16) to 2.08 (n = 256). This is the clean size
  contrast; only the endpoints and n = 32 are reported. At n = 32: fixed
  7.41, rotating over four batches 3.16, fresh 1.78 (Table 14).
- **Reuse vs fresh on the real test set.** No difference in the simulator:
  +0.08 [−0.83, 0.99] (§4.3). On BANKING77 with a preset list, reuse costs
  0.66 points [0.30, 1.01].
- **Preset list vs adaptive edits (Tables 2, 12).** Equal inflation (TL;DR
  item 3). The preset list tried 20.45 distinct configurations and the
  adaptive search 9.69.
- **Public score shown to the agent (Table 4).** Differences between arms,
  16 rounds:

  | Task | Public | Private | Gap |
  |---|---|---|---|
  | BANKING77 | +3.91 | −0.47 [−1.36, 0.43] | +4.38 [2.79, 5.96] |
  | AG News | +4.17 | **+1.57 [0.71, 2.43]** | +2.60 [0.60, 4.59] |
  | SST-2 | +7.36 | −0.17 [−1.48, 1.13] | +7.53 [5.17, 9.89] |
  | TweetEval Emotion | +7.62 | −0.89 [−2.14, 0.35] | +8.51 [5.90, 11.12] |
  | CLINC150 Travel | +1.76 | **+1.84 [0.63, 3.05]** | −0.08 [−1.06, 0.90] |

  Most of the widening is there by round 4–8 (Fig. 4). With
  Qwen2.5-3B-Instruct the gap intervals include zero on both tasks tried
  (Table 15, 24 rounds).
- **Ladder at n = 12 (Table 5, 128 runs, adaptive).** Gap −4.37 points
  [3.40, 5.33 in size], test −0.06 [−0.32, 0.19]. Ladder never left the
  starting model in **106 of 128 runs**, against 48 under exact scores. In
  40 runs the start already had 11 or 12 right, so two net corrections
  were impossible. Fresh real batches beat Ladder on test by 0.84 [0.46,
  1.22], using 32 times the labels.
- **Frozen B vs a separate V, both n = 64 (Table 6).** Selecting on B
  raises B's own score by 5.27 [4.09, 6.46]; test changes −0.23 [−1.08,
  0.62]. Selecting on the *training* set costs 4.28 on test.
- **Finite pool of 128 (Table 7).** Resampling 32 per round adds 1.62
  [0.66, 2.57] to the whole-pool gap over reusing one batch. At 256 and
  512 examples the changes are smaller and their intervals include zero.
- **Fresh synthetic vs fixed synthetic, random proposals (Table 8).** The
  synthetic gap falls on all seven tasks. Real test rises on BANKING77
  (+0.76), AG News (+1.49) and TweetEval (+1.15); the other four intervals
  include zero.
- **Same, with the agent (Table 9).** The synthetic gap falls on all five
  tasks, mostly because the first batch scores lower. Independent
  *synthetic* test accuracy also falls on BANKING77 (−1.93) and CLINC150
  (−2.55). Real test: −0.48 to +0.36, all intervals include zero.
- **Generated labels (§6.7).** Both of two annotators matched the prompted
  intent on 98 of 120 messages; neither did on nine.
- **Fixed-menu agent pilot (App. B.9).** Qwen2.5-3B tries 2.56–4.22
  distinct configurations in 32 rounds, random proposals about 10.3. Its
  first-batch score rises 4.43 and 7.29 points less. Inflation follows
  *distinct candidates tried*, not rounds.

## Critique / open questions

- **Does it matter at ordinary validation sizes? Not at these magnitudes,
  and the paper does not test it.**
  - Nothing is measured above n = 256, where 64 rounds give about 2
    points. Related work says the benchmarks have "12 to 128 examples";
    Table 13 and App. A.4 go to 256.
  - The measured gaps shrink as about n^−0.6 and sit near one SE of a
    single accuracy (0.9–1.15 SE in the 64-round structured runs). The
    range widens outside them: about 0.6 SE on BANKING77, 1.6–1.9 SE on
    random labels at 256 rounds.
  - Carrying that forward (our extrapolation, binary accuracy near 80%,
    tens of rounds of random edits): roughly 0.6–0.9 points at n = 2,000
    and 0.25–0.4 at n = 10,000. That is negligible against a 5-point gain
    and decisive against a 0.5-point one.
  - An agent that uses exact scores may do worse than random edits.
    [[literature/papers/yao2026explicit]]'s permuted-label run reported a
    0.0163 false gain on a much larger split. So this is a floor for
    planning, not a bound.
- **The headline "single bit" is an argument about the update rule, not a
  contrast.** No arm varies how many bits are released. The proposers in
  the one-bit runs are random edits that ignore the score, and the Qwen
  agent sees exact scores. §5.2 concedes that testing disclosure needs a
  proposer that uses the released scores. It does not contradict
  [[literature/papers/bertran2026fits]], where one-bit *Ladder* feedback
  matched scalar feedback on holdout: what inflates the score is the
  maximum over candidates at small n.
- **Rounds are a poor unit.** In our simulation of independent coin-flip
  classifiers at n = 32, 57.13% is the expected best of about 3, 60.35% of
  about 5 and 64.26% of about 12. So 256 rounds of one-knob edits with
  cached repeats behaved like a dozen independent tries. A proposer with
  more varied candidates would inflate faster per round.
- **The preset-vs-adaptive null is confounded by the candidate count.**
  The adaptive arm reached the same inflation with half the distinct
  configurations. The paper says the contribution of adaptivity "remains
  uncertain", which is the right reading. The solid half is that
  adaptivity is not *needed*.
- **Signed BANKING77 gaps carry an offset.** The starting model already
  reads −3.40 (81.51 on B, 84.91 on test), over 3 SE from zero across 128
  runs by our arithmetic. So Ladder's "−0.22" gap is not zero
  overfitting; it is +3.2 from the start, against +7.6 for exact scores.
  Read the paired contrasts, not the levels.
- **At n = 12 the dominant error is sampling, not selection.** The mean
  *absolute* gap is 8.90 before any search and 8.68 after 32 exact-score
  rounds (Table 5).
- **"Little change on the independent test" in Table 6 is true by
  construction.** B and V are exchangeable 64-example draws, so selecting
  on either gives the same expected test accuracy. The informative number
  is the 5.27 on B.
- **The public-score arm also has twice the selection data.** Seeing 48
  public plus 48 validation examples raised private accuracy on two of
  five tasks. Absolute gaps per arm are never given, so the validation-only
  agent's own inflation is not reported.
- **The agent fresh-batch arm is a weak test of refreshing validation.**
  Only an auxiliary synthetic score is refreshed; the real validation set
  stays fixed and visible in both arms. The generated labels are imperfect.
  The null is about refreshing a proxy, not about fresh real data.
- **External validity.** TF–IDF pipelines, toy transformers and decision
  trees. No seed-noise arm. Intervals describe variation over runs *given*
  one shared test set per task (the paper says so) and are uncorrected
  across many contrasts.
- **Against the digest entry (item 3).**
  - Summary: at. Every number is right. It omits the set sizes (32 and
    48), that the fresh batches are LLM-generated proxies, that random
    proposals did gain on three of seven tasks, and that the public score
    raised private accuracy on two of five.
  - Why: slightly overstated. "Quantifies leakage through the accept
    decision alone" holds for the random-edit runs, not the agent, and
    only at n = 12–256. "Limits the remedy" rests on the synthetic
    auxiliary batch; fresh *real* batches improved BANKING77 test slightly.

## Trust signals

- **Credibility:** 2. Unreviewed preprint with no stated affiliations and
  no code yet (promised "upon approval").
  - For: a random-label control with a known answer; paired designs with
    32–128 runs; large simulator test sets; null results in the abstract;
    internal numbers that check out (we recomputed Tables 2, 3, 5 and 12).
  - Against: no correction across many pointwise intervals; one shared
    240-example test set behind the BANKING77 claims; small models and
    tasks; the size sweep in App. A.4 reports only three sizes.
  - Not 3 because neither the group nor the artifacts can be checked yet.

## Follow-up

- **Relevance:** 4. Material new evidence for [[concepts/hce-evaluation]],
  not its anchor. [[literature/papers/hu2026winners]] already has the
  preregistered size effect (13–20 points at n = 16, 1–5 at n = 256), and
  [[literature/papers/yao2026explicit]] the permuted-label arm and the
  Ladder rule with an agent.
- **What it adds beyond those notes:**
  - the round-by-round curve on null data (half the inflation in 8 rounds);
  - a preset, non-adaptive list inflates as much as adaptive edits;
  - the gap measured in four sizes, which gives a usable unit (about one
    SE of the score);
  - an agent that *already has* a validation set still overfits a second
    displayed score;
  - the paired Ladder rule freezes the search at n = 12, the small-n end of
    yao2026explicit's "costs nothing at n ≥ 2,000";
  - fresh batches with random proposals did not lower real test accuracy
    detectably on any task, which weakens hu2026winners' one-setting,
    three-seed warning against re-drawing.
- **Check when the code appears:** absolute gaps for the validation-only
  agent arm, and the missing sizes in App. A.4.
- **Candidates** (cited, not in the graph):
  - Fregonara, Viering, van Gemert 2026, "On hyperparameter tuning on the
    test set" (arXiv 2610.05902), cited as finding that test-set tuning
    often inflates accuracy by less than run-to-run variation.
  - Roelofs et al. 2019, "A meta-analysis of overfitting in machine
    learning" (NeurIPS), cited as finding little substantial overfitting in
    over a hundred Kaggle competitions.
  - Cawley & Talbot 2010, "On over-fitting in model selection" (JMLR).
