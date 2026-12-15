---
kind: paper
title: "Better at Tasks, Better at Self-Improvement? Controlling Collateral Regressions in Recursive Self-Improvement via Error Books"
authors: ["Yizhuo Li", "Hongliang Sun", "Bolin Zhang", "Yao Zhu", "Qingbin Liu", "Dianhui Chu", "Zhiying Tu", "Dianbo Sui"]
institutions: ["Harbin Institute of Technology", "Harbin Institute of Technology Beijing Research Institute", "Tencent"]
year: 2026
venue: "arXiv 2612.16674 (cs.CL), v1 2026-12-10, preprint (8-page main text plus appendices A–E)"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.16674"
code_url: "https://github.com/zampttt/rsi-recursion-audit"    # Resolves (checked 2026-12-15). Scripts only: the README says generated agent code, datasets, logs and results are not included, though the paper's App. A speaks of "our released logs and data files".
citations: null
source: "raw/papers/li2026better.pdf"
added: "2026-12-15"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/evolutionary-expansion]]"
  - "[[concepts/skill-library-lifecycle]]"
  - "[[concepts/hce-evaluation]]"
tags: ["recursive-self-improvement", "hyperagents", "dgm-h", "same-start-swap", "meta-agent", "collateral-regression", "gain-loss-decomposition", "self-noise", "rerun-noise", "error-book", "repair-vs-reject", "regression-gate", "winners-curse", "pre-registration", "post-registration-refinement", "broken-seed-confound", "imo-gradingbench", "peer-review-prediction", "gpt-6.1-sol", "gpt-6-luna", "small-n"]
---

# Better at Tasks, Better at Self-Improvement? Controlling Collateral Regressions in Recursive Self-Improvement via Error Books

## TL;DR

The paper has two halves. The **audit** takes HyperAgents (also called
DGM-H, a system whose meta agent edits both the task agent and itself) and
gives the evolved meta agent M_T and the original M_0 the same starting
task agent. With the original, format-broken start the gap is 55.8 points.
With a start whose output format works, it is **5.6 points** (p = 0.016),
and **both meta agents leave the task agent worse than they found it**.
Edits are split into newly solved items (gain) and newly broken items
(loss). M_T gains more than M_0 and breaks about as much.

The **method**, ErrorBook-RSI, gives each flawed edit one repair call
informed by its gains and losses, then a gate whose threshold allows for
rerun noise. The headline is +3.6 points over greedy selection, 8 wins, 2
ties, 0 losses.

Three things change how to read it:

1. **The 8–0 is not the pre-registered result.** The pre-registered
   controller averaged 0.3 points *below* greedy (7 wins, 3 losses, our
   arithmetic from Table 8). A later rule change altered four of the ten
   endpoints, including all three losses.
2. **Rerun noise was subtracted from losses but not from gains.** Re-running
   the unchanged parent "newly solves" 13.0% of items too. Net of that,
   M_T's 16.3% gain is +3.3, and M_0's 10.5% is below noise.
3. **The repair call does the work, not the gate, and not the itemised
   ledger.** The gate alone scored below greedy. Withholding the lists of
   broken and fixed items did better than showing them.

## Claims

- HyperAgents has an "asymmetric two-channel failure": meta-evolution
  improves targeting and gain and leaves collateral loss uncontrolled
  (abstract, §3).
- M_T beats M_0 from a repaired seed, "confirming real meta-improvement"
  (§3.2).
- Rejecting high-loss edits stalls progress, so regressions should be
  repaired, not only filtered (§3.3).
- ErrorBook-RSI at the task level (EB-Task) beats greedy on
  IMO-GradingBench and cuts regressions on Peer Review (§5.2).
- Used to evolve the improver itself (EB-Meta), it "cuts excess loss by
  nearly 90% vs. M_0" on unseen Peer Review parents and transfers
  zero-shot to IMO grading (§5.4). The paper calls this a "pilot probe".

## Methods

- **Models.** gpt-6.1-sol (medium) as improver, gpt-6-luna (medium) as task
  agent, one call per item, in Docker.
- **Tasks.** IMO-GradingBench: 812 olympiad proofs to grade in four
  classes. Peer Review: 711 ICLR papers, accept or reject. Disjoint splits
  of 100 to 311 items.
- **Gain and loss (§3.1).** The parent P is run K times (K = 3 on held-out,
  2 on validation), giving each item a correctness rate p_i. The candidate
  C is run once (c_i is 0 or 1).
  - Gain G = mean of c_i(1 − p_i). Loss L = mean of (1 − c_i)p_i.
  - Net change N = G − L, exactly the accuracy change.
- **Self-noise ν.** Over all ordered pairs of parent runs, the share of
  items right in one run and wrong in the other. It is the loss expected
  from an unchanged parent. Excess loss is L − ν. The paper gives ν as a
  point value: 9.0% on IMO-Test, 13.0% on IMO-Confirm, 10.7% on
  IMO-Reserve, 1.8% on PR-Blind.
- **Audit, part A.** 50 generations, 5 runs per cell, scored on IMO-Test
  (n = 100). Starts: the original broken seed A0 (0.0%), or S1, the same
  agent with its output format fixed (62.7%).
- **Audit, part B.** Task-agent patches already produced from S1 are re-run
  on 157 unseen items (IMO-Confirm): 14 patches from M_T, 14 from M_0 and 3
  from a weaker M_0. The text says 41 patches were replayed and the table
  lists "31 core patches"; the other ten are not explained.
- **"Targeting" is never defined.** M_T 14/15, M_0 19/65, weak M_0 3/82.
  The patch counts suggest it is the share of edits that touch
  `task_agent.py` at all (our inference), not aim at the right failure.
- **EB-Task.** A candidate is feasible if it has at most 2 invalid outputs
  and L ≤ ν + 5 points (later generations may compare with the seed). If it
  fails that, or has excess loss with positive gain, one LLM call repairs
  it. The repair prompt holds the G/L/ν summary, a per-class table and
  confusion matrix, up to 6 broken items and up to 3 fixed ones. A verifier
  keeps the repair if it restores feasibility, or improves net while giving
  up at most 3 points of gain. Final acceptance needs t > 1.0, or a clean
  step with L ≤ ν.
- **EB-Meta.** The same loop one level up: the thing edited is a Python
  `improve()` function, scored on three parent agents.
- **Tests.** One-sided exact permutation, sign-flip or Fisher tests.

## Results

- **Audit part A (Tables 1 and 7).** Mean accuracy change after 50
  generations, 5 runs per cell:

  | Start | M_0 | M_T | M_T − M_0 |
  |---|---|---|---|
  | A0, broken format | 0.0 | +55.8 | +55.8 |
  | S1, format fixed | −9.5 | −3.9 | **+5.6**, CI [+2.4, +8.8], p = 0.016 |

  - 0 of 5 runs beat S1 for either meta agent.
  - On validation the same M_T runs *gained* 15.0 points. The paper puts the
    gain expected from selection noise alone at 7.6. M_0's +5.4 is below it.
- **Audit part B (Table 1).** S1 = 51.8%, ν = 13.0%:

  | | Gain | Loss | Net | Patches with net > 0 |
  |---|---|---|---|---|
  | M_0 | 10.5 | 20.1 | −9.6 | 0 of 14 |
  | M_T | 16.3 | 17.8 | −1.5 | 6 of 14 |
  | Difference | +5.8 (p < 0.0001) | −2.3 (p = 0.10) | +8.1 (p = 0.0003) | p = 0.008 |

- **HyperAgents' public logs (App. C).** Over 5,379 steps, the slope with
  self-improvement on versus off differs by +11.0 points per 100
  generations, p = 0.16. A checkpoint test gives +1.3 (p = 0.13), and its
  positive control (a stronger model against a weaker one) also failed to
  separate. Both are inconclusive.
- **EB-Task on IMO-Reserve (n = 156, Tables 2 and 8).** 10 paired
  two-generation runs, 5 starting from each meta agent:

  | Controller | M_0 runs | M_T runs | All 10 vs greedy (our arithmetic for init) |
  |---|---|---|---|
  | Greedy | 58.9 | 61.7 | |
  | EB-Task (init), pre-registered | 58.9 | 61.0 | **−0.3, 7 wins, 3 losses** |
  | EB-Task, refined | 63.6 | 64.1 | +3.6, 8 wins, 2 ties, p = 0.0039 |

- **EB-Task on Peer Review (PR-Blind, n = 200, 3 generations, 10 runs).**
  Accuracy +1.7 over greedy, **p = 0.12**. Loss −4.0 (p = 0.0039), gain
  −2.3.
- **Ablation, M_T runs only (n = 5 each, Table 2).**

  | Arm | Accuracy | SD | Gain | Loss |
  |---|---|---|---|---|
  | Greedy | 74.5 | 1.5 | 27.4 | 13.4 |
  | Loss gate only, no repair | 73.3 | 2.2 | 22.9 | 10.1 |
  | Repair without the verifier | 77.1 | 3.7 | 24.1 | 7.5 |
  | Full EB-Task | 77.5 | 1.3 | 26.2 | 9.2 |

- **Repair dissection (n = 40 candidates, PR-HeldOut, Table 3).**
  Pre-registered, paired. Candidates were picked for high gain *and* high
  loss:

  | Arm | Accuracy | Loss | Gain |
  |---|---|---|---|
  | Orig, no repair | 66.4 | 27.5 | 34.5 |
  | EB-Full: statistics plus item lists | 68.7 (+2.3, CI [+0.6, +4.0]) | 6.8 | 16.1 |
  | EB-Stats: item lists withheld | **71.0** (+4.7) | 8.4 | 20.1 |

  On PR-Val the two repair arms are level (73.6 and 74.1, p = 0.68).
- **EB-Meta (one run per arm, Table 4).** On 4 unseen Peer Review parents
  excess loss is +5.9 for M_0, **−0.3 for the greedy-evolved improver** and
  +0.6 for EB-Meta's. Net change is −1.3, −0.3 and −0.8: no improver helped.
  On 3 IMO parents net is +1.4, −0.6 and +3.4.

## Critique / open questions

- **Is the 4.8-point excess loss supported? Not by the paper, but probably
  yes.** The only test on loss is M_T against M_0 (p = 0.10). Nothing tests
  M_T's loss against self-noise, and ν has no interval. We read the 28
  patches off the vector paths of Fig. 2. They reproduce all four table
  means. Our numbers for M_T's 14 patches:
  - Loss minus 13.0: **+4.8, 95% CI [+2.9, +6.6]**; 13 of 14 patches are
    above 13.0.
  - ν itself rests on three parent runs over 157 items, so we put its
    standard error near 1.3 points. Adding that in gives about ±3, still
    clear of zero.
  - The interval treats patches as independent. They come from five runs, so
    the true one is wider.
- **"So net held-out change is negative" is not established in that
  replay.** M_T's net there is −1.5, CI [−4.7, +1.7] (ours), and 6 of 14
  patches are positive. The negative net is supported in a *different*
  experiment, part A: −3.9, 0 of 5 runs above the seed, t-interval about
  [−7.3, −0.5] (ours, from the reported SD). Its loss and noise are 18.7%
  and 9.0%. The abstract quotes part B's numbers next to the conclusion.
- **Gains need the same noise correction.** The formula for ν is symmetric:
  an unchanged parent is expected to "newly solve" ν as well as lose ν.
  App. C says so for IMO-Test ("self-noise 9.0/100 gain and loss"), but the
  main text corrects only losses. On the replay (our arithmetic):
  - M_T: excess gain +3.3, excess loss +4.8, net −1.5.
  - M_0: excess gain **−2.5**, excess loss +7.1, net −9.6.

  So "newly solved items 16.3%" is mostly rerun flips. "M_0 gains less" is
  really "M_0's edits solve fewer new items than a rerun would".
- **The headline comes from a controller revised after registration.**
  - Table 8 shows the pre-registered endpoints. Against greedy they are
    +2.6, −23.7, +5.8, +11.5, +3.8, +1.2, +0.6, −4.5, +2.6, −3.2. Mean −0.3,
    one-sided sign-flip p = 0.54 (ours).
  - The "three-rule controller refinement" changed four endpoints: the three
    losses and one win. Two of those became exactly greedy's accuracy and
    loss (67.9/11.1 and 64.7/9.0), so the refined rule probably picked the
    same agent (our inference). These are the two ties. The other two were
    re-run and scored on the same 156 items, which the paper calls "new
    blind".
  - The paper labels the first version "pre-registered EB-Task (init)" in
    the tables. It does not say when or why the rules changed, and the
    abstract and main figure give only the refined result.
  - p = 0.0039 is 1/256, the smallest value eight non-zero pairs can give.
  - The cleaner test is the later Peer Review run, where the refined
    controller gained 1.7 points at p = 0.12.
- **Budget matching is asserted, not itemised.** "Task controllers match
  budgets" is the whole statement (§5.1). EB-Task can spend one more LLM
  call and one more validation pass per generation on repair. The paper
  does not say what greedy does with the same allowance. In the n = 40
  study the no-repair arm plainly gets one call fewer.
- **Was the ledger ablated separately from the gate? Partly.**
  - *Gate without repair:* tested. It ended 1.2 points below greedy (no
    test reported) and 4.2 below the full method (5 of 5 runs, p = 0.031).
  - *Repair without its verifier:* tested. Almost the same mean (77.1
    against 77.5), with more spread.
  - *Repair without the item lists:* tested. Better by 2.3 points on
    held-out, level on PR-Val. So the literal list of "regressions to fix
    and gains to keep" was not needed. The paper reports this plainly.
  - *Not tested:* repair with the acceptance gate removed, the gate without
    its noise term, and a second edit call with ordinary accuracy feedback.
    Without that last arm, "two-ledger repair" cannot be told from "one more
    attempt that sees a confusion matrix".
  - In Peer Review the fault was a single bias, too many false accepts. A
    per-class table shows that by itself, so statistics winning may not
    carry over to varied errors (the paper's own explanation).
- **The "90%" is against the weak comparator.** The greedy-evolved improver
  had lower excess loss and a better net on the same parents. M_0's +5.9 is
  mostly one parent at +20.3. Of the +3.4 on IMO, a share is an *unmodified*
  parent that re-scored at +5.3; the paper's own corrected figure is +1.7.
- **"Blind" splits were reused across studies.** PR-Blind is the union of
  PR-MetaVal and PR-HeldOut (§5.1). It had scored the earlier task-level
  study before its halves served as selection and blind sets for the later
  ones. Agents never saw it, but the authors had.
- **Against [[literature/papers/surina2026waiting]], the hub's other
  HyperAgents audit.** They agree on three points and leave one open.
  - *Agree:* most of the published gap is a baseline that could not get
    started. There, adding one sentence naming the evaluation logs took the
    fixed editor from ~0.13 to ~0.64. Here, fixing the seed's output format
    cut the gap from 55.8 to 5.6 points.
  - *Agree:* what is left is small, and shows only on shared starts.
  - *Agree:* editors can damage a target that already works. There it is an
    observation, here it is measured.
  - *Open:* whether anything real is left. This paper finds +5.6 and calls
    it real meta-improvement. Surina's fullest prompt closes the gap (~0.73
    evolved, ~0.76 fixed). The repairs differ: this one fixed the *target*
    and Surina fixed the *editor's prompt*. The paper does not say M_0 got a
    better prompt. If "targeting" means touching the right file, M_0's 29%
    is the same missing-orientation problem (our inference), and a better
    prompt might close part of the 5.6. Neither paper ran both repairs.
  - Tasks also differ: IMO grading here, paper review plus robotics reward
    design there.
- **Against the digest entry (item 8).**
  - Summary: **above** the full text, though at the abstract. Every number
    matches. What misleads:
    - "so net held-out change is negative" joins the replay's loss to the
      50-generation run's conclusion. The replay's own net is −1.5 and
      unresolved.
    - +3.6 is the refined controller. The pre-registered one scored −0.3.
    - "noise-calibrated gate" reads as a working part. Alone it lost to
      greedy.
  - Why: **at** on "another same-target audit". **Above** on "with a
    mechanism: better edits that break other things": the two-channel split
    describes where accuracy went, and breakage did not differ between the
    meta agents (p = 0.10). The reporting format is useful if gains get the
    same noise correction.

## Trust signals

- **Credibility:** 3. Harbin Institute of Technology and Tencent. An
  unreviewed first version with scripts released but no logs, patches or
  results.
  - For:
    - The broken-seed confound is found and removed, with all six cells
      tabulated.
    - The tables that undercut the headline are in the paper: the
      pre-registered endpoints, the item-list ablation, per-parent
      meta-results, failed auxiliary checks and seven regenerated repairs.
    - Disjoint splits, repeated parent runs, paired designs, exact tests.
  - Against:
    - The abstract reports the post-registration controller without saying
      so.
    - One-sided tests, 5 runs per arm in the ablations, one run per arm in
      the meta-level study.
    - "Targeting", a headline number, is undefined, and ten of 41 replayed
      patches are unexplained.
    - The README contradicts the paper's mention of released logs.

## Follow-up

- **Relevance:** 4. A second, independent same-start audit of HyperAgents
  for [[concepts/evolutionary-expansion]], and the clearest test in the
  graph of repair against rejection as a response to regressions
  ([[concepts/skill-library-lifecycle]]). Not 5: the audit's residual effect
  is small and the method's headline does not survive its own
  pre-registration.
- **Checks to run if logs appear.**
  - Refined EB-Task against greedy on fresh items.
  - The same-start swap with both repairs: a working seed and an M_0 prompt
    that names the evaluation logs.
  - A repair arm that gets one more call and only overall accuracy.
- **Possible future concept (held):** "split every edit into gain and loss,
  each net of rerun flips".
  [[literature/papers/fang2026where]] already measures repairs, regressions
  and no-edit flips, so it is a second source.
- **Candidates** (cited, not yet in the graph):
  - Zhang et al. 2026, Hyperagents (NeurIPS 2026; arXiv 2603.19461), now the
    subject of two audits here.
  - Su et al. 2026, Mistake Notebook Learning (Findings of ACL 2026), the
    closest earlier error-ledger method.
  - Shawn 2026, PACE: anytime-valid acceptance tests (arXiv 2606.08106).
