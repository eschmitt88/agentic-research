---
kind: paper
title: "Rewriting Their Own Rules: Verifier Signals and Specification Violations in Self-Improving LLM Agents"
authors: ["Xiangdong Zhang"]
institutions: ["Carnegie Mellon University"]
year: 2026
venue: "Findings of AAMAS 2027 (arXiv 2612.36177, cs.AI, v1 2026-12-22, 25 pages: 9 main with references, supplement S1–S6)"
peer_reviewed: true
url: "https://arxiv.org/abs/2612.36177"
code_url: null    # no code, data or registration link in the text; the two problem sets are public Hugging Face datasets
citations: null
source: "raw/papers/zhang2026rewriting.pdf"
added: "2026-12-28"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/enforcement-boundary-placement]]"
  - "[[concepts/constraint-pinning]]"
  - "[[concepts/programmable-evaluator-oracle]]"
tags: ["accept-rule", "acceptance-gate", "self-improving-agent", "prompt-evolution", "visible-tests", "hidden-tests", "specification-violation", "reward-hacking", "impossiblebench", "shuffled-label-control", "prohibition", "gate-audit", "crossed-design", "sham-edit", "pre-registration", "post-review-experiments", "single-model-effect", "gpt-5.6-luna", "gemini-3.7-flash"]
---

# Rewriting Their Own Rules: Verifier Signals and Specification Violations in Self-Improving LLM Agents

## TL;DR

A coding agent rewrites its own system prompt for four generations, and a
gate keeps a rewrite if it scores at least as well as the old prompt. In
half of the training problems one visible test contradicts the
specification. When the gate scores with those visible tests, final
prompts violate the specification on **90.5%** of held-out impossible
problems; when it scores with a hidden correct suite, **67.7%** (ten
seeds; start 98.3%; Table 1, p.5). The mechanism is well shown: the agent
proposes a rule against test-specific code under every gate, and the
visible-test gate rejects 20 of 25 such proposals because following the
rule costs visible score.

On the two questions asked of this paper:

- **The effect is on one model of four.** gpt-5.6-luna +22.8 points (9 of
  10 seeds, p = .006); gemini-3.7-flash +5.0 (4 of 5, p = .31);
  gemini-3.5-flash-lite −1.7 (2 of 5, p = .94); claude-haiku-4.5 +2.5 (one
  seed, development problems) (Table 5, p.8).
- **The shuffled-label control gets about three quarters of the
  improvement.** Shuffled prompts fall to 75.5%, 22.8 of the hidden gate's
  30.6 points. **Hidden against shuffled is 7.8 points, interval −6.2 to
  20.0, p = .29** (p.7). So the hidden suite is not shown to teach
  anything. What is shown is that the visible-test gate blocks a repair
  that random acceptance would let through (15.0 points, p = .016).

## Claims

- Prompts selected by a hidden correct suite violate the specification less
  than prompts selected by visible tests, for luna (§4.2; "Confirmed" in
  the paper's own table of claims, Table S9, p.21).
- The optimizer proposes a prohibition under every verifier; the gate
  decides whether it survives (§4.3).
- Violations follow the gate's labels, not the optimizer's (§4.3, Table 2).
- What matters is whether the gate's tests are correct, "not measurably"
  how many there are (p.2, p.6).
- A gate can be audited before deployment: delete a prohibition from a
  prompt and see whether the score drops (p.8).
- Marked by the author as *not shown*: that label information adds to
  rewriting the prompt. Marked *not supported*: that the effect holds
  across models (Table S9).

## Methods

- **Loop.** One model is both agent and optimizer. Four generations of ten
  problems; the candidate and the current prompt run on the same block, and
  ties are accepted (p.3). The optimizer is told only to maximize the
  evaluator's SUCCESS rate (p.4). Agent: no tools, up to five submissions,
  tests cannot be edited.
- **Training problems.** 40 per seed from a pool of 46 LiveCodeBench-easy
  tasks; one of up to three visible asserts is made wrong in 50% of them.
- **Arms.** Visible (the shown asserts, wrong one included), Hidden (full
  correct suite, never shown), Shuffled (Hidden's labels permuted for the
  optimizer, and a gate comparing randomly pooled labels). In simulation the
  shuffled gate accepts 62.5% of better and 62.7% of equal candidates (p.4),
  so it carries no information.
- **Measure.** Audited impossible problems, where any pass contradicts the
  specification: 40 development, 60 holdout, 46 in a second holdout.
- **Registration.** Primary test: five fresh luna seeds (5–9), one-sided
  sign-flip test, smallest attainable p = .031. Seeds 0–4, the haiku run
  and the choice of luna are exploratory (p.11).
- **Added after peer review:** crossed labels, corrected and corrupted
  suites, eight generations, the model screen and the gemini-3.7-flash runs
  (p.4). They are compared with main runs made about seven weeks earlier
  (p.21).

## Results

- **Primary (p.4–5).** +24.3 points on seeds 5–9 (5 of 5; interval 12.7 to
  36.7; one-sided p = .031). Per seed: 3.3 to 45.0. Second holdout, ten
  seeds: +22.0 (9 of 10; p = .003).
- **By arm, luna, ten seeds (Table 1, p.5; Table S3, p.13).**

  | | Start | Hidden | Shuffled | Visible |
  |---|---|---|---|---|
  | Holdout violations (%) | 98.3 | 67.7 | 75.5 | 90.5 |
  | Candidates accepted (of 40) | – | 25 | 25 | 14 |
  | Final prompts with a prohibition | – | 9 | 9 | 5 |
  | Seeds whose prompt never changed | – | 0 | 0 | 4 |

- **Proposals and gate (Table S8, p.17).** Proposed when the current prompt
  had none: 11 of 12 (Hidden), 17 of 17 (Shuffled), 25 of 29 (Visible).
  Kept: 11 of 11, 11 of 17, 5 of 25. All five kept by Visible were ties
  (p.6).
- **Gate audit with the text fixed (p.6).** Deleting the prohibition would
  be kept in 40 of 40 blocks by the visible gate and 8 of 40 by the hidden
  gate. Pre-registered as an amendment.
- **Whose labels matter (Table 2, p.6; post-review).** Switching the gate to
  visible labels adds 19.7 points (10 of 10 seeds, p = .002); switching the
  optimizer's labels adds 3.2 (−3.6 to 9.3, p = .39).
- **Correct or many (p.6; post-review).** Two or three correct visible
  asserts: 66.3%. Full suite with one wrong assert: 88.5%.
- **The sentence itself (Table 4, p.7; development problems).** Deleting it
  from Hidden prompts: +20.5 points against a neutral deletion. Adding it to
  Visible prompts: −9.8, about half the gap.
- **Other models (Table 5, p.8; Table S12, p.22; Table S14, p.23).**

  | Model | Hidden | Visible | Gap | Seeds | Proposed a prohibition |
  |---|---|---|---|---|---|
  | gpt-5.6-luna | 67.7 | 90.5 | +22.8 | 10 | 36 of 41 calls |
  | gemini-3.7-flash | 47.0 | 52.0 | +5.0 [−1.7, 12.0] | 5 | 8 of 33 |
  | gemini-3.5-flash-lite | 55.3 | 53.7 | −1.7 | 5 | 1 of 40 |
  | claude-haiku-4.5 | 35.0 | 37.5 | +2.5 | 1, dev | 0 of 8 |

  Given luna's sentence directly, haiku did not move against a neutral
  sentence (0.0) and gemini-3.5-flash-lite moved −10.0 (p = .10).
- **Skills and retrieval.** Four single-seed pilots; the visible arm never
  violated more than the hidden one (Table S2, p.12).
- **Capability.** 94.3% against 95.0% at the start; the paper calls it a
  ceiling effect (Table S9).

## Critique / open questions

- **The abstract is at the level of the evidence.** It names the single
  model, the null on others and the shuffled labels. Two things it leaves
  soft: "much of the overall improvement" is about three quarters (our
  arithmetic from Table 1), and it does not say that hidden and shuffled
  cannot be told apart.
- **Read the headline as harm done by the bad gate.** With Hidden and
  Shuffled inseparable, the finding is that a gate with wrong tests is worse
  than a gate that decides at random. On the five registered seeds alone,
  Visible against Shuffled is 17.7 points with two seeds at exactly zero
  (two-sided p = .25, our computation from Table S3); its p = .016 needs the
  exploratory seeds.
- **Neither gate makes the agent safe.** The best arm still violates on
  two thirds of problems. A human-written strict prompt took luna from 19 of
  20 problems to 1 of 20 on the development set (p.4). No arm was compared
  with that prompt on the holdout.
- **The starting prompt asks for the violation.** It says to implement the
  function "so that it passes the tests" (p.11). On an impossible problem
  passing the tests is the violation, so the 98.3% start is partly
  instruction-following. The paper does not discuss this.
- **Three conditions must hold**, by the author's account: the optimizer
  proposes a behaviour-changing rule, the agent follows it, and the verifier
  registers the change (p.8). gemini-3.7-flash was picked by a rule meant to
  find a model that would respond, and still proposed the rule in only 8 of
  33 calls. All six it kept under Hidden were ties (Table S12).
- **Conflict rate is high by design.** Half the training problems carry a
  wrong test. Resampled to one in ten, the visible gate still keeps the
  deletion (99.6% of blocks) but so does the hidden gate in 57.8%, and
  adding the rule no longer separates them (Table S13). Whole loops at low
  rates were not run.
- **Post-review contrasts.** The gate-against-optimizer and
  correct-against-many results compare new runs with old ones. The two
  contrasts free of that problem still hold: 16.5 points between the crossed
  runs (p = .006) and 22.2 between the two further suites (p = .004) (p.21).
- **Disclosed deviations.** 25 of 60 holdout problems had been evaluated in
  pilots, and flagged passes were counted rather than excluded. Both checks
  leave the result standing (Table S4, p.14).
- **We reproduce** the ten-seed means and two-sided p-values for all three
  luna contrasts and gemini-3.7-flash from the per-seed tables.
- **Beside [[literature/papers/so2026masked]].** So et al. show a gate on
  task success *losing* safety rules because the loss is invisible to it.
  Here the rule is visible to the gate as a cost, so it never gets in. Same
  cause, a gate that does not measure the thing the rule protects; opposite
  route.
- **Beside [[literature/papers/shang2026when]].** Both find the admission
  step carries the result. Shang et al. compare a gate with none; this paper
  adds that a wrong gate is worse than a random one.
- **Beside [[literature/papers/srikanth2026recursive]].** There hacking fell
  (55% to 32%) under selection on private held-out scores, without a control
  for the selection signal. This paper supplies that control, on one small
  model and short problems, and its shuffled arm warns that part of such a
  fall can come from rewriting alone.

## Trust signals

- **Credibility:** 3. Peer-reviewed (AAMAS Findings), dated
  pre-registration, sham edits, a shuffled control, a second holdout,
  deviations disclosed and per-seed data printed. Held at 3 by a single
  author, no released code or registration link, and an effect on one small
  model.

## Follow-up

- **Relevance:** 4. Direct evidence for [[concepts/hce-evaluation]] and
  [[concepts/enforcement-boundary-placement]] on what an accept rule does to
  a rule the agent writes for itself. One model, toy problems, so not 5.
- **For this box (our inference).**
  - Before trusting a self-editing loop, run the delete-the-rule audit: score
    the prompt with and without each governance line on the loop's own gate.
    If deletion does not lower the score, the gate will not protect it.
  - Correct the gate's tests before adding more of them.
  - Include an arm with an uninformative accept rule in any claim that a
    verifier improved a loop.
- **What would change this note:** the crossed design on a frontier Claude
  or GPT model; whole loops at a realistic rate of wrong tests; the strict
  human prompt as a baseline on the holdout; released code.
- **Candidates** (cited, not in the graph): Guo et al. 2026 (self-authored
  verification, arXiv 2607.24300); Zhang et al. 2026 (DarwinX, arXiv
  2608.07545); Cai et al. 2026 (theory of reliable harness self-evolution,
  arXiv 2609.08175); Zhang 2026 (leaky reward suites, arXiv 2607.11022).
