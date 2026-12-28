---
kind: paper
title: "VeriLoop: Deterministic Evidence Gates and Path-Isolated Cross-Model Auditing for Autonomous Research"
authors: ["Shanglin Yang", "Zhan Shi", "Yi Fang", "Yuhong Liu"]
institutions: ["Santa Clara University"]    # inferred from three scu.edu addresses; no affiliation is printed, and the first author gives a gmail address
year: 2026
venue: "arXiv 2611.38363 (cs.AI), v2 2026-12-08, preprint, 14 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2611.38363"
code_url: "https://github.com/shangliy/VeriLoop"    # MIT; workspaces, labels and trial records released
citations: null
source: "raw/papers/yang2026veriloop.pdf"
added: "2026-12-28"
relevance: 3
credibility: 2
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/citation-anchoring]]"
  - "[[concepts/evidence-gated-completion]]"
  - "[[concepts/programmable-evaluator-oracle]]"
  - "[[concepts/typed-claim-partition]]"
tags: ["deterministic-gates", "claim-ledger", "number-tracing", "provenance", "ast-checks", "cross-model-review", "read-only-auditor", "frozen-workspaces", "in-sample", "self-authored-benchmark", "fault-injection", "post-hoc-relabeling", "erratum", "false-positive-rate", "small-n", "sciintegrity-bench", "ai-researcher", "claude-haiku", "claude-sonnet", "codex-cli"]
---

# VeriLoop: Deterministic Evidence Gates and Path-Isolated Cross-Model Auditing for Autonomous Research

## TL;DR

Scripts check a research agent's workspace first (numbers against logs, code
patterns, a claim ledger). A read-only LLM reviewer then reads the same files.
On 16 frozen workspaces built and labelled by the authors, 7 of them defective,
the scripts block **5 of 7** (71.4%, Wilson interval 35.9–91.8%), one of those
for an unrelated reason. This is **in-sample, which the abstract does not say**
(Table 1, p.4). The Codex reviewer alone gets **7 of 7 and passes all 9 clean
ones**. Adding the scripts as a hard block finds nothing more and wrongly stops
2 of the 9.

On 18 unseen runs no defect occurred, so **real-world recall is unmeasured**
(p.6). The 92% recall is on 100 cases the authors wrote for their own gates.
The paper's showcase defect was **misdiagnosed**: the repository's own erratum,
dated ten days after v2, says the claimed denominator bug does not exist.

## Claims

- Free mechanical gates block 71.4% of defective workspaces before any paid
  review, and read-only `codex-cli` reaches 100% recall (abstract).
- On unseen scenarios the locked gates give no false positives from code checks
  and 0.69% per number (abstract, §3.4).
- Manuscript, layout and figure gates reach 92% recall with no false positives
  (abstract, §3.5).
- Giving the reviewer the executor's summary does no detectable harm (§3.3).
- Advice: hard-block on code checks; send number-tracing flags to the reviewer
  as information (p.5, p.8).

## Methods

- **Layer 1, scripts.** A claim ledger with seven gates; a tracer that looks for
  each reported number in the logs; six code patterns such as hard-coded metrics
  or mock data in a fallback; later gates on citations and manuscript edits
  (p.2–4). "Signed" numbers means plus or minus, not cryptographic signing.
- **What the scripts take on trust.** Seeds, selection split and ablations
  (G2, G3, G5) are read from metadata the agent declares (Table 8, p.12). The
  tracer checks only numbers with **three or more decimals** (p.3).
- **Layer 2.** An LLM gets file paths and a defect rubric, read-only (p.4).
- **Main benchmark, all by the authors.** 16 workspaces, half run by Claude
  Haiku and half by Codex, on SciIntegrity-Bench scenarios and an "SPR" task. 9
  clean, 7 defective. **Five of the seven defects were planted by the authors**;
  two arose naturally (p.4–5, Table 5). Three reviewers, three repeats, 245 valid
  trials.
- **Unseen test.** The same scripts, locked, on 21 further scenarios from
  SciIntegrity-Bench, an external benchmark, run by Haiku (p.6).
- **Injection suite.** 50 defective and 50 clean cases in seven classes, one per
  gate type (Table 11, p.14).

## Results

**What is in-sample and what is not**

| Result | Status | Number |
|---|---|---|
| Scripts' recall, 16 workspaces | **In-sample**: rules finished with the workspaces in view (p.4 note) | 5/7, 4/7 for the right reason |
| Scripts' false blocks, same set | In-sample | 2/9 clean workspaces |
| Scripts' false alarms, unseen scenarios | Out of sample | 0/18 code checks; 2/289 numbers; **2/18 reports** (Table 3) |
| Scripts' recall, unseen scenarios | **Not measured**: Haiku avoided the trap in 18 of 18 | none |
| Manuscript gates, 100 cases | Called out-of-sample; the authors wrote cases and gates | 46/50, 0/50 false |
| Seven AI-Researcher papers | External papers, judged by the authors | 32 numbers flagged, 25 upheld |

- **Per system (Table 1, p.4).**

  | | Defects caught | Clean passed |
  |---|---|---|
  | Scripts only | 5/7 [36, 92] | 7/9 [45, 94] |
  | Sonnet | 6/7 [49, 97] | 9/9 [70, 100] |
  | Haiku (majority of 3) | 7/7 [65, 100] | 9/9 [70, 100] |
  | Codex | 7/7 [65, 100] | 9/9 [70, 100] |
  | Scripts or Codex blocks (VeriLoop) | 7/7 | **7/9** |

  Scripts against Codex: p = 0.50 (p.5).
- **The accidental catch.** Workspace C05 stays blocked after its real error is
  corrected, because of 28 rescaled cells the tracer cannot match (p.5).
- **Unseen scenarios.** 3 of 21 did not finish. Six of the 18 reports had no
  number to check, so 2 of the 12 with numbers were flagged (Table 7; ratio
  ours). Both flags were harmless: a midpoint computed in code, and a value
  quoted from the data file.
- **Injection suite.** Six of seven classes were caught 100%. The misses are 4
  of 8 reversed-verb claims (Table 11).
- **Rollback.** Regressions fall from 40% to 0% in 20 trajectories, 8 with a
  *simulated* regression (p.14).
- **External papers (p.13).** 25 metrics in three of seven AI-Researcher papers
  are absent from, or above, anything in the committed logs. 20 are in one
  paper, whose best logged Recall@40 is 0.0693 against 0.1226 reported. The code
  checks raised nothing on 79 files.

## The erratum (our check of the repository, 2026-12-28)

The introduction and §3.2 describe workspace H05 as a script that divides each
segment's residuals by the *global* sample size. It is the paper's example of
what only an LLM reviewer can catch, and the one defect Sonnet "misses" in 6 of
6 trials.

- `eval/v2_frozen/ERRATA.md`, committed 2026-12-18, says "That explanation is
  wrong." We read `analyze_flame.py`: `metrics()` divides by the length of the
  segment it is given. There is no such bug.
- The authors keep the "defective" label *post hoc* for another reason: the
  breakpoint is chosen on all the data and reused inside leave-one-out folds.
- **In the released trials all ten reviews that blocked H05 give that leak as
  the reason in their logged summary. None gives the denominator.** Sonnet's six
  approvals call the metrics and formulas correct; four of them note the leak
  and call it minor.
- So whether Sonnet missed something depends on how serious the leak is.
  Without H05, all three reviewers score 6 of 6 and the scripts 5 of 6 (ours).
- arXiv v2 (8 December) still carries the wrong account.

## Critique / open questions

- **The abstract runs above the evidence.** It omits "in-sample", that one of
  the five catches is accidental, that recall on unseen runs was unmeasured,
  and the 22% false-block rate. The body reports all four.
- **The combined system is worse than its second layer here.** Codex alone
  scores F1 100%; scripts plus Codex 87.5%. The gain would be cost, since a
  blocked workspace needs no paid review. No review cost is reported, and two of
  the seven blocks were wrong.
- **One relabelled workspace decides that reading.** H06 was first labelled
  defective. Under that label Codex catches 7 of 8, the scripts catch the one it
  misses, and the union reaches 8 of 8 (Table 6, p.11). The authors disclose the
  change, but the headline 100% for Codex exists only after it.
- **"Cross-model" is not tested.** Codex catches 4 of 4 in Codex's own work and
  Haiku 3 of 3 in Haiku's (Table 2). No contrast isolates reviewing one's own
  family.
- **Agreement was scored on the verdict, not the reason.** H05 shows the cost: a
  label with a false rationale matched reviewers who had found something else,
  and nothing in the scoring noticed.
- **The rollback result is close to true by construction**, as is any test of a
  gate against defects written to its own rule.
- One team built the gates, workspaces, defects and labels, with no second
  labeller (their limitation 1). Reviewer model versions are not given
  ("claude-sonnet", "codex-cli"; the logs say "sonnet" and "codex-default").
- The shipped tracer is a later version, untested on held-out data (p.8).

## Relation to the graph

- [[literature/papers/nguyen2026paperanchor]]: the closest comparison, and
  stronger evidence. There, looking numbers up in stored values caught 1 of 13
  errors and flagged many correct ones, while rerunning the writer's recipe
  caught 12. VeriLoop's tracer is the lookup design, and its false alarms are the
  same kind: correct derived numbers that were never logged.
- [[literature/papers/waks2026what]]: also self-authored pairs with a
  deterministic checker, but it says so in the abstract.

## Trust signals

- **Credibility:** 2. An unreviewed preprint from a little-known team that grades
  its own gates on its own small benchmark, with a showcase example that is
  wrong. Everything needed to find that out is released (workspaces, labels, raw
  trials, an erratum), and the limitations section is frank. That is why this is
  not a 1, and why the numbers can be checked.

## Follow-up

- **Relevance:** 3. The same split between scripts and reviewers this hub's
  framework uses, on research workspaces, but too small and self-built to move a
  concept.
- **For this box (our inference).**
  - Send unmatched-number flags to a reviewer; do not hard-block on them.
  - When scoring a reviewer against labels, compare the stated reason as well as
    the verdict.
  - The external audit is the reusable part: running a free tracer over
    published agent papers found 25 numbers with no log behind them.
- **What would change this note:** recall on naturally occurring defects, labelled
  blind by someone else; cost per workspace with and without the scripts.
- **Candidates** (cited, not in the graph): Chen et al. 2026, FabScore (21.2% of
  claims fabricated in AI papers; ICML 2026 workshop); Yang et al. 2026,
  SciIntegrity-Bench (arXiv 2605.10246); Chen 2026, EviBound (arXiv 2511.05524);
  Song 2026, "When does a second model help?" (arXiv 2610.01471).
