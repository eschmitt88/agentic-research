---
kind: paper
title: "CLS-RSI: Complementary Learning Systems for Recursive Self-Improving Agents"
authors: ["Ziyang Zhou", "Fangzhou Xie", "Ziqi Liu", "Moayad Aloqaily", "Kun Wang", "Yang Liu"]
institutions: ["Nanyang Technological University", "Huazhong University of Science and Technology", "Carnegie Mellon University", "United Arab Emirates University"]
year: 2026
venue: "arXiv 2612.35114 (cs.AI), v2 2026-12-22, preprint, 22 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.35114"
code_url: "https://github.com/Azhou0/CLS-RSI"    # method code, Apache 2.0; no run records or evolved harnesses in the file listing (2026-12-28)
citations: null
source: "raw/papers/zhou2026clsrsi.pdf"
added: "2026-12-28"
relevance: 3
credibility: 2
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/skill-library-lifecycle]]"
  - "[[concepts/pass-at-k]]"
  - "[[concepts/evolutionary-expansion]]"
tags: ["harness-evolution", "self-improvement", "skill-admission", "skill-consolidation", "paired-flips", "negative-flips", "regression-to-the-mean", "noninferiority", "noise-margin", "always-on-core", "scoped-skills", "complementary-learning-systems", "flashrsi", "published-baselines", "mismatched-test-sets", "single-run", "deepseek-v4.1-flash", "terminal-bench", "searchqa"]
---

# CLS-RSI: Complementary Learning Systems for Recursive Self-Improving Agents

## TL;DR

A loop that edits an agent's prompt, skills and code at two speeds. After
each batch, an edit is admitted if it fixes at least **one** more task than it
breaks. Every third batch, and at the end, skills are re-tested, pruned, and
some moved into the always-on prompt if held-out tasks hold up. The idea is
sound and the gates are clearly specified.

**The headline comparison is weaker than it looks.**

- The twelve rival scores are copied from another paper, and on two of the
  nine benchmarks the test sets differ. CLS-RSI is scored on 200 SWE-bench
  tasks and 53 OfficeQA tasks; the copied scores are all multiples of 1/30
  and 1/43 (our arithmetic). Table 1 does not say so.
- No score has an interval or a stated run count.
- "83.33% against 76.67%" on Terminal-Bench is 25 against 23 tasks of 30.

What holds up is the comparison with its own starting harness on the same
questions: on SearchQA 134 of 1,400 fixed and 25 broken (p.9).

Against today's two neighbours: its admission test is far looser than
[[literature/papers/radwan2026onus]] and its removal test far smaller than
[[literature/papers/zhang2026skill]]. It reports no false-accept rate.

## Claims

- A rising mean hides regressions. Twelve released harnesses evolved on
  SearchQA lose 9.1 points on yes/no questions of a shifted split while the
  overall score moves −0.4 (Table 8: 132 of 1,800 pairs).
- Probes picked by the old version's outcomes favour edits that do nothing,
  so a fast test must be followed by one on tasks chosen independently (Eq. 5).
- Only held-out tasks can show what an always-on rule does to inputs its
  skill never saw (Eq. 7).

## Methods

- **Wake.** A worker model proposes one edit per batch (4 tasks for QA, 8 for
  Terminal-Bench). The candidate runs on current failures plus sampled
  successes and is compared with the old version's **stored** scores. Text
  edits are credited only where an edited skill was loaded. Admit at net
  gain ≥ 1; code needs 8 points more.
- **Sleep.** Up to four new skills are each removed and replayed on at most
  eight past attempts. A skill is dropped unless removing it costs at least
  one task net, **or the worker keeps or merges it**. The worker's rewrite is
  then gated on development and recent tasks.
- **Consolidation.** Skills loaded on three or more solved tasks, and helping
  at least as often as harming, may become core rules.
- **Setup.** DeepSeek V4.1 Flash runs tasks, DeepSeek V4 Pro edits. Evolved on
  three benchmarks, tested frozen on six more.

## The gates beside Onus and PAWL

| | Onus (radwan2026onus) | PAWL (zhang2026skill) | CLS-RSI |
|---|---|---|---|
| To admit | Interval above 0 and sign-flip p < 0.025, so ≥ 6 differing pairs | Lower bound ≥ −0.15 after 60 probation tries | Net gain of 1 |
| Compared with | Fresh paired run of the old version | Estimated no-skill rate per task | Old version's stored scores |
| To remove | Not covered | Upper bound < 0; median 48 uses on clean labels | No loss of ≥ 1 task in ≤ 8 replays, unless the worker objects |
| Benefit of the doubt | Old version | The skill, once active | The edit going in, then the pruner |
| Error rate reported | 0.07% on resampled nulls | On planted harm | None |
| Held-out gain | None claimed | None (four intervals span 0) | Yes on QA, one harness each |

- **How often would a do-nothing edit pass the first gate?** With the paper's
  own noise rate (0.09) and pass rate (0.8), we get 21% for one failure and one
  success as probes, 36% for two and two, 55% for four and four. The crediting
  rule lowers this. The authors call the stage "a permissive filter" (p.6).
- **The "noise margin" barely acts.** Every run evolves on one source, where
  the paper notes the margin is implied by requiring no net loss (p.6). The
  released code confirms it. It matters only at the final step, where a core
  rewrite may lose up to one standard deviation if it uses no more tokens.
  So "lose no more than re-evaluation noise" describes that step.
- **On Terminal-Bench the held-out set is 15 tasks**, too few for a six-pair
  test unless a change alters 40% of them.

## Results

- **Main table (Table 1).** Mean of nine 77.11, best rival (RRSI) 68.35,
  starting harness 62.39. First on six (HotpotQA tied with ADAS).
- **What the margins are in tasks (our arithmetic; two-sided Fisher).**

  | Benchmark | CLS-RSI | Best rival | p |
  |---|---|---|---|
  | Terminal-Bench 2.0 | 25/30 | 23/30 | 0.75 |
  | DeepSearchQA | 37/50 | 29/50 | 0.14 |
  | OfficeQA Pro | 33/53 | 23/43 | 0.41, different sets |

- **Paired flips against the starting harness (Fig. 3b), fixed / broken.**
  SearchQA 9.6 / 1.8%, HotpotQA 13.7 / 5.0, NQ 14.3 / 1.3, TriviaQA 10.3 / 0.3,
  MuSiQue 17.5 / 2.5. Rerunning one harness moves about 3% each way.
- **Ablation (Table 2).** Terminal-Bench: wake only 22/30, sleep only 19/30,
  one sleep at the end 23/30, periodic sleep 25/30. HotpotQA: 58.67, 55.33,
  60.33, 67.67, against 59.00 for no evolution. On SearchQA one final sleep did
  best (84.93 against 84.21).
- **On Claude Code (Table 4)**, by change from its own start, it beats the best
  of twelve on two of six benchmarks, ties one and trails on three.
- **The Terminal-Bench run traced in Figure 7** admitted one edit in six
  batches. Its three skills were all retired, and one core rule remained.

## Critique / open questions

- **Different test sets, undisclosed where it matters.** The paper gives 170 of
  200 for SWE-bench (p.22), and the released `main.py` sets 200 and 53. Under
  Table 4 the authors warn that "only changes compare across blocks", since
  local runs use their own evaluation sets. Table 1 mixes the same two sources
  and ranks absolute scores.
- **The SWE-bench gain is small where it was paired.** On 48 tasks also run with
  the starting harness, the three evolved ones solve 36–39 against 34 (p.22).
  Table 1 implies +5 from a published 80.00.
- **Possibly more training tasks than the rivals.** CLS-RSI trains on 44
  Terminal-Bench tasks (p.20). The split file now in the FlashRSI repository,
  the baselines' source, lists 20. It may have changed since; not resolved.
- **Apparently single runs.** Every CLS-RSI score in Table 1 is a whole number of
  tasks, as one run gives, though App. D mentions three Terminal-Bench seeds.
  The batch-size sweep says "each point is a single run" (Fig. 4) and swings Terminal-Bench
  between 63 and 83%, about the size of every claimed effect there. The default
  batch sizes are those that score best on the test sets.
- **"Neither speed suffices by itself"** is one run per cell. Wake-only at
  HotpotQA (58.67) is below skills-only wake (64.33, Fig. 3c), which suggests
  run noise of several points.
- **Not decomposed.** The authors say they do not separate gains from
  overfitting and extra test-time compute (p.12). Evolved harnesses use about
  1.9 times the tokens per question (4.56k against 2.42k, Table 9).
- **Brain analogy.** It names the two stages; no result depends on it.

## Trust signals

- **Credibility:** 2. University groups with released code and exact
  hyperparameters would give 3. Lowered because the main table ranks scores
  from different test sets without saying so, with no run counts or intervals.
  The paired flips, the consistent-across-seeds case list and the statement of
  its own selection bias are done well.

## Follow-up

- **Relevance:** 3. A clear two-stage design for
  [[concepts/skill-library-lifecycle]], without evidence that settles it.
- **For this box (our inference).**
  - Worth taking: judge an edit by fixes and breaks, not the mean; keep a new
    rule scoped, and ask for held-out evidence before making it always-on.
  - Not worth taking: a one-task threshold, or stored scores as comparator.
    Rerun the old version on the probes.
- **Compare also** [[literature/papers/ding2026harnessdelta]], cited here for
  how much of harness-evolution gains is overfitting and test-time compute.
- **What would change this note:** all methods run locally on one set of test
  tasks, three or more runs each, and the first gate's false-accept rate.
- **Candidates** (cited, not in the graph): Jin et al. 2026 (FlashRSI,
  preprints.org 202612.1353), the source of the baseline numbers; Kang et al.
  2026 (Harness continual learning, arXiv 2608.19013).
