---
kind: paper
title: "HER-Bench: Can Agents Build and Evolve a Research Agent Harness?"
authors: ["Haolun Li", "Peixuan Han", "Jiaxuan You"]
institutions: ["University of Illinois Urbana-Champaign"]
year: 2026
venue: "arXiv 2612.09903 (cs.CL), v1 2026-12-06, preprint (9-page main text, 20 pages with appendices A–I)"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.09903"
code_url: "https://github.com/kekekawaii2839/her-bench"    # Resolves (checked 2026-12-15): MIT, one commit, platform code. Task data is a separate Google Drive download. The README does not mention the harness versions and traces that the paper says are released.
citations: null
source: "raw/papers/li2026herbench.pdf"
added: "2026-12-15"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/evolutionary-expansion]]"
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/context-proprioception]]"
  - "[[concepts/intent-level-briefing]]"
tags: ["harness-evolution", "harness-building", "research-agent-benchmark", "builder-executor-split", "held-out-papers", "broken-start", "missing-deliverable", "zero-gate", "llm-judge", "unvalidated-judge", "judge-is-contestant", "plateau", "selection-on-dev", "single-run-per-builder", "no-human-baseline", "iclr-2025", "opus-5.5", "haiku-5.5", "gpt-6.1-sol", "gpt-6-luna", "kimi-k3", "deepseek-v4.1-flash", "gemini-3.8-flash"]
---

# HER-Bench: Can Agents Build and Evolve a Research Agent Harness?

## TL;DR

A *builder* (a model inside its vendor's coding agent) writes a *harness*:
the Python program that drives a second, fixed model (the *executor*,
Haiku 5.5) through research tasks. The first version, H0, is written from a
specification, with no task visible and no way to call the executor. The
builder then revises it for four rounds on 98 development tasks and picks
one version. Every version is also scored on 66 held-out tasks from
different papers. The mean over seven builders rises from 0.54 to 2.08 out
of 4.

**Most of that rise is repair of first versions that left no usable
output.** The first revision alone brings 1.33 of the 1.54 points (86%, our
arithmetic from Table 9). The paper says so in its conclusion ("most of the
gain came from repairing mechanical failures in the first rounds"). The
abstract does not. After that, scores are nearly flat. Two builders taken to
nine rounds gained nothing clear on held-out tasks after H2.

The held-out split is sound. The weak points are one run per builder, an
LLM judge with no reported validation, and no human-written harness or
equal-budget alternative to compare with.

## Claims

- Every builder's self-selected version beats its H0 on held-out papers,
  0.54 → 2.08 on average (abstract, Table 2).
- "The gain does not come from fitting the development papers": +1.54
  held-out against +1.57 on development (§4.2).
- Building a good first harness and evolving one are "distinct abilities".
  The strongest starter, Opus 5.5, gains least (§4.2).
- Builders "do not yet improve their executor harness further over a long
  horizon" (§4.4).
- The same model can build a much better harness inside a different coding
  agent (§4.5).
- Evolution "buys quality with a more expensive executor harness" (§4.6).

## Methods

- **Tasks.** 164, reconstructed by Opus 5.5 sessions from 37 ICLR 2025
  papers with public code. Development: 98 tasks, 22 papers. Held-out: 66
  tasks, 15 papers. Types: literature review (LIT), research proposal
  (IDEA), CPU experiment (EXP), writing text (WT) and writing figures (WF).
  Each stage is separate, so nothing here tests a full research loop.
- **Builders.** Seven pairs of model and native coding agent, at medium
  effort (high for Kimi Code and dsh). Four tools only: list, read, write,
  execute. No network. **The builder cannot call the executor**, so it tests
  H0 against stand-in clients.
- **Evolving.** In each round the builder sees development scores by task
  and dimension, the judge's public feedback, full traces and all earlier
  versions in git. It may restart from any version. It never sees held-out
  tasks or results.
- **Choosing the final version.** The builder names its best of H0–H4 from
  development results only. The held-out score does not enter.
- **Scoring.** Task score = gate × mean of the judge's grades.
  - *Gate:* a fixed script sets the task to 0 if a required file is missing.
    Other checks (schema, word limits, citations) only go to the judge as
    evidence.
  - *Grades:* Opus 5.5 as an agent grades 4 or 5 dimensions from 0 to 4
    against written anchors and private reference material. A grade of 3 or
    4 must cite a passage it read.
  - Averaged within a paper, over papers, then over the four types.
- **Repeats.** One build-and-evolve run per builder. Each version is run and
  judged once per task. No intervals or tests.
- **Build-Evolve Index (BEI).** Half the H0 score as a share of 4, half the
  share of remaining headroom that evolution closes.
- **Extra runs.** Opus 5.5 and GPT-6.1-sol continued to H9. The five
  non-Anthropic models were also run inside Claude Code for two rounds,
  scored on development only.

## Results

- **Held-out overall score (Tables 2 and 9).** The last two columns are our
  subtraction:

  | Builder | H0 | H1 | H2 | H3 | H4 | Chosen | H0→H1 | H1→chosen |
  |---|---|---|---|---|---|---|---|---|
  | Opus 5.5 / Claude Code | 2.22 | 2.70 | 2.85 | 2.72 | 2.79 | H3 | +0.48 | +0.02 |
  | Haiku 5.5 / Claude Code | 0.33 | 2.45 | 2.27 | 2.69 | 2.70 | H4 | +2.12 | +0.25 |
  | GPT-6.1-sol / Codex | 0.99 | 2.64 | 2.84 | 2.75 | 2.77 | H4 | +1.65 | +0.13 |
  | GPT-6 Luna / Codex | 0.26 | 1.33 | 0.96 | 1.18 | 0.61 | H3 | +1.07 | −0.15 |
  | Kimi K3 / Kimi Code | 0.00 | 2.11 | 2.39 | 2.43 | 2.35 | H4 | +2.11 | +0.24 |
  | DeepSeek V4.1-Flash / dsh | 0.00 | 1.70 | 2.25 | 1.81 | 2.04 | H4 | +1.70 | +0.34 |
  | Gemini 3.8 Flash / Gemini CLI | 0.00 | 0.15 | 0.00 | 0.00 | 0.82 | H4 | +0.15 | +0.67 |
  | **Mean** | 0.54 | 1.87 | 1.94 | 1.94 | 2.01 | 2.08 | **+1.33** | **+0.21** |

- **How broken H0 was (§4.2, §5).** Six of seven score zero on 62–100% of
  held-out tasks, "mostly because required files are missing". Three score
  zero on every one. On development, five of the seven miss required files
  on 88–98 of 98 tasks.
- **Why (§5, App. F).** Small interface faults:
  - GPT-6.1-sol sent the remaining budget as an unlabelled field. The
    executor read it as budget already used and quit after one to three
    calls. Zero-score development tasks fell from 53 to 4 in round one.
  - Haiku 5.5 listed tool names without their arguments, and fixed it.
  - GPT-6 Luna had the same fault and never found it. Rejected writes were
    108 of 150 in H0 and 170 of 292 in H3. It blamed the provider.
  - Gemini's H0 never wrote the output files. Its later versions hard-coded
    one development paper's content, and EXP stayed at 0 throughout.
- **Order of changes (§5).** First round: get any deliverable out. Next:
  generic checks, such as refusing to finish while a file is missing. Later:
  one task type at a time, with "smaller and uneven associations with
  scores".
- **Long horizon (Table 9).** Held-out best after H2 is 2.88 for Opus 5.5
  (H2: 2.85) and 2.81 for GPT-6.1-sol (H2: 2.84). GPT-6.1-sol's development
  score reached 2.96 at H7 while held-out stayed at 2.78.
- **Coding agent swap (Table 4, development, one run).** Gemini gains most
  in Claude Code (H2: 1.85 against 0.00). GPT-6.1-sol loses (1.92 against
  2.77).
- **Cost (Tables 3 and 8).** Executor cost per task grows 1.6× (Opus 5.5) to
  6.0× (DeepSeek). Across 45 versions, held-out score correlates 0.72 with
  executor output tokens and 0.25 with lines of code. Judging costs $1.3–2.8
  per task, so one development pass costs $100–270.

## Critique / open questions

- **How much of 0.54 → 2.08 is the first harness failing?** Between 70% and
  about 92%, depending on how it is counted (all our arithmetic):
  - *Three builders at zero on every task* supply 48% of the rise.
  - *Cells at zero:* 21 of the 35 builder × task-type cells score 0.00 at
    H0. They supply 1.08 of 1.54 points, 70%.
  - *First revision:* 1.33 of 1.54, 86%.
  - *First revision plus Gemini's late repair at H4:* 92%. What is left is
    0.12 points per builder.
  - *One builder can be split directly.* GPT-6.1-sol's zero counts are
    given for development. Its H0 scores about 2.6 on the tasks that were
    not zero, and H1 about 2.9. Fewer zeros explain about 86% of that gain,
    better work about 14%. This ignores the per-paper weighting.
  - The first round may also hold design changes, so 86% is not pure repair.
    Per-task scores would settle it and are not in the paper.
- **Is this the same story as [[literature/papers/surina2026waiting]] and
  [[literature/papers/li2026better]]? Yes on the cause, no on what it
  undermines.**
  - *Same:* a start that could not deliver creates most of the gap, and the
    cause is a small missing fact or format fault.
  - *Different:* those papers compare an evolved improver with a fixed one,
    and the broken start invalidates the comparison. Here H0 is what the
    benchmark means to measure, the same builder fixes it, and the authors
    report the failure rate and cause themselves.
  - *Also different:* most of these harnesses did start. They called the
    executor one to twelve times per task and ended with no file to grade.
  - So "evolution" in the headline is mostly **first contact with a real
    run**. A builder allowed one test call to the executor before
    submitting H0 might have fixed much of it. That arm was not run.
- **The one builder with a working start gained little, and early.** Opus
  5.5 gained +0.48 in round one, in experiments (+1.08) and figures (+1.33),
  then +0.02. The paper gives no zero rate for its H0, so even that may be
  partly repair.
- **This agrees with [[literature/papers/wang2026rethinking]]**, where
  evolving a working minimal harness gained 0.0 on held-out Terminal-Bench
  tasks. The paper cites that work's advice to compare against equal-budget
  test-time search, then does not run such an arm or list the gap as a
  limitation. No arm resamples H0 either.
- **No human-written harness is scored anywhere**, so 2.08, or the best
  2.88, has no reference point. Whether the plateau is a limit of the
  builders, the executor (Haiku 5.5 at low effort) or the judge's scale is
  unknown. Three different builders all levelling off near 2.7–2.9 fits a
  shared ceiling (our inference).
- **The judge carries every non-zero point and is not validated.**
  - The paper reports no human grading, no second judge, no repeat grading
    and no agreement figure. It lists two limitations, source/size and
    CPU-only. The judge is not among them.
  - Opus 5.5 is the judge, the author and reviewer of the tasks, and a
    contestant. Its same-vendor sibling Haiku 5.5 is the executor and
    another contestant. Whether the judge is blind to the builder is not
    stated.
  - The *rise* is safer than the *level*. It comes mostly from the
    file-missing gate, which is a script. Rankings among the top three
    (2.70, 2.72, 2.77) rest on the judge alone, one draw each.
- **Selection is clean but noisy.** In all seven cases the chosen version
  has the highest development score (Luna's is a tie). In five of the seven,
  an earlier version was better on held-out. The mean shortfall is 0.09,
  about the paper's typical development-to-held-out difference of 0.11.
- **"Not from fitting the development papers" holds for the repair only.**
  Equal gains on both sets are what a fix for missing files would give. Once
  repair is over the paper itself finds that "continued evolution mostly
  fits the development papers".
- **"Distinct abilities" rests on seven single runs**, and a low start
  leaves more to gain by construction. Haiku's H0 fault was two missing
  facts about tool arguments. Another draw could have started high.
- **Small inconsistencies.**
  - "No builder improved its score while lowering cost" (§4.6) conflicts
    with Table 8 and the same paragraph: Gemini went from $0.003 to $0.002
    and from 0.00 to 0.82.
  - "Evolution fixes this for every builder" (§4.2) does not hold for
    Gemini, which still scores 0.00 on EXP and WF.
  - Gemini's H4 is counted over 65 held-out tasks, not 66. The README says a
    version is complete at 90% of tasks scored. The paper does not say how
    missing scores are handled.
- **Against the digest entry (item 13).**
  - Summary: **at** the full text. Every number is right. It inherits the
    abstract's silence on where the rise comes from.
  - Why: **at**. The warning that a low start makes early gains easy is
    correct, and the paper confirms it. One phrase is too mild: "scoring is
    partly an LLM judge". The script can only zero a task, so the judge
    supplies every point above zero.

## Trust signals

- **Credibility:** 3. A three-author UIUC preprint, unreviewed, with
  platform code and task data released.
  - For:
    - Held-out split by source paper, hidden from the builder, with
      selection on development only.
    - Every version's score is tabulated on both sets, so the rise can be
      taken apart.
    - Builder sessions were read, and the failures are named with counts.
    - The plateau and the mechanical nature of the gain are stated plainly
      in the body.
  - Against:
    - One run per builder, one judgment per task, no intervals.
    - An unvalidated judge that is also a contestant.
    - No human, no-evolution or equal-budget reference.
    - The abstract gives the 0.54 → 2.08 rise without its cause.

## Follow-up

- **Relevance:** 4. As far as we found, the first benchmark here where agents build and
  revise a harness for *research* tasks with a held-out split. It is a third
  case of a broken start making most of a self-improvement gain, for
  [[concepts/evolutionary-expansion]]. Not 5: single runs, no reference
  harness, and the later-round signal is about the size of the noise.
- **Checks to run if per-task scores appear.**
  - Zero rate and mean non-zero score per version, for all seven builders.
  - H0 with one permitted executor call, against H1.
  - Re-judge one version several times, and with a second vendor's judge.
- **Candidates** (cited, not yet in the graph):
  - Wu et al. 2026, HarnessDev (arXiv 2609.01437): held-out evolution gains
    "unstable and only partly transferable", by this paper's account.
  - Ursekar et al. 2026, HarnessOpt-Bench (arXiv 2608.06301).
  - Huang et al. 2026, Evo-Bench (arXiv 2608.09096).
  - Lee et al. 2026, Recursive Harness Self-Improvement (arXiv 2607.15524).
