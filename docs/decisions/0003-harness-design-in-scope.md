# 0003 — Harness design is in scope

- **Date:** 2026-12-15
- **Status:** accepted (Eric's decision)

## Context

The scope line covered research agents and ruled out pure
software-engineering agents unless they inform research-agent architecture.
On 2026-12-08 `/curate` declined three harness studies under it: Freehand
(2612.02442), HarnessTax (2612.05657) and Model or Scaffold? (2611.41619).
The 12-07 digest had named harness studies the week's second-largest topic.

## Decision

Harness design is in scope: how much strategy, execution limits and memory
handling a harness should prescribe versus leave to the model, and how that
changes with model strength. The evidence may come from coding-agent or
general-agent benchmarks, if it bears on running autonomous agents.

The reason is not a plan to change harness. The box stays on Claude Code. It
is, in Eric's words, "a telling research finding" about how strong agents
ought to be run.

## Consequences

- `/ingest` scores relevance against the new line, so a harness study is no
  longer marked down for lacking a research-agent setting. Credibility
  standards are unchanged.
- `concepts/harness-prescription.md` is the home. `/digest` draws its fronts
  from `concepts/`, so the topic becomes a front from the next run.
- Still out: harness products, features and configuration with no finding
  about what to prescribe, and coding-agent work on code quality alone.
- The digest's filter (`scripts/digest_filter.py`) has a lane for titles that
  name a harness (added 2026-12-16).
- The curation gaps behind the miss went to the review queue and were
  accepted on 2026-12-16:
  `docs/system-proposals/2026-12-15-curation-mentions-and-clusters.md`.
