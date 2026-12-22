---
kind: paper
title: "Admitted Is Not Effective: Lessons from a Notary-Gated Retrospective Loop in an Agentic Pipeline"
authors: ["Lo Gullstrand Heander", "Emma Söderberg", "Christofer Rydenfält"]
institutions: ["Lund University"]
year: 2026
venue: "arXiv 2611.29727 (cs.SE), v1 2026-11-22, preprint, 5 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2611.29727"
code_url: "https://doi.org/10.5281/zenodo.24338056"    # source code and data (Zenodo); pre-registration at 10.5281/zenodo.23978257
citations: null
source: "raw/papers/heander2026admitted.pdf"
added: "2026-12-22"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/skill-library-lifecycle]]"
  - "[[concepts/constraint-pinning]]"
  - "[[concepts/evidence-gated-completion]]"
  - "[[concepts/harness-prescription]]"
tags: ["retrospective-loop", "learned-rules", "rule-admission", "notary", "provenance-ledger", "outcome-blind-gate", "rule-retirement", "rule-uptake", "held-out-null", "pre-registration", "underpowered", "signal-starvation", "swe-rebench", "sqlglot", "dvc", "qwen3.6-35b-a3b", "open-weight", "own-system-evaluated"]
---

# Admitted Is Not Effective: Lessons from a Notary-Gated Retrospective Loop in an Agentic Pipeline

## TL;DR

A four-stage coding pipeline (plan, implement, review, fix) rewrites its own
rules every 10 PRs. A RETROSPECTIVE agent proposes edits from review comments.
A NOTARY admits them by static checks (cited comments exist, evidence spans two
changes, no contradiction) and an LLM judge, and logs every decision. In a
pre-registered run of 880 PRs on two Python repos, the NOTARY admitted 55 of 89
proposals. Ten retrospectives later, held-out review comments and hidden-test
resolution had not moved (p. 1, Table I).

The null is real but weak. The reviewer gave 0.45 comments per PR to learn
from, 103 of 120 held-out issues had the same test outcome in all four runs, and
nobody measured whether the admitted rules were followed. 65% of them say
"verify", which leaves no trace (Table I, p. 4–5). What to import is the design
target, not the result: a rule is a hypothesis that names the signal it should
move, admitted on re-runs and retired when the effect fades (§VI).

## Claims

- Gates in prior self-editing loops score each edit by task success or
  validation; a live pipeline has no such score (§II, p. 2).
- A NOTARY can keep a self-editing loop auditable: provenance and evidence
  checks reject unsupported proposals (§IV, Table I).
- Admission on cited evidence left no measurable trace in held-out outcomes
  (abstract, §VI).
- Every learned rule should be admitted and retired as a testable hypothesis
  on measured outcomes (abstract, LL 3, §VI).
- Budget, deletion and evidence checks on their own deleted no rules (§II,
  LL 4).

## Methods

- **Pipeline (§III-A, Fig. 1).** PLANNING, IMPLEMENTATION, REVIEW and FIX, one
  issue per PR, all on one LLM (Qwen3.6-35B-A3B, NVFP4, served locally on four
  DGX Sparks). Only PLANNING, IMPLEMENTATION and FIX rules can change. REVIEW's
  prompt is frozen and hidden, so its comments stay comparable across windows.
  Each prompt is a fixed contract plus versioned learned rules with stable IDs.
  v0 is 36 author-written seed rules, 1,070 tokens across three stages
  (p. 2).
- **RETROSPECTIVE (§III-B).** Every N = 10 PRs it reads plans, diff stats,
  review comments, FIX outcomes, agent-run tests, rules and the ledger. It does
  not see hidden tests, the REVIEW prompt or study metrics. Each add, replace,
  delete or merge must cite two review comments, or one comment and one ledger
  entry.
- **NOTARY (§III-B, p. 3).** Three parts:
  - deterministic checks: cited IDs exist, no six-word overlap with the REVIEW
    prompt, at most three edits per stage per window;
  - an LLM judge: contract and rule contradictions, duplicates, whether the
    cited comments show the problem across two changes (it rejected a planted
    unsupported proposal in 5/5 dry-run repeats), and specificity;
  - compaction to a 3,000-token budget per stage.
- **Ledger (§III-C).** Append-only, with window, operation, rule ID,
  before/after text, cited evidence, decision and reason. The next
  RETROSPECTIVE sees the previous window's rejections and reasons. The authors
  say one risk is left unmitigated: one LLM both proposes and judges.
- **Run 1 (§IV, p. 3).** Pre-registered (Zenodo 23978257). SWE-rebench tasks
  on `sqlglot` and `dvc`, two seeded trajectories per repo. 100 loop issues per
  trajectory in 10 windows (400 PRs, 40 retrospectives). Then 60 held-out
  issues per repo, each run under v0 and v10 per trajectory (480 PRs, paired).
  880 PRs, 0 infrastructure drops. Resolution means all FAIL_TO_PASS and
  PASS_TO_PASS hidden tests pass.
- **Post-loop checks (§IV).** An uptake probe planted one rule at the start or
  end of v10's IMPLEMENTATION rules: file-level (`# Changed:` comment per
  modified file) or function-level (`Changed:` docstring per function). A
  record-only visible-test run. An external LLM classifier for comment depth
  (κ = 0.45 against 100 hand-coded comments). The function-level probe and
  replicate-B probe runs (360 PRs) were added after the freeze.
- **Rule coding (§III-A).** The 48 non-seed rules at v10 were coded by a
  three-author inductive codebook. One author applied it and a second reviewed.
  No agreement statistic.

## Results

- **Signal-to-effect chain (Fig. 2, Table I).**

  | Step | Run 1 |
  |---|---|
  | Signal | 0.45 comments/PR (394 comments, 879/880 PRs parsed) |
  | Proposals | 89 in 40 windows (2.2 per window) |
  | Admission | 55/89 (62%): 46 add, 5 merge, 4 replace, **0 delete** |
  | Rejections | 34: 8 nonexistent comment IDs, 25 unsupported or single-instance, 1 contradiction |
  | Uptake (planted probe, not admitted rules) | 371/572 files (65%), 197/240 PRs (82%) at least once |
  | Effect | Paired HL Δ comments = 0.00, n = 120 issues, 68 unchanged |

- **Held-out outcomes (Table I).**
  - Comments: 114 (v0) → 100 (v10) over 240 runs per arm. 95% CI sqlglot
    [0.00, 0.00], dvc [0.00, 0.25]. Two same-prompt sqlglot v0 replicates
    differed by 15 (24 vs 39).
  - Hidden-test resolution: 62 → 56 of 240. McNemar 51 both, 11 v0-only,
    5 v10-only, 173 neither, exact p = 0.21. The discordant pairs favour v0
    (odds ratio 2.20). 103/120 issues were invariant across all four runs.
  - New visible-test failures after FIX: sqlglot 16 → 15 of 120, dvc 5/120 →
    5/119.
  - Tokens 1.53M → 1.57M, wall-clock 21.5 → 22.5 min (medians), flat.
- **Rules grew and never left (Table I, LL 4).** Tokens 1,070 → 1,528–1,801
  across stages. The peak section was 820 of a 3,000 budget, so compaction never
  fired. 136/144 seed instances were kept unchanged.
- **What was learned (§III-A, LL 5).** 48 non-seed rules: 23 generic, 23
  project-specific, 2 Python-specific. dvc's were mostly generic (19 of 22);
  sqlglot's mostly project-specific (22 of 26), but "mainly in vocabulary".
  31/48 (65%) say "verify".
- **Uptake depends on rule shape (LL 6, Table I).** Same issues and prompts:
  the once-per-file rule was followed in 65% of files and fully in 42% of PRs.
  The per-function rule held in 16% of functions and fully in 2% of PRs.
  Placing the per-function rule last lowered it (start 22%, end 12%); the
  file-level rule was 65% either way. Baselines were 0/577 and 0/786.
- **Why the signal was thin (LL 1).** Power planning assumed about 6
  comments/PR from an earlier four-reviewer study. Merging into one reviewer and
  requiring consequences cut design comments from 3.48 to 0.08 per PR.
  SWE-rebench PRs are smaller (median 26 vs 93 lines). REVIEW commented on only
  42% (284/681) of PRs that later failed hidden tests.
- **Process signals the loop never saw (LL 2, Table I).** None of the 32 PRs
  whose IMPLEMENTATION ended in a `spiral` or `explore_stall` stop was resolved.
  Held-out PLANNING spiral stops fell 71 → 52 of 240, p = 0.03 unadjusted,
  0.27 Holm-adjusted. Exploratory.
- **Cost of outcome-gated admission (LL 3).** With this reviewer, same-prompt
  v0 runs on 119 issues had SD = 1.20 comments/PR. Detecting a 0.2 shift at
  one-sided α = 0.05 and 80% power needs about 225 paired re-runs per variant,
  against 10 PRs per window.

## Critique / open questions

- **The title says more than the data.** "Did not show measurable held-out
  effects" is accurate. "Not effective" is not shown. The resolution test had
  16 discordant pairs; an exact two-sided test at 0.05 would need 13–3 or
  better (our arithmetic). The comment measure's 95% CI on sqlglot is
  [0.00, 0.00] because most issues draw no comment at all.
- **The null may be non-uptake, not bad rules.** Uptake was measured on a
  planted probe, never on the 55 admitted rules. Two-thirds of those say
  "verify", which leaves nothing in a diff (LL 6). The abstract's "rules
  admitted ... did not show measurable held-out effects" skips this.
- **The direction leans negative.** Resolution fell 62 → 56 and discordant
  pairs ran 11 to 5 for v0. Not significant, but the abstract's "did not
  improve" reads as flat.
- **What failed is an outcome-blind gate, by design.** The NOTARY checked
  provenance, not effect, and the same model proposed and judged. The paper's
  argument is against that gate. The outcome-gated alternative (LL 3, §VI) is
  untested, and its own power arithmetic (about 225 re-runs against 10 PRs per
  window) says it is impractical with this reviewer.
- **The sensor was starved, so the loop had little to learn.** 0.45
  comments/PR, against about 6 assumed in power planning. The study is mostly a
  test of a loop fed by a near-silent reviewer. The abstract does say this.
- **Scope.** One small open-weight model (35B total, A3B in its name), two
  Python repos, ten windows. The abstract gives none of this. Frontier
  proposers and judges may write different rules.
- **Pre-registration is partial for the uptake result.** The function-level
  probe, replicate-B probe runs and the guard-stop contrast came after the
  freeze (§IV, §V-A). The headline held-out comparisons were registered.
- **Budget never bound, so retirement was never tested.** 0 deletions with
  a 3,000-token ceiling and an 820-token peak. LL 4's fix, ceilings near seed
  size (about 400 tokens/stage), is a proposal.
- **Fit with the hub.** Agrees with [[literature/papers/treude2026how]]
  (retrospective harness edits mostly showed no reduction) and
  [[literature/papers/giampieri2026cortex]] (repeated-run gating found nothing
  to learn on a real project). It extends [[literature/papers/lehmann2026can]]:
  passing the process checks does not predict held-out effect. The ledger
  records why a rule entered, not whether it worked, the gap
  [[literature/papers/zhang2026from]] also shows (rules never deleted).

## Trust signals

- **Credibility:** 3. Lund University SE group; pre-registered on Zenodo;
  code and data released; 880 PRs with no drops; candid threats section.
  Held at 3: an unreviewed 5-page preprint, the authors' own system, one small
  model, and an underpowered held-out set (103/120 invariant). The
  acknowledgments say Claude Code drafted harness, analysis and text under
  author review.

## Follow-up

- **Relevance:** 4. A pre-registered test of the hub's admission question:
  rules admitted on their cited evidence, checked on held-out cases. It adds an
  uptake-by-rule-shape result for [[concepts/constraint-pinning]] and a
  "budget never binds, nothing retires" datum for
  [[concepts/skill-library-lifecycle]]. Coding pipeline, not ML research, and
  the null is weak.
- **For this box (our inference).**
  - When a rule or skill change is admitted, write down the observable signal
    it should move. A rule whose compliance leaves no trace ("verify") cannot
    be audited or retired.
  - Prefer rules that apply once per artifact over per-item rules. Per-item
    compliance was 16% against 65%.
  - A token ceiling far above current size forces nothing. Set it near the
    present size if it is meant to force merging.
  - Before relying on a held-out null, count how many cases can flip at all.
- **Candidates** (cited, not in the graph): Tomar 2026 (Zenodo 23643512),
  textbook harness changes recover about 90% of a self-improving loop's gain
  (§II); Xu et al. 2026 Harness² (arXiv 2610.14224), lessons retained on
  reference-vs-candidate behavioural contrasts; Xu et al. 2026 (arXiv
  2611.18856), optimizer memory of each edit's rationale and observed outcome;
  Chakrabarti 2026 (arXiv 2608.11095), CLAUDE.md files gain 4.9 net
  instructions per commit; Gloaguen et al. 2026 (arXiv 2602.11988), AGENTS.md
  files raise inference cost by over 20% without generally improving success.
