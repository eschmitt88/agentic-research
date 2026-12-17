---
kind: candidates
source: lead
date: 2026-12-16
n_returned: 1
curated: 2026-12-17
---

# Carried lead — 2026-12-16

Named in the 12-15 harness-design session and listed only in `NOTES.md`, which no job reads as a queue. `/digest`
would skip it: it is out of the window, and its ID already appears in the repo. It is here so the nightly
`/curate` assesses it.

### 1. How Much of a Harness Does a Strong Agent Need for Autonomous ML Engineering?
- **URL:** https://arxiv.org/abs/2609.40303
- **Type:** paper (arXiv, 2026-09-30)
- **Authors:** 3
- **Relevance:** 5
- **Verified:** abstract (arXiv API)
- **Summary:** With an equal time budget and the same frontier model, open-source state-of-the-art ML-engineering
  harnesses show no advantage over a single session of a minimal coding agent with read, write and bash. Ablations
  are said to show that the extra layers become redundant.
- **Why:** It asks `harness-prescription`'s question on this hub's own setting, where the 12-15 cluster has only
  coding and general-agent evidence. At ingest, check which models and harnesses were compared, how many seeds, and
  whether a weaker model was tested.

## Curation

- 1 (2609.40303): ingested → brilliantov2026how. The fetched paper is the work described, and the abstract summary
  holds. The entry's three checks:
  - **Models and harnesses:** Kimi K3, GLM 5.2, DeepSeek V4 Flash and Gemma 4 31B, against MLEvolve, AiScientist,
    Arbor and ScienceFlow. No Claude, GPT or Gemini model.
  - **Seeds:** 3–4 per task at 24 h.
  - **Weaker model:** yes. With Gemma 4 31B, MLEvolve beat the single session by 10.5 percentile points. The abstract
    does not say so.
