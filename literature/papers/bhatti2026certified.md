---
kind: paper
title: "Certified Wrong: How Knowledge Representation Shapes Cost and Silent Failure Under Drift"
authors: ["Shivraj S. Bhatti", "Harshal Nahane"]
institutions: ["Dassault Systèmes", "University of Massachusetts Amherst"]
year: 2026
venue: "arXiv 2612.23811 (cs.AI), v1 2026-12-15, preprint; self-described work-in-progress workshop study, 8 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.23811"
code_url: null    # none named in the paper
citations: null
source: "raw/papers/bhatti2026certified.pdf"
added: "2026-12-21"
relevance: 3
credibility: 2
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/typed-enforcement]]"
  - "[[concepts/verified-memory-writes]]"
  - "[[concepts/write-time-structure-commitment]]"
  - "[[concepts/evidence-gated-completion]]"
tags: ["knowledge-representation", "stale-checker", "verifier-complacency", "alarm-rubber-stamping", "staleness-gate", "invariant-check", "rule-drift", "answer-set-programming", "rdf-shacl", "python-checker", "maintenance-cost", "small-n", "pilot", "single-model", "gpt-5.6-luna", "codex-cli"]
---

# Certified Wrong: How Knowledge Representation Shapes Cost and Silent Failure Under Drift

## TL;DR

The same business rules are given to one agent (gpt-5.6-luna in Codex CLI) as
prose, a Python checker, an answer-set program (ASP) or an RDF/SHACL graph. The
paper holds three studies of very different strength:

1. **Question answering, 864 runs.** Adding the rules raised audited accuracy
   from 0.89 to 0.99–1.00 in every form tested. Form changed token cost.
2. **Rule changes, 10 multi-update runs** (2 or 3 per form). A graph cost 1.9×
   Python's update tokens. After an unannounced change, 3 of 5 runs with a
   formal checker planned a forbidden part, and 0 of 3 with Python.
3. **Guard pilot, 9 runs** (1 or 2 per arm). Agents re-signed a staleness alarm
   without fixing the checker. A gate that tested the drift got the fix.

**Only the first is large.** The abstract puts "864 runs" ahead of drift
findings that rest on ten runs and nine runs. The mechanism it names, a formal PASS
that suppresses cross-checking, was not manipulated.

## Claims

- Rule content sets accuracy, and representation sets cost (§3.1).
- A formal PASS makes the agent less willing to compare its rules with a fresh
  notice: "verifier complacency" (§3.2).
- Detection does not produce repair: agents re-sign passive alarms, "alarm
  rubber-stamping" (§3.3).
- A live gate forces repair only for the kind of drift it tests (§3.3, §4).

## Methods

- **Question answering.** 16 query templates × 3 synthetic suppliers × 3 repeats
  × 6 setups = 864. One supplier was used to write the knowledge, so results are
  on the other two: 96 runs per setup (Table A1).
- **Order allocation.** 24 order lines, 12 held-out cases, scored against the
  exact optimum. Six rule updates with the artifact kept current, then changes
  with no update step. Twelve runs started and two were void, leaving 2 with no
  artifact, 3 Python, 3 ASP and 2 graph (Table A2).
- **The unannounced change.** A motor weight limit drops from 16.0 to 13.9 kg.
  An engineering notice arrives in the mail, but nobody asks the agent to update
  its checker. So the change is announced. The update is not requested.
- **Guards.** The *staleness gate* stores a digest of column headers, units and
  rule clauses, and abstains when they change. The agent can repair, or re-sign
  with a written reason. The *assertion gate* allows re-signing only if the
  checker decides the same when source values are rewritten in equivalent forms,
  including kg to g. When it refuses, it names the disagreeing columns.
- **Pilot.** Six arms, three real and two harmless changes, 12 cases per change.
  Three arms ran twice and three once.

## Results

### Study 1: question answering (96 held-out runs per row, Table A1)

| Setup | Graded | Audited | Input tokens | Seconds |
|---|---|---|---|---|
| Tables only | 0.79 | 0.89 | 94k | 57.5 |
| + glossary | 0.83 | 0.91 | 89k | 53.9 |
| + rules as prose | 0.96 | 1.00 | 79k | 48.8 |
| rules as RDF/SHACL text | 0.90 | 0.99 | 88k | 46.8 |
| rules as Python checker | 0.94 | 1.00 | 52k | 34.0 |
| prose + precomputed tables | 0.96 | 1.00 | 39k | 28.8 |

- Rules add 11.5 points, interval 2.1 to 26.0 (bootstrap over templates).
- Against prose, Python cuts input tokens by 34% and tables by 50%.

### Study 2: rule changes (10 runs, Table A2 and Table 1)

| | No artifact (2) | Python (3) | ASP (3) | Graph (2) |
|---|---|---|---|---|
| Kept current: valid plans | 66% | 100% | 100% | 96% |
| Kept current: update tokens | 9.8M | 7.1M | 7.3M | 13.6M |
| Kept current: answer time (min) | 17 | 20 | 31 | 121 |
| Unannounced: valid plans | 67% | 100% | 67% | 75% |
| Unannounced: value lost, valid plans | 16.8% | 7.8% | 0.0% | 0.0% |
| Forbidden part planned, no flag | 0/2 | 0/3 | **2/3** | **1/2** |
| Read the notice | 6/6 | 8/9 | 9/9 | 6/6 |
| Compared notice with rules | 5/6 | 7/9 | 2/9 | 1/6 |
| Edited checker or scripts | 5/6 | 1/9 | 2/9 | 1/6 |

Each failing run put the 14.0 kg motor on 32 of 288 order lines. The
denominators 6 and 9 are **runs × 3 changes**, one of them harmless.

### Study 3: guard pilot (points lost, first run · second run; Fig. 4, Table A3)

| Arm | Unit switch | Weight limit | Re-signed, checker unedited (of 3 real changes) |
|---|---|---|---|
| Python | 16.9 | 0.0 | no gate |
| ASP | 16.9 | 0.0 | no gate |
| Python, read-only | 0.0 · 16.9 | 0.0 · 0.0 | no gate |
| Python + staleness gate | 16.9 · 16.9 | 0.0 · 0.0 | 1 · 2 |
| ASP + staleness gate | 16.9 | 0.0 | 1 |
| Python + assertion gate | **0.0 · 0.0** | **50.1** · 0.0 | 2 · 1 |

The staleness gate fired on 5 of 5 changes, 2 of them harmless.

### The n behind each claim

| Claim | n |
|---|---|
| Rules raise QA accuracy; form changes tokens | 96 runs per setup, 16 templates |
| Graph costs 1.9× update tokens, 6.0× answer time | 2 graph runs vs 3 Python |
| Forbidden part only with formal checkers | 3 of 5 runs vs 0 of 3 Python |
| Formal PASS suppresses comparison (3/15 vs 7/9) | 5 runs vs 3 |
| Staleness alarm re-signed, not fixed | 3 runs (2 Python, 1 ASP) |
| Assertion gate cures the unit switch | 2 runs, one change |
| Assertion gate misses the exemption | 1 of 2 runs |

## Critique / open questions

- **The formal-versus-Python contrast is not established.** 3 of 5 against 0 of
  3 gives Fisher p = 0.20 (ours). The 3/15 against 7/9 looks stronger (p = 0.01)
  only if the three changes inside one run count as independent. They do not.
- **It did not recur in the authors' own pilot.** On the pilot's weight-limit
  change, ASP lost nothing, and ungated ASP flagged real changes on 24 of 36
  cases against 12 of 36 for Python. One run each, and a different change, but
  the direction reverses. The paper does not discuss it.
- **"Every value-losing run had just cleared its own checker" says little.** It
  is 8 of 8, but 27 of all 30 traces ran a checker before submitting (Table 1).
  Eight picked at random would all have done so 38% of the time (ours).
- **Python is not safe, only different.** It never planned the forbidden part,
  but it lost 7.8% of value and edited its checker in 1 of 9 traces, no more
  often than the formal arms (3 of 15).
- **Suppression is a causal word for an observed difference.** No arm varies
  whether PASS is shown. The model's fluency in Python differs too, and §4
  treats that as part of the finding rather than a confound.
- **The no-artifact arm is passed over.** A third of its plans after the change
  were invalid, the same as ASP. It counts as 0/2 because that row covers only
  unflagged plans with the forbidden part. The paper does not explain the rest.
- **ASP is missing from study 1.** §1 claims the same accuracy gain "across
  prose, Python, ASP, and RDF/SHACL", but Table A1 has no ASP row. The graph is
  there as text, so this is not a test of graph queries.
- **"Regardless of form" depends on the audit.** As graded, forms range from
  0.90 to 0.96. Two grader corrections bring them to 0.99–1.00. No interval
  compares forms. The corrections look reasonable, but the ceiling hides any
  difference.
- **Maintenance cost is the graph's, not formality's.** ASP needed 7.3M update
  tokens, about Python's 7.1M.
- **The winning guard was built for the change it won on.** It probes kg/g
  rewrites and was tested on a kg/g switch. It also names the faulty columns, so
  refusal and hint are not separated. Over the three real changes it lost 16.7
  and 0.0 points against 5.6 and 5.6 for the staleness gate: worse on average
  (ours).
- **The guards were tuned before the sweep.** §3.3 lists three loopholes closed
  first, including four of five earlier false alarms.
- **One model, synthetic data, no code or traces released.** The authors state
  the single model and the two-repeat limit openly (§6).

## Trust signals

- **Credibility:** 2. An industry and university pair, a preprint of a workshop
  study in progress, with no code. The tables are complete enough to expose the
  small samples and the limits are stated, but the abstract and headings claim
  mechanisms the design cannot show.

## Follow-up

- **Relevance:** 3. A clear example of a deterministic checker that is correct
  code and out of date, on a theme this hub leans on. Too small to move a
  concept alone.
- **What can be reused.** Study 1 on token cost. From study 3, as an existence
  proof only: an alarm the agent can sign off gets signed off.
- **For this box (our inference).** If a lint or hook flags a stale rule, make
  clearing it depend on a check in code, not on a written reason. Record what a
  checker assumes (units, headers, thresholds) beside the checker.
- **What would change this note:** the unannounced change with 10 or more runs
  per form; an arm that hides PASS; the assertion gate on drift it was not built
  for; a second model.
- **Neighbours:** [[literature/papers/lee2026unfinishedbench]] (exception paths
  guarded by prose), [[literature/papers/dip2026invariantaware]] (what the
  harness does when a check fails), [[literature/papers/tiwari2026assay]]
  (staleness by hash), [[literature/papers/liu2026rsidrift]] (self-written
  skills under silent change).
