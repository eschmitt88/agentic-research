---
kind: paper
title: "DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?"
authors: ["Dongyang Fan", "Alex Gronskiy", "JP Vasseur", "Besmira Nushi"]
institutions: ["NVIDIA", "EPFL"]
year: 2026
venue: "arXiv 2612.10884 (cs.LG), v1 2026-12-07, preprint (35 pages with appendix)"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.10884"
code_url: null    # The PDF names no repository. The arXiv comment (checked 2026-12-15) says "we will release the code base and tasks soon".
citations: null
source: "raw/papers/fan2026dejavubench.pdf"
added: "2026-12-15"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/pass-at-k]]"
  - "[[concepts/selective-memory-retrieval]]"
  - "[[concepts/programmable-evaluator-oracle]]"
  - "[[concepts/verified-memory-writes]]"
tags: [memory, benchmark, seed-variance, independent-sampling, stale-memory, verifier-feedback, self-improvement]
---

# DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?

## TL;DR

Two separate studies under one name. In the first, agents work through
streams of 447 to 1,000 related tasks, with or without memory, three runs
("seeds") per cell. In the second, agents retry one hard task up to 10
times, with or without memory, against 10 independent attempts.

**Streams.** Memory makes the result depend on the run. The standard
deviation across three seeds reaches 41 points with memory and 4.5
without. The case studies trace it to one early conclusion that is stored
and then reused on every similar task.

**Retries.** When the agent is told only pass or fail, memory beats
independent sampling in 9 of 24 cells, ties in 3 and loses in 12 (our
count). With the verifier's full output it wins 15 of 16. But the sampling
arm never gets that output, so those wins mix memory with feedback. The
arms match on attempts and on the verifier picking the winner. They do not
match on tokens, and there appears to be one run per cell.

## Claims

- "Memory makes outcomes path-dependent": seed standard deviations "of up
  to 41 points, versus at most 5 without memory".
- External memory "reduces exploration cost but does not consistently
  improve task success".
- "Retaining experience does not consistently outperform independent
  sampling"; the benefit depends on model capability and on the detail and
  frequency of verifier feedback.
- Agents reuse stored conclusions without checking scope or validity. They
  tolerate irrelevant notes but do not keep notes current.
- Repeated context compaction shows no systematic decline in pass rate.

## Methods

- **Cross-task streams (three suites).** Fixed task order, memory carried
  forward, no verifier feedback.

  | Suite | Scored tasks | Extra |
  |---|---|---|
  | DABStep | 447 data questions | none |
  | PolicyDesk (new) | 900 support tickets | 100 interruptions, policy changes at tasks 90, 300, 600, 800 |
  | APIArch (new) | 400 finance API tasks | 100 noise tasks, skills per task rise from 1–2 to 6–8 |

- **Cross-attempt retries (three suites).** SWE-Bench-Verified-Hard (SBV-Hard,
  45 tasks), SWE-Marathon (15 CPU-only tasks) and EdgeBench-Lite (10
  tasks, continuous score). Up to 10 attempts, stopping at the first pass.
- **Arms.**
  - *Control*: fresh session for each task.
  - *ICL*: one running conversation, compacted at 75% of the window.
  - *File store*: the agent writes markdown notes and may overwrite them.
  - *Mem0*: a small model (GPT-6-Luna) extracts facts, the harness injects
    the top 10, and old notes are never overwritten. Streams only.
- **Models.** Nine in total, never all on one suite: seven on the streams,
  five on SBV-Hard, six on SWE-Marathon, two on EdgeBench.
- **Feedback.** "Oracle" is the verifier's full output. "Binary" is pass or
  fail. On EdgeBench "binary" always says that the last attempt failed.
- **How sampling is matched.** The baseline is Best-of-10: ten independent
  attempts, and a task counts if any passes the verifier.
  - Matched: the number of attempts, and the selector. The verifier picks
    the winner in every arm, so this is pass@10, not a deployable vote.
  - Not matched: tokens. With binary feedback, memory used 0.3 to 7.8 times
    the tokens of sampling (our ratios, Fig. 12 and Table 9).
  - Not matched in the oracle arms: feedback.
- **Seeds.** Three per stream cell (42, 43, 44; Tables 5–7). None is stated
  for the retry suites. Endpoints are whole tasks out of 45 or 15, no
  spread is given, and EdgeBench control lists 100 submissions for 10 tasks
  × 10 attempts. We read that as one run per cell.
- **Memory audit.** Opus-5.5 labels each read and write as helpful, neutral
  or harmful. No check of the judge is reported.

## Results

- **Retries: solved tasks after 10 attempts.** Counts are ours, from the
  endpoints and marker positions of Figs. 6 and 7.

  | SBV-Hard (of 45) | Sampling | File, binary | ICL, binary |
  |---|---|---|---|
  | Sonnet 5.5 | 35 | 38 | 42 |
  | GPT-6.1-Sol | 31 | 38 | 38 |
  | GPT-6-Luna | 25 | 25 | 24 |
  | Qwen3.8-27B | 26 | 24 | 24 |
  | Nemotron-3.5 | 24 | 19 | 17 |

  | SWE-Marathon (of 15) | Sampling | File, binary | ICL, binary | File, oracle | ICL, oracle |
  |---|---|---|---|---|---|
  | GPT-6-Luna | 1 | 1 | 3 | 4 | 4 |
  | GPT-6.1-Sol | 9 | 7 | 8 | 11 | 12 |
  | GPT-6-Astra | 7 | 7 | 8 | 12 | 12 |
  | Haiku 5.5 | 8 | 4 | 5 | 8 | 9 |
  | Sonnet 5.5 | 8 | 7 | 6 | 12 | 13 |
  | Opus 5.5 | 8 | 9 | 7 | 14 | 14 |

- **EdgeBench, ten attempts, mean best score (Fig. 8).**

  | | Sampling | Feedback, no memory | File, binary | File, oracle | ICL, oracle |
  |---|---|---|---|---|---|
  | GPT-6.1-Sol | 65.1 | 71.9 | 71.0 | 73.4 | 73.9 |
  | Sonnet 5.5 | 49.4 | 57.9 | 53.8 | 52.4 | 50.2 |

- **Memory against sampling, all cells (our count of win / tie / loss).**

  | | File store | ICL | Both |
  |---|---|---|---|
  | Binary feedback | 5 / 3 / 5 | 4 / 0 / 7 | 9 / 3 / 12 |
  | Oracle feedback | 7 / 1 / 0 | 8 / 0 / 0 | 15 / 1 / 0 |

- **Streams: memory against control.** 63 cells (7 models × 3 suites × 3
  memory arms). The mean is higher in 38 and lower in 25. The difference
  exceeds 2.8 standard errors in 31, and 23 of those favour memory (our
  rough screen, uncorrected).
  - The file store is higher on PolicyDesk for all seven models and lower
    on APIArch for five of seven.
  - ICL is the extreme arm on APIArch: Sonnet 57.9 → 98.6, Nemotron 44.1 →
    14.3.
- **Seed standard deviation over the 21 model-suite cells (ours, from
  Tables 5–7).**

  | Arm | Median | Max | Cells above 10 points |
  |---|---|---|---|
  | Control | 1.2 | 4.5 | 0 |
  | ICL | 3.0 | 27.5 | 5 |
  | Mem0 | 5.5 | 25.0 | 3 |
  | File store | 7.8 | 41.0 | 10 |

- **Where the variance comes from.** On four task families the pass rate is
  shown per seed. Three file-store examples (seeds 42 / 43 / 44):
  - DABStep total fees (45 tasks): 0 / 98 / 100%. Seed 42 averaged the
    matching rules on the first task and repeated that from its notes.
  - DABStep applicable fee IDs (45 tasks): 0 / 100 / 56%.
  - APIArch history rebate (88 tasks): 0 / 0 / 80%. Only seed 44 probed the
    API before storing the formula.
  - Control on the same families: 7–11%, 91–93%, 41–55%.
  - The APIArch case is Sonnet 5.5. The DABStep tables do not name the
    model.
- **Policy changes (Fig. 4, EU refunds on PolicyDesk, Sonnet 5.5).** The
  rule flips at task 90 and flips back at task 600. Passes per stretch,
  counted from the figure's vector marks (they reproduce the printed
  totals):

  | Arm, seed | Before (8) | Flipped (63) | Flipped back (54) |
  |---|---|---|---|
  | Control 42 / 43 / 44 | 4 / 6 / 5 | 51 / 50 / 44 | 25 / 28 / 32 |
  | ICL, each seed | 0 | 63 | 0 |
  | File 42 | 8 | 0 | 54 |
  | File 43 | 8 | 62 | 54 |
  | File 44 | 6 | 0 | 54 |
  | Mem0 42 / 43 / 44 | 5 / 3 / 6 | 31 / 63 / 42 | 28 / 26 / 6 |

  File seed 43 had stored a procedure: "ALWAYS try refund first for EU;
  fall back to credit note only if it raises". DeepSeek's file store also
  falls to about a third between the changes and recovers afterwards, while
  its control and Mem0 stay near 1.0 (Fig. 10, read by eye).
- **Noise did no visible harm.** Noise notes were read at the next core task
  on 64% of PolicyDesk boundaries. The authors found no failure caused by
  them.
- **Cost.** Input and output tokens are both at or below control in 15 of 21
  file-store cells, 16 of 21 Mem0 cells and 3 of 21 ICL cells (our count).
  Mem0's extractor tokens are left out.
- **What helpful notes do on SWE-Marathon.** Over 80% of helpful reads
  restore earlier work. Opus saves artifacts it can copy back.

## Critique / open questions

- **The two headline findings come from different experiments.** Seed
  variance is measured on the streams, which have no resampling baseline.
  The sampling comparison is on the retry suites, which report no seeds. So
  the paper never shows how much of a memory-against-sampling gap is run
  noise.
- **Most retry gaps are small for one run.**
  - Unpaired Fisher tests (ours) put only the two Opus oracle cells below
    0.05 (14 against 8 of 15, p = 0.035), out of 34 and uncorrected.
  - At attempt 1 no arm has any experience yet. Still, the five
    SWE-Marathon arms differ by up to 3 of 15 tasks (Haiku and Astra, 2 to
    5). With binary feedback, 11 of the 12 endpoint gaps are 3 tasks or
    fewer. The file-store arm's prompt does carry memory instructions at
    attempt 1, so this is not a pure rerun.
- **Some wins are bought with tokens.** Sonnet's file store on SBV-Hard
  gains 3 tasks at 7.7 times the tokens (3.08M against 401k). Astra's ICL
  gains one at 7.8 times. The cleanest win is GPT-6.1-Sol's file store on
  SBV-Hard: 38 against 31 at 0.97 times the tokens.
- **The oracle wins lack their control.** Only EdgeBench has a feedback
  arm without memory. There, adding memory to the same feedback gives +1.5
  and +2.0 for GPT-6.1-Sol, and −5.5 and −7.7 for Sonnet. The conclusion
  does say that memory must be separated from "additional verifier feedback
  and computation". The SWE-Marathon comparison does not do it.
- **Oracle feedback comes from the tests that score the run.** There is no
  held-out score, so part of the gain may be fitting to those tests.
- **"Memory" includes saved work.** The workspace is reset between attempts
  but the notes directory is not, and agents store work products there. A
  memory arm can continue a multi-hour project while sampling starts over.
  That is useful, but it is not learning from failure.
- **No arm is shown revising its rule.** ICL and file seeds 42 and 44 behave
  as if they held one rule for the whole stream. They are right when the
  policy matches it. The recovery after task 600 is the old rule becoming
  true again (our reading of Fig. 4).
- **The stale-note evidence is narrow.** It is one rule, shown per seed for
  one model. No before-and-after pass rate is given for the other changes,
  or for the suite as a whole. The file store still has a higher mean than
  control on PolicyDesk for every model.
- **The prompt already warned against this.** The memory instructions say to
  "re-verify specific details before building on them" and to "correct or
  delete wrong ones". There is no arm without that text.
- **"Because runs retain different lessons" is shown on case studies.** The
  body says they "suggest one explanation". For two of the Mem0 cases the
  tables say that the cause is not established.
- **Leaks were found during the study.** Rewards appeared in the agent's
  context in 45 of 54 file-memory runs until the authors masked the store's
  git history. The paper does not say that every reported run came after
  the fixes.
- **Unstated averaging.** On SBV-Hard the sampling curve has fractional task
  counts for four of five models, so it looks averaged over attempt orders.
  The memory curves are single sequences. Endpoints are unaffected.
- **Against the digest entry (item 16).**
  - Summary: slightly below the entry. The main findings are right. Three
    scopes are wrong. The 6–35M new tokens per run belong to the cross-task
    streams, not to all six suites (abstract). Policy changes exist in one
    suite, PolicyDesk (Section 3.1). No suite runs all nine models.
  - Why: below the entry. "Matched-sampling control" holds for attempts and
    selector, not for tokens or feedback. "At scale" does not fit 45, 15 and
    10 tasks with one run each. Seed variance is a finding of its own, but
    it comes from the other experiment. "Code not yet released" is right.

## Trust signals

- **Credibility:** 3. NVIDIA and EPFL preprint with a large run matrix and
  no code or tasks yet.
  - For:
    - Three seeds on every stream cell, with standard deviations and
      per-seed case tables.
    - Candid reporting of the cheating and leaks found on the way.
    - Null and negative results are the headline.
  - Against:
    - No seeds, intervals or tests on the retry suites, which carry the
      sampling claim.
    - The oracle arms change two things at once.
    - The LLM judge behind the memory audit is not validated.

## Follow-up

- **Relevance:** 4. It compares memory with verifier-picked sampling on seven
  models across three suites, and it shows run-level lock-in with per-seed
  evidence. It changes what [[concepts/pass-at-k]] should count for agents
  with memory. Not 5: the sampling half is too small to settle its own
  question.
- **Checks to run when the code appears.**
  - Sampling with oracle feedback but no notes, on SWE-Marathon.
  - Paired per-task outcomes and at least three runs per retry cell.
  - Pass rate in the 50 tasks after each policy change, per arm.
  - File store with and without the "re-verify" text.
- **Candidates** (cited, not yet in the graph):
  - Zhang et al. 2026, "Useful memories become faulty when continuously
    updated by LLMs" (arXiv 2605.12978).
  - Asawa et al. 2026, "Continual Learning Bench" (arXiv 2606.05661).
  - Hu, Long, Wang 2026, "When continual learning moves to memory" (arXiv
    2604.27003).
