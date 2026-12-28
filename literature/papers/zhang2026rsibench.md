---
kind: paper
title: "RSIBench: Can AI Agents Improve Their Own Harnesses?"
authors: ["Yuxuan Zhang", "Haoxiang Cao", "Weicheng Gu", "Weichu Xie", "Hao Zhang", "Yiwen Xie", "Zhishang Xiang", "Junwen Miao", "Dingjie Song", "Zining Huang", "Liya Zhu", "et al. (62 authors)", "Wenhu Chen", "Shen Yan", "Kelsey R. Allen"]
institutions: ["University of British Columbia", "Vector Institute", "University of Waterloo", "University of California, Berkeley", "Caltech", "Carnegie Mellon University", "Lehigh University", "Georgia Institute of Technology", "University of Oxford", "University of Manchester", "University of California, Santa Cruz", "Google", "Columbia University"]
year: 2026
venue: "arXiv 2612.41450 (cs.CL), v1 2026-12-24, preprint, 39 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.41450"
code_url: null    # website rsigym.org is named; no repository link in the text
citations: null
source: "raw/papers/zhang2026rsibench.pdf"
added: "2026-12-28"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/harness-prescription]]"
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/pass-at-k]]"
  - "[[concepts/evolutionary-expansion]]"
tags: ["recursive-self-improvement", "harness-evolution", "self-modifying-agent", "held-out-evaluation", "accept-rule", "training-gate", "cached-incumbent", "baseline-variance", "single-run", "cross-domain-transfer", "module-ablation", "pi-harness", "codex", "claude-code", "terminal-bench", "edgebench", "deepswe", "scienceagentbench", "claude-opus-5", "gpt-5.6-sol", "search-cost"]
---

# RSIBench: Can AI Agents Improve Their Own Harnesses?

## TL;DR

A model revises the code and prompts of the open-source Pi harness it runs
in, for five rounds. A revision is kept if it scores higher on training
tasks. The first and last harness are then scored on 50 held-out tasks. All
seven models end higher, from +0.55 to **+8.33 points** (Claude Opus 5)
(Table 2, p.7).

On the three questions asked of this paper:

- **Runs per model: one.** Each model gets one five-round search in each of
  four domains (28 searches in all). Each held-out task is run three times.
- **Held-out set: 50 tasks**, split 15, 15, 8 and 12 by domain. In Terminal
  one pass is 2.22 points, in SWE 4.17.
- **No model's lift comes with an interval.** The one interval given, +1.93
  to +5.80 points, is for the mean over the seven models and holds the
  searches fixed (p.6).

**The largest gain leans on one low baseline.** Opus 5's starting harness
scored 33.33 on held-out Terminal tasks in the main run. The same unmodified
harness scored **46.67 to 66.67 in nine other runs** (Tables 12 and 14). Its
"improved" harness scored 42.22, below all nine. With their mean as the
baseline, +8.33 becomes about **+0.6** (our arithmetic).

## Claims

- All seven models obtain a positive overall held-out lift (§4.1), stated as
  point estimates of single searches.
- 16 of the 21 searches that accepted a revision improve on held-out tasks
  (p.7).
- Passing the training gate does not guarantee held-out gains: GPT-5.5 on
  Science gains two training passes and loses three held-out ones (p.8).
- Edits to execution code align with held-out gains more consistently than
  prompt edits (§4.4).
- Transfer to other domains is selective, and which edits help depends on the
  model (§4.3, §4.4).
- More rounds did not help: two 30-round searches accepted nothing after
  round 4 (§4.5).
- Not claimed: that recursion matters. There is no control with a fixed
  proposer (§6).

## Methods

- **Loop.** One candidate per round, 18 editable modules, fixed weights.
  Accept if the training mean rises, at least two tasks improve, and no
  always-solved task falls to one pass in three or worse (p.19). The current
  harness keeps its **cached** training score and is not re-run.
- **Tasks.** 50 training and 50 held-out from Terminal-Bench 2.1, EdgeBench,
  DeepSWE and ScienceAgentBench, screened to drop tasks other models always
  solve (Table 1, p.6). Held-out tasks are scored only after the search.
- **Models.** Claude Opus 5 and 4.8, GPT-5.6-Sol, GPT-5.5, GLM-5.3, Kimi K3,
  DeepSeek V4 Pro.
- **Side studies.** Transfer across domains (three models), edits limited to
  one module group (32 Terminal searches, four models), 30 rounds (two
  models), and Codex and Claude Code editing their own prompts and hooks.

## Results

- **Held-out lift in points (Table 2, p.7).**

  | Model | Overall | Terminal | Env. Learning | SWE | Science | $ per held-out task |
  |---|---|---|---|---|---|---|
  | Claude Opus 5 | +8.33 | +8.89 | +3.32 | +12.50 | +11.11 | 294.30 |
  | Kimi K3 | +7.05 | 0.00 | +10.17 | +8.33 | +11.11 | 57.74 |
  | GLM-5.3 | +3.44 | 0.00 | +7.02 | 0.00 | +5.56 | 146.77 |
  | DeepSeek V4 Pro | +2.67 | +8.89 | 0.00 | 0.00 | 0.00 | 26.71 |
  | Claude Opus 4.8 | +2.44 | 0.00 | −0.76 | 0.00 | +11.11 | 154.12 |
  | GPT-5.6-Sol | +1.78 | +2.22 | −0.74 | +4.17 | +2.78 | 61.82 |
  | GPT-5.5 | +0.55 | +4.44 | −0.40 | +8.33 | −8.33 | 103.72 |

- **How often.** 32 of 140 revisions accepted. By search: 16 higher, 4
  lower, 8 tied, 7 of those because nothing was accepted (Table 8, p.23).
- **Dropping a domain** turns GPT-5.5 and Opus 4.8 negative and DeepSeek to
  zero; the other four stay positive (Table 7, p.22).
- **Baselines of the unmodified harness on held-out Terminal (Table 12,
  p.27; Table 14, p.28).** Main run against the other runs:

  | Model | Main run | Other runs | Mean of others |
  |---|---|---|---|
  | Claude Opus 5 | 33.33 | 46.67–66.67 (9) | 59.0 |
  | GPT-5.6-Sol | 51.11 | 46.67–60.00 (9) | 52.4 |
  | GLM-5.3 | 35.56 | 31.11–46.67 (8) | 38.9 |
  | DeepSeek V4 Pro | 33.33 | 31.11–35.56 (8) | 33.6 |

- **One module group at a time (p.26).** Of 19 Terminal searches that
  accepted something, **8 improved, 1 tied and 10 declined** on held-out
  tasks. The mean is +0.2 (ours).
- **Against a production harness.** With GPT-5.6-Sol, evolved Pi scores 33.17
  and unmodified Codex 34.12 (p.7).
- **Transfer.** Opus 5's mean of +5.00 falls to −0.25 without the three
  Terminal cells that share the low baseline; the other two models are at
  −0.89 and −0.53 (p.10, p.24).
- **30 rounds.** GPT-5.6-Sol: 48.89 to 53.33, for $937. Opus 5: nothing
  accepted, for $1,319 (p.11).
- **A clean trace.** Opus 5 on SWE adds a one-time review before finishing.
  It fires in 19 of 24 held-out rollouts, and passes go from 16 to 19 of 24:
  four tasks gain, one loses (p.8). It was accepted on a net gain of one
  training pass.
- **A false one.** In a side run, a GPT-5.5 edit was accepted at 35 against
  33 of 45, though the changed code ran in 1 of 45 rollouts and never on
  the task it was meant for. Held-out fell from 25 to 22 of 45 (p.33–34).

## Critique / open questions

- **The abstract gives +8.33 without a warning that the body has.** Section
  4.3 and the limitations both name the 33.33 baseline, but apply it to
  transfer and variability, never to the headline. Without Terminal, Opus 5
  is still +8.09 on 35 tasks (Table 7), so its other gains do not depend on
  it. They are one search each.
- **What the low baseline means is unclear.** The final harness was also low
  (42.22), so the main run may have met worse serving conditions, in which
  case the paired +8.89 could be fair. Either way 33.33 to 42.22 is inside
  the spread of an unmodified harness.
- **The direction across searches is the better evidence.** 16 up against 4
  down is unlikely by chance (sign test p = .012, ours, treating searches as
  independent, which shared tasks make optimistic). The restricted Terminal
  searches show no such lean (8 against 10). Together: small gains on
  average, not shown for any one model.
- **The gate has the known fault.** One candidate, three rollouts a task, a
  cached incumbent score that is never refreshed. A lucky incumbent then
  blocks later edits. The authors say as much for the 30-round run (p.12).
- **"Execution edits beat prompt edits" is a sort after the fact**: nine
  searches against six, across different models and domains (p.10).
- **Recursion is not isolated.** No arm has the original harness propose all
  the edits (§6).
- **Cost.** Opus 5's result cost about $14,700 (294.30 × 50).
- **Beside [[literature/papers/jalaian2026measure]].** That paper advises
  re-running the unchanged system before believing a gain. This one did so
  by accident, and the re-runs undercut its largest Terminal number.
- **Beside [[literature/papers/hu2026winners]].** They advise scoring the
  first and last system on unused items, which removes the bias but not the
  variance. RSIBench does this, and shows the variance.
- **Beside [[literature/papers/srikanth2026recursive]].** There an outer
  agent rewrites another agent over 100 nodes in one run; here the agent
  rewrites itself over five rounds, many times. Both rest on single searches
  per condition.

## Trust signals

- **Credibility:** 3. Large multi-university group, held-out tasks kept out
  of the search, full per-run tables and frank limitations. Held at 3 as an
  unreviewed preprint with no code link, one search per cell and no
  per-model intervals.

## Follow-up

- **Relevance:** 4. Held-out evidence on whether agents can improve their own
  harness, for [[concepts/harness-prescription]], and a worked example of
  baseline noise for [[concepts/hce-evaluation]].
- **For this box (our inference).**
  - Run the unmodified harness several times before crediting an edit. Ten
    scores of one harness on 15 tasks × 3 spanned 33 points.
  - Re-score the incumbent when a candidate challenges it.
  - Log whether a changed branch ever ran. A gain without activation is
    noise.
  - Prefer a coded check at the point of stopping to a prompt asking for
    verification. This is suggestive only.
- **What would change this note:** repeated searches per cell; re-scored
  baselines in all four domains; a fixed-proposer arm; per-task results.
- **Candidates** (cited, not in the graph): Zhang et al. 2026a
  (Self-Harness, arXiv 2606.09498); Huang et al. 2026a (Evo-Bench, arXiv 2608.09096);
  Lee et al. 2026a (Recursive Harness Self-Improvement, arXiv 2607.15524).
