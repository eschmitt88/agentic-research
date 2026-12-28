---
kind: candidates
source: digest
date: 2026-12-28
topic: "Leads from outside the digest window"
n_returned: 4
curated: 2026-12-28
---

# Standing leads — 2026-12-28

Two leads carried in NOTES.md with no open candidates file, and two older papers the 2026-12-28 web searches surfaced
that have no note here. All four entries are written from arXiv abstracts.

## 1. Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?

- url: https://arxiv.org/abs/2602.11988
- type: paper (arXiv, 2026-02-12, v3; 5 authors)
- summary: Across models and agents, context files do not generally improve task success and raise inference cost by over
  20% on average. Their instructions are followed, but repository overviews do not help.
- reason: Five notes here already cite it. Bears on `constraint-pinning`, `intent-level-briefing` and
  `harness-prescription`.
- verified: page

## 2. VeriLoop: Deterministic Evidence Gates and Path-Isolated Cross-Model Auditing for Autonomous Research

- url: https://arxiv.org/abs/2611.38363
- type: paper (arXiv, 2026-11-27, v2; 4 authors)
- summary: A claim ledger, signed numbers and code checks run before any paid review. On sixteen frozen workspaces the
  free gates block 71.4% of the defective ones (in-sample), and a read-only reviewer from another model finds the rest.
- reason: The same split between scripts and reviewers that this framework uses. Bears on `citation-anchoring` and
  `evidence-gated-completion`. Small, and partly in-sample.
- verified: page

## 3. The Harness Effect: How Orchestration Design Sets the Token Economics of Enterprise Agentic AI

- url: https://arxiv.org/abs/2607.06906
- type: paper (arXiv, 2026-07-08, v2; 31 authors)
- summary: Swaps only the orchestration layer over 22 tasks and six models. Cost per task falls 41% with quality about
  level (0.78 to 0.81), and quality gains track a model's baseline strength (r = 0.99, n = 6).
- reason: Claims stronger models gain more from a harness, against the trend in `harness-prescription`. A vendor testing
  its own product on 22 tasks.
- verified: page

## 4. Suggested Change Is a Separate Test for Memory-Retirement Gates

- url: https://arxiv.org/abs/2610.15710
- type: paper (arXiv, 2026-10-11, v2; 2 authors)
- summary: A gate that decides whether to delete a stored fact retires 39.2% of claims whose change is only hinted at. A
  prompt written from an explicit contract cuts this to 15.5%, at a detection cost over the preregistered budget.
- reason: Declined "for now" on 2026-12-15, to be re-checked. Bears on `verified-memory-writes`. The human-labelled part is
  25 hints.
- verified: page

## Curation

2026-12-28, by the digest run itself (agency max; verdict slow for the busy GPU only). Read in full by a subagent,
one paper at a time.

1. 2602.11988: ingested → gloaguen2026evaluating. At the text on success, slightly above on cost. One note here
   misquoted it (mcmillan2026instruction, corrected).
2. 2611.38363: ingested → yang2026veriloop. Above. This entry was wrong twice: the reviewer alone finds all seven
   defects, not "the rest", and "signed" numbers means plus or minus. The authors built the workspaces and labels, and
   the released errata says the showcase defect does not exist.
3. 2607.06906: ingested → ali2026the. Above. It does not contradict `harness-prescription` as this entry said: both
   arms are heavy harnesses. 32 authors, not 31.
4. 2610.15710: ingested → chen2026suggested. At the text. Omits that the better gate missed its own limit on held-out
   data.
