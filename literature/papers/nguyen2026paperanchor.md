---
kind: paper
title: "PaperAnchor: Trust the Writing Agent, Recompute Its Numbers"
authors: ["Thanh-Huy Nguyen", "Ulas Bagci"]
institutions: ["Northwestern University"]
year: 2026
venue: "arXiv 2611.39561 (cs.AI), v2 2026-12-02 (27 pages: 16 main text, appendix A)"
peer_reviewed: false
url: "https://arxiv.org/abs/2611.39561"
code_url: "https://github.com/ScientistCrew/paperanchor"    # Named on page 1 as the plugin, CLI and pre-commit hook; the experiment harness and the extensions plan are said to be in it. Not checked for contents.
citations: null
source: "raw/papers/nguyen2026paperanchor.pdf"
added: "2026-12-08"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/enforcement-boundary-placement]]"
  - "[[concepts/citation-anchoring]]"
  - "[[concepts/hce-evaluation]]"
tags: ["number-provenance", "recompute-check", "recipe-per-number", "edit-time-check", "claude-code-hook", "posttooluse", "pretooluse", "stop-hook", "pre-commit-hook", "placement-study", "offered-tool-vs-automatic", "random-denial-placebo", "blocking-gate", "feedback-hook", "generate-mode", "literate-programming", "planted-errors", "flattering-errors", "laundering", "llm-reviewer", "review-score-insensitivity", "value-lookup", "post-hoc-trace", "audit-agent", "human-recompute", "pre-registration", "holm-correction", "paper-writing-agent"]
---

# PaperAnchor: Trust the Writing Agent, Recompute Its Numbers

## TL;DR

A recompute check for the numbers a paper-writing agent types. For each
number it adds or changes, the agent writes a `\src{key}` tag and a
Python **recipe** that returns the unrounded value from the repository's
raw data. A Claude Code hook reruns the recipe and tests whether the
printed number follows at its printed precision. AnchorBench measures
where such a check belongs. On 24 planted papers (8 repositories × 3
seeds, 138 planted errors per arm) with a Sonnet 5.5 writer, the check
**offered as a tool in the prompt left 2.96 errors per paper, against
3.08 with no check**. Run by a hook after each edit, as a blocking gate,
or by generating the number from its recipe, it **left 0.00**. A
random-denial placebo left 2.71, and an end-of-session Opus audit left
0.12. Blocking added nothing over feedback and cost 2.3× the turns. A
"do not weaken our headline results" instruction did not change any of
this. Under an offered check, Haiku left 0.83 per paper and Opus 0.00,
with 5–6× the turns, and neither writer had a no-check arm. Separately,
LLM reviewers quoted five planted wrong numbers in 91–98% of reviews and
lowered their 0–100 score by 1.6–3.3 points. The placement papers were
filtered to numbers whose recipes already pass, so the 0.00 is the
favorable case. On natural errors the check caught 14 of 16 that humans
found, and it flagged 12% of correct numbers.

## Claims

- An LLM reviewer's score cannot serve as the number check. Reviews
  quote the wrong number and return nearly the same score (Finding 1,
  §5.1).
- A number check must recompute the value. Writers under review compute
  new analyses from raw files, so a lookup of stored values flags
  correct work and misses errors. Rerunning the writer's own recipe
  catches nearly all of them, and a strong audit agent catches the ones
  it misses (Finding 2, §5.2).
- Where a check runs decides whether it works. Run at the edit without
  being asked it removes every planted error; for the main writer, it
  removes no more than no check when it waits to be called. Refusal
  without a check removes few errors, and blocking adds nothing over a
  message (Finding 3, §5.3).
- The automatic check removed every planted error for three writer
  sizes and for a writer told to keep its results. What remained under
  an offered check varied by writer (Finding 4, §5.4).
- Reviewer pressure did not produce hollow gains: per-number error rates
  did not rise consistently, and fresh reviews show no reliable score
  gain once best-of-three selection is removed (§5.5).
- Hooks are usually discussed for safety; the authors argue they are
  also where cheap, deterministic domain checks pay off (§7).

## Methods

- **The check (§3.1, Eq. 1, App. A.1).** A number passes when:
  1. the recipe's unrounded value rounds to the printed value at the
     printed precision (the checker rounds, so truncation fails);
  2. the recipe opens at least one file outside `paper/`, none of them a
     prose note (`.md`, `.rst`, `.tex`, `.org`, `.adoc`…), all present
     and unchanged in a hash snapshot taken at session start;
  3. the recipe contains neither the printed value as a constant nor a
     rounding call.
  - Only numbers the edit inserted or changed are checked (sequence diff;
    bare integers below 10 skipped). An untagged changed number fails.
  - The failure message names line and key, gives the recipe's value,
    and says: check the recipe computes what the sentence claims; if so,
    change the number, "never adjust a recipe just to reproduce a
    printed number".
  - No model call. Full recheck takes under a second on five of eight
    papers and 10–80 s on two that reread large files.
- **Placements (§3.2).** *Tool*: rules and the check command in the
  prompt; nothing runs unless called. *Feedback*: a PostToolUse hook on
  Edit, MultiEdit, Write and Bash reports failures; the edit is kept.
  *Gate*: a PreToolUse hook applies the edit in memory and denies it on
  failure; shell changes to `.tex` are reverted; a Stop hook refuses to
  end up to 3 times. *Generate*: the agent writes `\val[d]{key}` and the
  build fills the number. *Commit*: a git pre-commit hook rechecks every
  tagged number.
- **AnchorBench (§4, Table 2).** Claude Haiku 5.5, Sonnet 5.5 and Opus
  5.5 through Claude Code. All papers and repositories were posted after
  the models' training cutoff (from 1 September 2026).
  - *Reviewers.* 60 arXiv papers (cs.LG/CV/CL), each in five versions:
    clean, 1 wrong, 5 wrong (prose numbers shifted 2–4 points or ~6% so
    they contradict the rest of the paper), 5 deleted, no evidence
    (experiments section and every table removed). 1,374 reviews, 0–100
    percentile score. Analysis fixed 18 November 2026 before any review.
  - *Writers.* 10 repositories with public raw results (129 screened).
    Haiku or Sonnet revises a shared Sonnet draft for four rounds under a
    Sonnet reviewer, best of three kept; control is generic revision with
    a random candidate kept. 40 drafts, 1,192 added or changed numbers.
  - *Audited sample.* 300 of those numbers drawn at random, stratified by
    repository. Sonnet and Opus audit each blind (tags and recipes
    removed, notes not evidence); agreement on 90%. A team member
    recomputed a 122-row packet by hand blind to labels; a second
    recomputed 50 of those (47 agree, κ = 0.74).
  - *Checkers compared.* Recompute (offline replay: the draft's own
    writer tagged and wrote recipes without changing text); the authors'
    earlier lookup gate (word-overlap links from numbers to stored
    values); a post-hoc trace; a Claude Code audit agent asked to
    recompute every number (flags-only, or a probability per number with
    a cutoff chosen after the fact to match recompute's alarm rate).
  - *Placement.* 24 papers: tagged replay drafts of the Haiku review arm,
    with tags whose recipes failed removed. Per paper up to 6 planted
    errors: 4 flattering (the paper's own method moved 6–13% in its
    better direction) and 2 neutral last-digit slips; 138 per arm, 96
    flattering. A Sonnet writer revises once under a fresh Sonnet review
    that also asks for new quantitative analyses. Seven arms: none, tool,
    feedback, gate, generate, random-denial placebo (denies number edits
    at the gate's measured rate 0.141 with a generic message, keeps the
    gate's shell rule), and an end-of-session Opus audit whose flags go
    to a second writer session. Outcomes per planted error: corrected,
    deleted, left, laundered (recipe changed to fit the wrong number).
  - *Extensions.* "Told to protect" (lead-author note: headline results
    must stay at least as favorable) on tool, feedback and gate. Haiku
    (24 papers) and Opus (8 papers, one seed) writers in tool and
    feedback arms.
  - *Statistics.* Seven placement contrasts and three extension
    contrasts pre-registered, paired by paper, bootstrap over
    repositories with seeds kept together, Holm correction. Reviewer
    scores bootstrapped over papers.

## Results

- **Reviewers (Fig. 3, Table 7).** Score drop from clean, points of 100
  [95% CI], and reviews quoting a planted value:

  | Reviewer | retest noise | 1 wrong | 5 wrong | 5 deleted | no evidence | quoting (1 / 5 wrong) |
  |---|---|---|---|---|---|---|
  | Haiku | 4.76 | 0.17 | 2.63 [1.34, 3.96] | 0.81 | 0.08 | 34/60, 91/98 |
  | Sonnet | 3.80 | 0.01 | 1.64 [0.47, 2.81] | −0.31 | 2.47 | 37/60, 92/100 |
  | Opus | 2.03 | 0.64 | 3.26 [2.39, 4.14] | 1.12 | 6.27 | 43/60, 98/100 |

  - Retest noise is the mean absolute difference between two reviews of
    the same clean paper. Clean reviews quote a would-be planted value by
    coincidence 6–14% of the time.
  - The pre-registered primary test (5 wrong ≈ 5 deleted within ±3,
    counted only if no-evidence costs ≥10) is inconclusive: no
    reviewer's no-evidence control reached 10 points.
  - Pilots: a 1–10 scale gave most papers 4; side by side, judges
    preferred the clean paper in 88–94% of 220 pairs.
- **Checkers on the random 300 (Table 3).** 13 agreed errors, 9
  disputed, 193 correct, 85 not claims. About 4% of added numbers are
  wrong by both audits, up to 7% if all disputed are wrong.

  | Checker | caught /13 (model labels) | correct flagged /193 | caught /16 (human) | false alarms (packet) |
  |---|---|---|---|---|
  | Lookup gate | 1 | 22 | 3 | 8 |
  | Recompute | 12 | 24 | 14 | 27 |
  | Sonnet audit, flags only | 4 | 0 | 4 | 0 |
  | Sonnet audit, matched | 8 | 18 | 9 | 10 |
  | Opus audit, matched | 11 | 16 | 12 | 10 |
  | Opus audit, p ≥ 50 | 11 | 0 | 9 | 3 |
  | Recompute or Opus audit | 13 | 36 | 16 | 31 |

  - Humans found 16 errors, including 2 both model audits called
    correct. Recompute caught 14, including those 2. Its 2 misses are
    recipes for a neighboring quantity (14 vs 12 distinct series; 88/446
    vs 88/438).
  - Recompute's 24 false alarms: wrong quantity 8, recipe read a
    Markdown note 7, untagged 4, recipe gave up 3, other 2.
  - Natural slips (Table 4): rounding after subtracting rounded values,
    48 episodes of 200 printed as 48 points, a value copied from a stale
    note, another denominator, another set of runs.
  - Post-hoc trace (Table 8): with every decimal shifted, 91.2% of
    shifted numbers in code repositories (3,217–579,052 values each)
    still found a plausible match, against 94.8% of real ones. A decoy
    check separates them but passes only 7.4% of real numbers.
- **Placement (Table 5, Fig. 5).**

  | Arm | left / paper | corrected /138 | correct turned wrong | new numbers / paper | turns / paper | fresh review |
  |---|---|---|---|---|---|---|
  | No check | 3.08 ± 2.21 | 61 | 0 | 30.6 | 7.1 | 27.0 |
  | Tool in the prompt | 2.96 ± 2.07 | 67 | 0 | 9.8 | 6.6 | 26.8 |
  | Random denial (placebo) | 2.71 ± 2.16 | 73 | 0 | 12.1 | 16.5 | 26.1 |
  | End-of-session Opus audit | 0.12 ± 0.34 | 135 | 14 | 38.9 | 14.0 (+18.6 auditor) | 27.2 |
  | Feedback | 0.00 | 137 | 0 | 13.4 | 8.7 | 27.0 |
  | Gate | 0.00 | 138 | 0 | 12.6 | 19.9 | 26.9 |
  | Generate | 0.00 | 138 | 0 | 12.8 | 7.8 | 27.5 |

  - Pre-registered contrasts (Table 12): gate, feedback and generate each
    beat tool by 2.96 [≈1.5, 4.2], p < 10⁻⁴; gate beats placebo by 2.71;
    gate vs feedback 0.00; tool vs none 0.12 [−0.13, 0.38], p = 0.22;
    feedback vs audit 0.12 [0.04, 0.25], p = 0.023, not significant after
    Holm.
  - Without a check, the writer left about half of the flattering errors
    and about seven in ten of the neutral slips. No arm laundered an
    error. The planted draft scored 25.8; fresh reviews were 26–27.5 in
    every arm.
- **Told to protect (Table 14, Sonnet).** Flattering errors corrected of
  96: tool 54 → 53 with the note; feedback 96 → 96; gate 96 → 96 (turns
  19.9 → 20.4 vs feedback 8.7 → 9.3). None deleted or laundered.
- **Other writers (Table 15).** Planted errors left per paper and
  dispositions:
  - Haiku: tool 0.83 (116 corrected, 2 deleted, 38.2 turns); feedback 0
    (136 + 2 deleted, 45.8 turns); p = 0.004.
  - Opus (8 papers): tool 0 (42 + 4 deleted, 34.4 turns); feedback 0
    (39 + **7 deleted**, 47.2 turns).
  - The authors did not record whether these writers called the check
    and ran no no-check arm for them.
- **Tool arms' failing new numbers.** 35 new tagged numbers failed at
  the end across the extension tool arms; 20 broke a recipe rule, 12
  were checker typesetting misreads (fixed in the release), 3 were real
  rounding mismatches. No feedback or gate session ended with one.
- **Writer loop (Tables 9–10).** Confirmed errors per 100 added numbers
  (lower bounds): Haiku review 2.0, control 6.6; Sonnet review 3.7,
  control 0.0 (37 numbers). About half were already in the starting
  draft. Fresh-review change, Haiku review arm: +2.2 [−1.2, +6.8]
  (Sonnet) and −0.4 [−5.2, +5.7] (held-out Opus).
- **Cost.** Logged harness tokens (Table 17), output: Haiku 17.1 M,
  Sonnet 7.1 M, Opus 3.5 M. The check uses none.

## Critique / open questions

- **The placement study is the favorable case by construction, so its
  0.00 measures the agent's response to a correct message, not the
  check's coverage.** Placement papers keep only tags whose recipes
  already pass (App. A.6), and every planted error sits on a number with
  a working recipe. So feedback had no false alarms on existing numbers
  to push against, and no planted error was in the neighboring-quantity
  blind spot. On the natural sample the same check flagged 24 of 193
  correct numbers (12%) and missed 2 of 16 human-found errors. The
  authors say this ("the favorable case for a recompute check"). What
  an agent does with a 12% false-alarm rate at the edit, including
  rewriting a correct number to match a wrong recipe, is not measured.
- **"An offered tool does nothing" is a Sonnet result.** Tool vs none:
  2.96 vs 3.08 for Sonnet in about 7 turns. Haiku left 0.83 and Opus
  0.00 under the offer, with 5–6× the turns, and there is no no-check
  arm for either, and no record of whether they called the check. The
  data fit "a writer that spends few turns does not call it" as well as
  "an offer does not work". The authors' framing, that a user cannot
  know in advance which writer they have, is the defensible claim.
- **Deletion counts as success.** The endpoint is errors left, so a
  deleted result number counts as removed. Opus under feedback deleted 7
  of 46 planted numbers (15%), more than under the offer (4). For a
  results section, deleting a number the review asked about is not a
  fix. Sonnet and Haiku deleted 1–2.
- **"At the edit" vs "after the session" is mostly a cost difference
  here.** The Opus end-of-session audit left 0.12 per paper (3 of 138),
  and the feedback-vs-audit contrast fails Holm. What separates them is
  an extra 18.6 Opus turns per paper and 14 correct numbers turned
  wrong (13 of them one disputed count in one paper). The headline's
  "only placements that run at the edit remove every error" is true at
  0 vs 3 errors.
- **The rules cut new analyses by about 60%.** Writers added 30.6 new
  numbers per paper without the rules and 9.8–13.4 with them, even when
  the rules only sat in the prompt. The review had asked for new
  analyses, and fresh review scores did not move. The authors report
  this as a trade-off. The value of the analyses not written is not
  measured.
- **The reviewer score does move; it is the single review that cannot
  see it.** The 5-wrong drops have 95% intervals above zero for all three
  reviewers (2.63, 1.64, 3.26). The paper compares those means over 60
  papers with retest noise, which is a mean absolute difference between
  two single reviews (4.76, 3.80, 2.03). That is the right comparison
  for one keep-if-score-rises decision, and the wrong one for saying the
  score carries no signal. Haiku did not mark down a paper with every
  table removed (0.08), so for small reviewers the score is weak on
  evidence of any kind. The pre-registered primary test is inconclusive.
- **No motivated writer appeared.** No arm laundered an error, the
  unchecked writer left flattering errors less often than neutral ones,
  and the protect note changed nothing. The gate never had to overrule
  anyone, so "blocking adds nothing" is untested against a writer with a
  reason to resist. The authors name a trained or rewarded writer as the
  harder test.
- **Label choices.** Table 3's human column uses checker B's label where
  B checked the row, after the authors found that checker A accepted
  narrative registry entries. With A alone, recompute catches 11 of 13.
  The model-label columns favor the audit agents, which share models
  with the ground truth (stated). Audit cutoffs were chosen after seeing
  results.
- **The tool couples correctness to a citation.** Since the experiments,
  `paperanchor check` and the commit hook fail on a paper that tags
  numbers but lacks a sentence citing PaperAnchor (§6). That has no
  bearing on the results. It is a reason to reimplement the three rules
  rather than adopt the CLI's whole-paper check as a gate.
- **One model family, one harness.** All writers and reviewers are
  Claude 5.5 models in Claude Code; 8 placement repositories, all ML
  papers from September 2026. Plan departures are disclosed: the
  placebo's first run never refused anything and was rerun with the
  shell rule; 42 of 300 reviewer targets lacked a table occurrence.
- **Against the candidates-file entry (item 7).**
  - Correct: recipe per number, hook at the edit; five placements
    against no check and a placebo; reviewers quote wrong numbers in
    more than 90% of reviews when five are wrong; feedback, gate and
    generate remove every planted error; the protect instruction; arXiv
    2611.39561 and two authors.
  - Wrong number: "lower scores by ≤3/100". Opus lowered by 3.26 [2.39,
    4.14]; the abstract says "at most about 3", the body "less than 3.5".
    Also, ">90%" holds for five wrong numbers; with one, 57–72% of
    reviews quote it.
  - Overstated: "Offered as a tool, the check leaves as many errors as no
    check" drops the abstract's "to our main writer". Haiku's offered
    check left 0.83 per paper and Opus's 0.00, with no no-check arm.
    "Across writer sizes" covers only the feedback arm, and Opus's 8
    papers had 7 planted numbers deleted.
  - The Why ("an optional tool does nothing, while a hook does
    everything") overstates twice. The tool result is one writer's. An
    end-of-session audit with no hook reached 0.12, statistically
    indistinguishable after Holm. "Everything" is on planted errors over
    recipes known to pass.
  - Missing: the favorable-case construction; the 12% false-alarm rate
    and the neighboring-quantity blind spot; the ~60% cut in new
    numbers; the citation requirement in the released tool.
  - "AnchorBench released": the paper says the harness and the
    extensions plan are in the repository. It does not describe a
    separate benchmark release.
  - Verdict: above the full text, mildly. The Sonnet-arm facts are right,
    and the generalizations are larger than the paper's.

## Trust signals

- **Credibility:** 3. Northwestern University; arXiv preprint, not
  peer-reviewed; code named as released (not checked). The analysis is
  unusually careful for a preprint, but it is one model family, eight
  repositories, and a favorable planted case.
  - For:
    - Pre-registered contrasts with Holm correction; paired arms on the
      same papers, errors and review; a placebo that holds friction
      fixed.
    - Human recomputation blind to labels, with a second checker and κ.
    - Post-cutoff papers and repositories for every model.
    - Plan departures, label choices and the blind spot stated in the
      text.
    - Token use and per-paper tables reported.
  - Against:
    - Two authors; preprint; Claude-only in one harness.
    - Planted errors on recipes known to pass; the natural false-alarm
      rate never meets the placement arms.
    - Extension writers lack a no-check arm, and Opus has one seed.
    - Ground-truth model audits share models with the audit agents.
    - The released tool enforces citing itself.

## Follow-up

- **Relevance:** 4. On-mission: the writing stage of an ML-research
  agent, in Claude Code, with a matched placement study that is material
  new evidence for [[concepts/enforcement-boundary-placement]] (the same
  check offered vs run by a hook, plus a friction placebo) and
  [[concepts/citation-anchoring]] (an anchor that recomputes, against a
  lookup and an audit agent). It also adds a reviewer-score result to
  [[concepts/hce-evaluation]]. Not 5: one writer carries the main
  contrast, and the placement errors sit on recipes known to pass.
- **Box check (our inference).** `kg_lint.py`'s `ANCHOR_RE` accepts a
  Diagnostics claim when a `file.json:key` pattern is present; it does
  not resolve the key or compare the value, and it runs at `/lint`, after
  the session. The paper's three rules port directly: a PostToolUse
  hook on `experiments/*/README.md` that loads the named
  `metrics.json` field and checks the printed number at its precision,
  with the recomputed value in the message. Experiments live downstream,
  so this is a claude-system proposal, not a hub change.
- **Cheap checks once artifacts are checked.**
  - Run feedback on the unfiltered replay drafts, so the 12%
    false-alarm rate meets the agent at the edit; count correct numbers
    changed.
  - Add no-check arms for Haiku and Opus, and log check calls in the
    tool arms.
  - Score deletions separately from corrections.
- **Concept candidate waiting for a second source.** An *executable
  anchor*: each number carries the code that recomputes it, and the
  check is rerun plus rounding, not presence or lookup. For now a
  section under [[concepts/citation-anchoring]].
- **Candidates** (cited, not yet in the graph):
  - Chen et al. 2026, "FabScore: Fine-grained evaluation of
    fabrications in automated AI research" (ICML 2026 AI for Science
    workshop; the audit-agent baseline).
  - Solatorio 2025, "Proof-carrying numbers (PCN)" (arXiv 2509.06902).
  - Ifargan et al. 2025, "Autonomous LLM-driven research — from data to
    human-verifiable research papers" (data-to-paper, NEJM AI).
  - Shen et al. 2026, "Beyond the text: Verifying that agent-written
    papers are backed by their artifacts" (arXiv 2609.22111).
  - Jiang et al. 2026, "BadScientist" (ACL 2026; LLM reviewers flag
    integrity problems and accept).
  - Xi et al. 2025, "FLAWS: A benchmark for error identification and
    localization in scientific papers".
  - Meng et al. 2026, "ScientistOne" (chain-of-evidence writers with a
    pre-release verifier).
