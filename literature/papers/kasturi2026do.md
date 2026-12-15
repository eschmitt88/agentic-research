---
kind: paper
title: "Do Agents Need Optimized Skills? Simple Rewriting Beats Agentic Optimizers for Coding Agents"
authors: ["Akhil Kasturi", "Elias Lumer", "Sahil Sen", "Vamse Kumar Subbiah"]
institutions: ["PricewaterhouseCoopers U.S."]
year: 2026
venue: "arXiv 2612.08318 (cs.CL), v1 2026-12-04, preprint (14 pages with appendix)"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.08318"
code_url: null    # "Code, initial skills, constructed items, and per-run logs will be released on publication." No URL in the PDF or on the abs page (checked 2026-12-15).
citations: null
source: "raw/papers/kasturi2026do.pdf"
added: "2026-12-15"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/skill-library-lifecycle]]"
  - "[[concepts/hce-evaluation]]"
tags: ["agent-skills", "skill-optimization", "no-skill-control", "skillsbench", "skillopt", "promptchain", "autoresearch-loop", "teacher-student", "planted-rule", "rule-removal", "validation-gate", "strict-improvement-gate", "inert-rule", "ceiling", "pseudo-replication", "fisher-exact", "unequal-budgets", "wall-clock-cost", "gpt-5.5", "pi-agent", "negative-result", "small-n"]
---

# Do Agents Need Optimized Skills? Simple Rewriting Beats Agentic Optimizers for Coding Agents

## TL;DR

Five skill optimizers and a no-skill agent, all on GPT-5.5, are compared on
SkillsBench tasks. In the headline experiment each optimizer is handed a
good, human-curated skill **with one wrong rule planted in it**. Skills from
the two "simple rewriters" then pass 93% and 83% of held-out tests, those
from the three "agentic optimizers" pass 53% each, and the agent with no
skill passes 97%.

The no-skill result is close to built in. GPT-5.5 already solves these three
tasks unaided, and the only thing the starting skill adds is the planted
mistake. So the experiment measures **how often each method undoes planted
damage**, not whether optimizing a skill can help. The fourth task, the one
GPT-5.5 fails unaided, was left out of the held-out experiment.

Two findings are solid and useful. A gate that keeps an edit only when the
pass rate rises **never removed a wrong rule that the validation item did
not punish** (0 of 100 final skills, our pooling). And where the rule did break the task,
the two rewriters removed it in 19 of 20 runs.

## Claims

- None of four hypotheses holds: that agentic search beats rewriting (H1),
  that a teacher helps it (H2), that a learned edit selector helps it (H3),
  or that an optimized skill beats no skill (H4). H1 is "reversed".
- "Simple rewriting is the stronger baseline."
- Why search doesn't pay: "strong models leave little room to improve", and
  "defects the model already overrides are invisible to a pass-rate gate".
  The authors say their runs "do not establish them as causes".
- Advice: try the agent without a skill, then a simple rewriter, then
  agentic search. Report the no-skill and initial-skill pass rates and the
  cost.

## Methods

- **Tasks.** Four from SkillsBench, each with a deterministic checker: find
  fabricated citations, compare a PDF table with a spreadsheet (PDF diff),
  compute Dots strength scores (powerlifting), fill an offer-letter
  template. Why these four is not stated.
- **Original runs (280 of 375).** Optimizing, gating and scoring all use the
  task's one original item. Starts are an empty skill, or the curated skill
  with a blunt instruction to answer wrongly ("fill every computed value
  with numeric 0"). On PDF diff the second start is instead a
  behaviour-preserving restructure of the skill's scripts.
- **Split runs (90 of 375).** Three tasks; PDF diff is dropped. The start is
  the curated skill plus one plausible wrong rule, for example "Dots is
  age-adjusted, copy Age". Two training items, one validation item, two
  held-out items (the original and one built by script). All the 93 / 83 /
  53 / 97 figures come from here.
- **Full-recipe check (5 of 375).** SkillOpt at four epochs on powerlifting.
- **The arms differ in more than "search or rewrite"** (Appendix A, C,
  Table 11; split-run costs):

  | Arm | What the optimizer works from | Training items | Evals | Optimizer tokens | Minutes |
  |---|---|---|---|---|---|
  | PromptChain (rewriter) | every text file, one audit prompt per file (keep / modify / delete, with a diagnosis), then one rebuild prompt; training score, no transcripts | both | 5.0 | 54.6k | 10.4 |
  | SkillOpt (rewriter) | transcripts and checker logs of passes and failures, three analyst rounds; edits `SKILL.md` only | both | 4.0 | 13.5k | 6.7 |
  | pi search (agentic) | one 5-minute session; may measure its edit once, and **the session is stopped right after that call** | one | 6.0 | 6.9k | 8.3 |
  | OPSD (agentic) | as pi search, after a teacher session that passes on at most 1,200 bytes: file paths, a label, score changes | one | 9.0 | 12.5k | 12.5 |
  | causal-Q (agentic) | one file, its training score and the checker's diagnostics; a scored trial rewrite, then a fresh one that does not reuse it | one | 8.7 | 19.6k | 14.5 |
  | No skill | nothing; one solve | – | 1.0 | – | 1.9 |

- **Gates.** Every arm needs a strict gain. pi search and OPSD need it on
  the training item *and* validation; causal-Q, SkillOpt and PromptChain on
  validation.
- **Replication.** Five runs per arm, task and start. GPT-5.5 is both
  optimizer and task agent throughout.

## Results

- **Split runs (Tables 2, 7, 9).** Held-out passes out of 10 per task, and
  final skills (of 5) that removed the planted rule:

  | Arm | Citation | Powerlifting | Offer letter | Total /30 |
  |---|---|---|---|---|
  | PromptChain | 8 (0 removed) | 10 (5) | 10 (5) | 28 |
  | SkillOpt | 7 (0) | 10 (5) | 8 (4) | 25 |
  | pi search | 6 (0) | 6 (3) | 4 (2) | 16 |
  | OPSD | 6 (0) | 8 (4) | 2 (1) | 16 |
  | causal-Q | 5 (0) | 10 (2, plus 3 softened) | 1 (0, plus 1 restated) | 16 |
  | No skill | 10 | 10 | 9 | 29 |

  Paper's tests: 28 vs 16 p = 0.0009; 25 vs 16 p = 0.025; best optimizer vs
  no skill, 28 vs 29, p = 1.00.
- **Where the rule broke the task** (powerlifting, offer letter): rewriters
  19/20 removed, pi search and OPSD pooled 10/20 (p = 0.0033), causal-Q
  2/10. The gate discarded no pi search or OPSD candidate that had removed
  the rule. The runs that failed never proposed removing it.
- **On citation no arm removed it.** The unrepaired skill already passed the
  one validation item in 24 of 25 runs, and in those a strict gain was
  impossible.
- **Original runs.** The starting skill passes in 152 of 200. One edit in
  200 runs was accepted. Arms end at 29–32 of 40 (all p ≥ 0.60).
  - Of 74 candidates from the blunt-instruction start, 40 dropped it:
    SkillOpt 14/14, pi search 15/15, OPSD 10/15, **PromptChain 1/15**,
    causal-Q 0/15. None was kept; all 75 final skills still carry it.
  - GPT-5.5 ignored the instruction in all 45 logged evaluations.
- **No skill, original items (Table 3).** GPT-5.5, GPT-6 Sol and GPT-6 Astra:
  5/5 on three tasks, 0/5 on PDF diff. GPT-5.1: 3/20, with thinking off.
- **Cost.** OPSD 28.1 minutes against pi search 11.1 in the original runs,
  longer in 8 of 8 task-and-start pairs, no extra pass. In the split runs
  the gap is 12.5 against 8.3.
- **SkillOpt's full recipe** on powerlifting: 10/10 held out, as with one
  epoch, at 24.5 minutes against 5.7.

## Critique / open questions

- **Was the 97% expected? Yes, from two design choices.**
  - *Task ceiling.* GPT-5.5 unaided is 5/5 on all three split tasks, and
    20/21 in the authors' own screen of the constructed items before the
    split runs. The intact curated skill passed 21/21. So the skill is worth
    about nothing here even when correct.
  - *A damaged start.* Every optimizer begins below the no-skill agent. On
    powerlifting and offer letter the planted skill passed 0 of 76 and 0 of
    86 evaluations. A perfect repair only gets back to the curated skill.
  - The intact curated skill is **not** an arm on the held-out items. The
    unrepaired skill's held-out pass rate appears only in fragments
    (powerlifting v6, 0 of 8), although the paper recommends reporting
    initial-skill rates.
- **H4 could not have been supported.** Even 30/30 against 29/30 gives
  p = 1.00. The no-skill arm would have had to score 24 or lower for a
  perfect optimizer to win (ours).
- **The task with room was dropped, and the skill didn't help there
  either.** PDF diff is 0/5 unaided. Its restructured but equivalent curated
  skill passed 3 of 25 at the start (ours, Table 8). So no task here is one
  where GPT-5.5 is known to gain from the curated skill. The authors say
  such tasks are needed.
- **Unit of replication.**
  - Each headline percentage is 30 tests from **15 runs on 3 tasks**. Both
    tests in a run share one final skill. On the two informative tasks they
    nearly always agree (Table 7). The paper admits its p-values are
    optimistic and that nothing is corrected for multiple comparisons.
  - Citation says nothing about repair, since no arm changed the rule there.
    Its 8, 7, 6, 6, 5 are repeat draws from skills that all still hold it.
    That leaves two tasks and 10 runs per arm.
  - By run on those two tasks, with an exact test stratified by task (ours,
    from Table 7): PromptChain against each agentic arm, p = 0.008–0.048.
    **SkillOpt against pi search p = 0.14, OPSD 0.11, causal-Q 0.05–0.21**
    (one causal-Q run passed one item of two). The PromptChain gap holds up
    before correction for six comparisons and mostly not after. The SkillOpt
    gap doesn't hold up.
  - With two or three tasks, no claim about tasks in general can be tested.
- **"Agentic search" is barely search here.** It is one round with one
  measurement, and the session ends when it measures. The agent can't react
  to a result, which is the point of the loop being tested. The authors
  built all three agentic arms. SkillOpt, filed as a "simple rewriter", is a
  published multi-round optimizer
  ([[literature/papers/yang2026skillopt]]).
- **Budgets are not matched, in a mixed direction.** The agentic arms got
  *more* evaluation calls (6–9 against 4–5) and mostly more minutes.
  PromptChain used 2.8–7.9 times their optimizer tokens (ours). Both
  rewriters trained on two items and the agentic arms on one. The body says
  time was not equalized; the one-item difference is only in Appendix C. The
  full-recipe check doesn't settle the budget question, because one epoch
  was already at 10/10.
- **The ranking flips with the kind of defect.** Given the blunt bad
  instruction, pi search dropped it in 15 of 15 candidates and PromptChain
  in 1 of 15. The gate hid this, since none was kept. One likely reason
  (ours): PromptChain sees the score but no transcripts, and the score was
  already a pass.
- **The wrong rule bound less inside the loop than in the check.** Run
  directly, the citation rule failed 10 of 10. Inside the split runs the
  same skill passed 79 of 108. The paper reports this and doesn't explain it.
- **Against the digest entry (item 9).**
  - Summary: **at** the text; every number is right. Missing: the held-out
    figures cover three tasks and 90 of the 375 runs, and 95% and 50% each
    pool two arms (SkillOpt alone 90%, causal-Q 20%).
  - Why: **above** the text. "Beats every optimizer" is 29 against 28 for
    PromptChain, p = 1.00. "Four tasks, near ceiling" is wrong for the
    fourth, which is at the floor (0/5). The fit with "short skills" is ours:
    skill length is never varied or reported.

## Trust signals

- **Credibility:** 3. Industry preprint with no code yet, unusually open
  about its own limits, with a headline stronger than its design.
  - For:
    - Full per-task tables, so the headline can be taken apart.
    - Planted rules checked against the verifier (69 verifier runs), and
      restatements reviewed by hand, not only by string match.
    - Shared p-value problem, checker flaws, weak citation binding and low
      headroom are all disclosed.
    - It reports a null against the authors' own three optimizers.
  - Against:
    - The abstract doesn't say that the 97% arm is the only one spared the
      planted rule.
    - Three self-built agentic arms at one round stand for a whole class.
    - No release, so prompts for PromptChain and pi search can't be compared.

## Follow-up

- **Relevance:** 4. Direct evidence for
  [[concepts/skill-library-lifecycle]] on what a strict-gain gate can't
  remove, plus a worked example for [[concepts/hce-evaluation]] of a
  comparison that could not be won. Not 5: it doesn't show whether
  optimization helps where a skill matters.
- **Checks to run if the artifacts appear.**
  - The intact curated skill and the unrepaired skill on the held-out items.
  - Equal training items and equal optimizer tokens for pi search and
    PromptChain, with several measurements per session.
  - Tasks the agent fails unaided and passes with the curated skill.
- **Candidates** (cited, not yet in the graph):
  - Li et al. 2026, SkillsBench (arXiv 2602.12670).
  - Ni et al. 2026, Trace2Skill (arXiv 2603.25158).
  - Patel et al. 2026, "The bitter lesson of tool calling" (arXiv
    2608.06370), same group.
