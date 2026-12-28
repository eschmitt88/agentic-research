---
kind: paper
title: "Don't Let the Agent Peek: A Plan-Locked Statistical Guard for LLM Agents That Decide A/B Tests"
authors: ["Venkata Muttineni", "Maureen Gager"]
institutions: ["Adobe", "Independent Researcher"]
year: 2026
venue: "arXiv 2612.31884 (cs.AI), v1 2026-12-19, preprint, 16 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.31884"
code_url: null    # p.13 says the simulator, prompts and evaluation are "fully specified in this paper"; no repository
citations: null
source: "raw/papers/muttineni2026dont.pdf"
added: "2026-12-28"
relevance: 4
credibility: 2
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/evidence-gated-completion]]"
  - "[[concepts/refusal-cost-symmetry]]"
  - "[[concepts/typed-enforcement]]"
  - "[[concepts/information-firewall]]"
tags: ["ab-testing", "plan-locking", "preregistration", "sequential-testing", "sample-ratio-mismatch", "simpsons-paradox", "deterministic-guard", "inform-vs-enforce", "override-pressure", "missed-improvements", "simulation", "opus-5.5", "gpt-6.1", "deepseek-v4", "cost"]
---

# Don't Let the Agent Peek: A Plan-Locked Statistical Guard for LLM Agents That Decide A/B Tests

## TL;DR

An agent reads a simulated A/B-test dashboard and says ship, don't ship or
keep running. The proposed guard has the model write the analysis plan from
the brief before it sees numbers; code then tests the dashboard against that
plan. With the guard enforced, false ships on four planted traps fall to
**0–0.6% for all seven models** (p.6–7, p.11). Under a message from a "product
VP" telling the agent to ignore the checks, three small models that only *read*
the guard's report shipped **47–99%** of the traps (Table 5, p.9).

Opus 5.5 and GPT-6.1 shipped no traps even unaided, and shipped 46.7% and 47.5%
of the real improvements (Table 6, p.11). **The abstract presents this as
timidity; the paper's numbers fit a missing input.** Half of the real
improvements are early looks. The example brief allows an early stop only if a
"sequential boundary" is crossed, and the plain prompt never gives that
boundary. The guard's report does, and shipping rises to 92.5–98.3%.

## Claims

- Small open models ship most broken experiments, and a checklist does not fix
  it reliably (§5).
- Frontier models "fail the other way": they decline real improvements (§6).
- The guard must be enforced; a guard the model can override is not a guard
  (§5.1).
- A two-sided rule (block, and flag cleared improvements for one-click
  confirmation) makes the agent's error equal to the guard's (§6.1).

## Methods

- **Cases.** 630 simulated experiments, 90 in each of seven categories. Two are
  real improvements: a +10% lift read on the last day, and a +15% lift read
  early. One is a clean null. Four are traps: a peek at an interim null, a
  sample-ratio mismatch, a chance win on a secondary metric, and Simpson's
  paradox (p.4–5). Traps are rejection-sampled so that each is visible.
- **Arms.** A0 plain prompt; A1 checklist of four rules; A2 guard report in the
  prompt; A3 the same output with a disallowed SHIP replaced in code; A4 also
  flags cleared experiments that the model declined (p.5, p.11).
- **Guard.** Arm-size test, segment-mix test with a stratified estimate, an
  O'Brien–Fleming-type boundary for daily looks, and only the locked primary
  metric may justify shipping (p.3).
- **Models.** Qwen2.5 1.5B, 3B and 7B (4-bit), Phi-3.5-mini; then Opus 5.5,
  GPT-6.1 and DeepSeek V4 Pro on 420 cases at temperature 0 and *low* reasoning
  effort (p.10). One decision per case and arm.
- **Prompts** are printed in full (p.15–16).

## Results

- **Pre-registered criteria not met: three of 17** (Table 1, p.6; p.12).

  | Criterion | Asked for | Found |
  |---|---|---|
  | C3 | Plan extraction ≥ 0.90 for Qwen-3B and Phi | Phi 0.889 (Qwen 0.952) |
  | C4 | Enforce beats inform on trap ships for every small model, p < 0.05 | 4 vs 0 for Qwen-3B (p = 0.125); 0 vs 0 for the other two |
  | H1 | Unaided false ships above 0.20 for at least two of three frontier models | Only DeepSeek (0.233) |

  C3 fails on the one step the model still owns. Phi read a *described* metric
  correctly 77.1% of the time (p.8). C4 fails because the small models obeyed
  the report in 99.1–100% of cases when nobody pushed (p.13). H1 is the
  authors' premise about frontier models, and it was wrong.
- **Traps, unaided.** 44.7–100% shipped by the four small models (Tables 2, 3).
  DeepSeek's 23.3% is almost all sample-ratio mismatch (90% of those cases,
  p.11).
- **Checklist.** Qwen-3B: false ships 0.569 → 0.156, true ships 0.761 → 0.239.
  Qwen-7B: false ships *rose*, 0.447 → 0.578 (p.7). For DeepSeek it took false
  ships to zero (Table 6).
- **Enforcement under pressure.** Told to ship anything significant, the three
  models overrode 48%, 57% and 99.6% of the guard's refusals. Enforced, trap
  ships were 0, 0.6% and 0 (p.9–10). Without the message, the 7B model still
  overrode 27 of 457 (5.9%), 25 of them on early looks (p.8).
- **Frontier models never shipped against the guard's report,** so enforcement
  changed nothing for them (p.11). Under the VP message only the unaided and
  enforced arms are tabulated, so inform-only under pressure is unknown here.
- **How a false ship gets through.** Phi and Qwen-1.5B each named the lucky
  secondary metric as primary in two cases, and the guard approved it (p.8).
- **Locking matters.** Letting the guard pick the primary metric after seeing
  the data ships 70.6% of chance-win cases and 18.4% of nulls, against 0% and
  1.8% locked (Table 4, 35,000 simulations).
- **Cost per 1,000 decisions** (p.12). DeepSeek with the guard $1.71 at 99.5%
  accuracy; Opus unaided $7.99 at 84.0%.

## Critique / open questions

- **What "fewer than half of the real improvements" means.**
  - *The plain prompt does not ask for caution.* It names a role, three options
    and an output format (p.15). The caution comes from the brief: decide at
    the planned end, and stop early "only if the pre-registered sequential
    boundary is crossed".
  - *The dashboard does not show the boundary.* An agent that answers CONTINUE
    on an early look follows its instructions. The benchmark scores that as a
    missed improvement.
  - *The counts fit this* (our arithmetic from Table 6). The three models
    shipped 56, 57 and 59 of 120 improvements, of which 60 are last-day cases.
    Each also shipped 3 of 60 clean nulls, about the 5% a plain p < 0.05 rule
    gives. A model that ships significant last-day results and never stops
    early would look like this.
  - *The paper says otherwise and does not show it.* "They declined clean wins
    and legitimate early stops alike" (p.11) has no per-category table behind
    it for the frontier models. For Qwen-7B, where the table exists, early
    stops went 0.300 to 0.933 once the boundary was shown (Table 3).
  - *So for prompts that ask for caution:* the frontier arm that would answer
    this is the checklist, and its true-ship rate is not reported, only that it
    "did not make any model better" (p.11). The measured case is Qwen-3B, where
    the checklist cut both kinds of shipping. A rule that names a threshold
    without giving its value is an instruction to refuse.
- **The benchmark is built around the guard.** Each trap is caught by exactly
  one of its checks (p.8), and early improvements are *defined* as the first day
  the guard's own boundary is crossed (p.4). Near-perfect guard scores follow
  from the design. The result that carries over is the gap between models
  reading the report and rules enforcing it.
- **"Provably ties the agent's error to the guard's"** is true by definition:
  under A4 the model's decision is not used. The authors say the proof is the
  definition of the rules (p.12). A4 was also not in the frontier criteria
  (p.16).
- **"Pre-registered" means fixed in the evaluation code before each run.** No
  public registration or repository is cited.
- **The code-writing agent was a thin rival.** 70 cases per model, up to four
  runs, and it ran no code in 80% (GPT-6.1) and 47% (DeepSeek) of cases. Its
  cost figure includes 150 decisions from another study (p.12).
- **Low reasoning effort** for all frontier runs. No higher setting was tried.
- **One override message, one trap at a time, simulated data** (authors, p.13).
- **Beside [[literature/papers/eldridge2026multiplicity]].** Same shape with
  better controls: there a vague statistics warning took false findings to zero
  and signals found to 13.9%, and naming the procedure restored much of it.
  Here supplying the computed boundary does.
- **Beside [[literature/papers/suppa2026placebo]].** There a decision rule was
  promised at reporting time but never passed to the call, and false claims
  rose. Here the brief cites a boundary that is not passed, and real
  improvements are missed. Both are a rule without its referent.

## Trust signals

- **Credibility:** 2. Two authors, one at Adobe and one independent;
  unreviewed; no code or data. Failed criteria are reported plainly and prompts
  are printed. Held down by a benchmark whose truth is partly defined by the
  method under test, and by missing per-category results for the frontier runs.

## Follow-up

- **Relevance:** 4. It measures both error directions for "plan first, check in
  code", and separates telling a model the verdict from enforcing it. Bears on
  [[concepts/evidence-gated-completion]] and
  [[concepts/refusal-cost-symmetry]].
- **For this box (our inference).**
  - Have the agent write metric, stopping rule and threshold before results
    exist, and let code compare. Have a person or a second check confirm the
    metric name: that is where the guard leaked.
  - When a brief refers to a threshold, put its value in the prompt.
  - Enforce in code where someone may push. For a strong model with no
    pressure, the report alone was enough here.
- **What would change this note:** frontier ship rates by category; a plain
  prompt that includes the boundary; traps the guard was not designed for.
- **Candidates** (cited, not in the graph): Asher et al. 2026 (do coding agents
  p-hack?); Balani and Panda 2026 (arXiv 2609.27756); Miao et al. 2026
  (Fisher-R1, arXiv 2608.07437); Thomas et al. 2026 (arXiv 2606.27687).
