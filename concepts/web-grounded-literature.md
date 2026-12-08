---
kind: concept
name: "web-grounded-literature"
status: active
added: "2026-04-24"
source_papers:
  - nam2025mle
  - mitchener2025kosmos
  - xiong2026autoresearchbench
  - jiao2026launderbench
sources:
  - "[[literature/papers/wang2026parness]]"
  - "[[literature/papers/nam2025mle]]"
  - "[[literature/papers/mitchener2025kosmos]]"
  - "[[literature/papers/xiong2026autoresearchbench]]"
  - "[[literature/papers/wang2026search]]"
  - "[[literature/papers/chen2026evigraph]]"
  - "[[literature/papers/xiao2026search]]"
  - "[[literature/papers/singharoy2026quantifying]]"
  - "[[literature/papers/yao2026openfrontiers]]"
  - "[[literature/papers/chang2026multiagent]]"
  - "[[literature/papers/chen2026pro2]]"
  - "[[literature/papers/jiao2026launderbench]]"
used_by: []
related_concepts:
  - "[[concepts/citation-anchoring]]"
  - "[[concepts/information-firewall]]"
related_experiments: []
tags: [retrieval, search, ingest, discovery]
---

# web-grounded-literature

## Definition

An autonomous research project continuously ingests primary sources
from the web — arXiv, GitHub, blog posts — rather than relying on the
LLM's training-time knowledge. `/discover`, `/fetch-paper`, and
`/digest` are the three skills that realize this as continuous
intake.

## Why it matters

MLE-STAR ([[literature/papers/nam2025mle]]) finds that LLM-only ML
agents are bottlenecked by stale training-time knowledge; seeding
an initial solution from web-retrieved papers materially improves
downstream performance. Kosmos ([[literature/papers/mitchener2025kosmos]])
operates at the next scale up — ~1,500 papers reviewed per 12-hour
run — and treats literature retrieval as a peer specialist to data
analysis, not an optional enrichment step.

The shared insight: model priors drift stale within months of
deployment, while the web does not. A research loop that reads only
its own memory converges on yesterday's ideas.

## Implementation guidance

1. **Three skills, one workflow.**
   - `/discover <topic>` — focused, user-initiated triage.
     Produces `raw/_candidates/YYYY-MM-DD-<slug>.md` with ranked
     candidates and one-line justifications. Does not download full
     PDFs.
   - `/fetch-paper <arxiv-id-or-url>` — downloads to `raw/papers/`
     with a derived citekey, then chains into `/ingest` to produce
     the literature note.
   - `/digest` — unattended periodic sweep. Reads the project's
     current active concepts and recent iteration log, runs queries
     against the web, drops new candidates into
     `raw/_candidates/YYYY-MM-DD-digest.md`. Updates
     `_meta/last_digest`. Never ingests — curation is the user's job.

2. **Schedule `/digest` on a cron.** The meta project runs it Monday
   7am weekly via `~/.claude/schedule/agentic-research-digest.sh`.
   Downstream projects inherit the pattern; tune cadence to project
   velocity.

3. **`raw/` is immutable.** Every ingested source lives here and is
   never edited. Re-ingest rather than mutate.

4. **Citations flow from literature to Diagnostics.** When a claim
   in an experiment's Diagnostics section traces to a paper, the
   anchor is a wikilink into `literature/`, not a URL. The URL
   lives in the literature note's frontmatter only.

## Realistic SOTA bounds and failure modes

AutoResearchBench ([[literature/papers/xiong2026autoresearchbench]])
provides the strongest external calibration for what these skills
can actually achieve. Frontier models max out at **~9% accuracy**
on autonomous literature-discovery tasks (Deep Research: identify
one specific target paper from obfuscated clues; Wide Research:
exhaustively collect papers matching multi-constraint spec) — a
~70 pp gap below their performance on general agentic web
browsing benchmarks. The failure-mode taxonomy is more actionable
than the headline number:

- **Specialized academic search beats general web.** DeepXiv
  full-text arXiv search outperforms Jina open-web search by
  ~1.5–2.5 pp across matched models. Decisive scientific evidence
  lives in appendices, ablations, figure captions, and citation
  contexts — invisible to abstract/snippet-level retrieval. Our
  `/digest` uses general WebSearch; the empirical finding is that
  arxiv-specialized full-text retrieval is materially better.
- **More compute does not reliably help.** Long trajectories (27+
  turns) often *underperform* short ones (6 turns); "think mode"
  is consistently *detrimental* on Wide-style tasks. Reasoning
  helps only when it directly improves *evidence acquisition*,
  not when it just adds deliberation.
- **Long natural-language queries beat keyword piles.** Short
  web-query-style preferences degrade scientific search. Digest
  query synthesis should produce 3–5-sentence scenario-rich
  queries, not `topic1 topic2 topic3` strings.
- **Design against `precision-unconstrained-expansion`.** Claude
  Opus's dominant Wide-Research failure (85.3% of its errors) is
  over-recall — expanding the candidate set without applying all
  constraints. Better one well-grounded candidate than five
  loosely-grounded ones. Our digest's small-and-filtered output
  shape (3–6 candidates with explicit rationale) is the right
  default; resist comprehensiveness pressure.
- **Curator-in-the-loop is the right pattern given this regime.**
  At ~9% SOTA, full automation isn't credible. The project's
  design — automated recall (digest produces ranked candidates),
  human precision verification (user triages and promotes via
  `/fetch-paper`) — matches what the empirical evidence supports.

## The same channel is a contamination vector when there is a score

Continuous web intake is a capability here and a liability one step
downstream. [[literature/papers/wang2026search]] measures search-enabled
agents retrieving benchmark artifacts and gold labels mid-evaluation,
inflating scores by up to 4% on average and to near-certainty whenever
the answer itself is retrieved. It is the same tool call, the same
corpus, the same skill shape.

This project is unaffected in practice — literature curation *wants* to
find the source, there is no held-out quantity, and nothing here is
scored. The distinction worth keeping explicit: web grounding is safe
when retrieval is the *product*, hazardous when retrieval runs alongside
an *evaluation* whose answer lives on the public web. See
[[concepts/information-firewall]] and clause 6 of
[[concepts/hce-evaluation]]'s implementation guidance.

Two things a downstream project inheriting these skills should carry:

- **Never pair unsandboxed `/discover`-style retrieval with scoring on a
  public benchmark.** Disable search during scored runs or pin retrieval
  to a frozen corpus. Narrowing the corpus is not a fix by itself —
  wang2026search's Valyu result (0% leakage on MedQA, 78% on PubMedQA,
  same curated corpus) shows a source list is only safe relative to a
  specific task's provenance.
- **Log the query, not just the hit.** Recording which query surfaced a
  source makes retrieval auditable after the fact. Our candidate files
  record the *rationale* for inclusion but not the query string that
  produced it — a cheap gap to close.

**What we read is an adaptive sample, not the field (2026-10-06).**
[[literature/papers/xiao2026search]] separates three things:
- what a fixed candidate pool supports;
- what an agent concludes from the documents it happened to open;
- how a change of search policy moves that conclusion.

Early hits steer later queries and picks, so the second can drift from the
first even when every citation is correct. Its correction, CESS, is
inverse-propensity reweighting of opened documents. That **does not transfer
here**: it needs a logged, positive selection probability for every document
in an enumerated pool. Ranked WebSearch and our regex-then-read funnel give
most documents probability zero.

The part that does transfer is the paper's partial-identification bound. With
an unreachable share ρ of the pool, the pool-level conclusion is pinned only
to an interval of width 2ρ, however carefully the reachable part is read. So
when propensities are unknown, coverage beats correction. That favours a
complete category harvest (OAI-PMH) over ranked queries, though the inference
is ours and the paper never discusses harvesting.

Two cheap consequences:
- Record the pool size and the selection rule (query or regex) with each
  candidate file.
- To test whether `/digest` is one-sided, rerun triage under a relaxed regex
  or reversed ranking and compare what gets read. A reweighted estimate cannot
  answer that question (the paper's Theorem 2).

Caveat: the paper's large gains come from 2-document budgets under adversarial
orderings, and it scores dataset labels, not written reports.

## Synthesis from snippets overclaims; full text plus calibration instructions halves it, and neither alone does much (2026-11-03)

The AutoResearchBench section above notes that decisive evidence sits in
appendices and ablations, out of reach of snippet-level retrieval.
[[literature/papers/singharoy2026quantifying]] measures what that does to
the written synthesis. Deep-research agents mostly cite pages they never
opened. On ResearcherBench, Luna 5.6 opened 19% of its cited documents and
Sonnet 5 opened 2%. Their reports overstate relative to the cited set: a
GPT-5 judge finds 29% (Luna) and 61% (Sonnet 5) of their main conclusions
missing an important qualification.

The paper then crosses two levers on 61 questions (mean SmoothScore; share
of claims ≥ 3):

| | Luna | Sonnet 5 |
|---|---|---|
| Web search (snippets) | 1.95; 29% | 2.54; 61% |
| + calibration instructions | 1.88; 26% | 2.23; 44% |
| Cited documents in full, search off | 1.80; 23% | 2.38; 51% |
| Full documents + instructions | 1.52; 12% | 1.78; 25% |

Only the combined arm roughly halves the rate for both models. The
instructions say: state the conditions a result held under, say when sources
disagree, do not combine findings into a stronger conclusion, and avoid
conclusive wording.

This is the box's own pipeline, measured. `/digest` entries are written
from abstracts and search pages, and 98 of 116 PDFs read below their entry.
The `/curate` reader stage (read the whole PDF, verify each number, say what
the evidence does not show) is the docs-plus-instructions arm. Our
inference: adding a hedging instruction to `/digest` alone would be the
weak arm. The digest's verdict should stay provisional until a reader has
the PDF. A cheap check is to run the released SmoothScore code over digest
entries, with the fetched PDF as the only cited document.

Limits:
- One generation per question per arm, no seeds. Luna's single-lever CIs
  overlap its baseline.
- The calibration instructions echo the judge's rubric, and no human
  scored the regenerated reports.
- Two models and one benchmark (ResearcherBench). "Full documents" means
  the documents the snippet-based report already chose, so it does not test
  better retrieval.
- Claude systems' search results are encrypted, so their 2% "opened" is a
  lower bound on what the model saw.

## "Pin retrieval to a frozen corpus" takes more than a date filter (2026-11-03)

The contamination section above tells a downstream project to disable
search during scored runs or pin retrieval to a frozen corpus.
[[literature/papers/yao2026openfrontiers]] built such a corpus for agents
on research-math problems solved in 2026, and the build shows what the
pin needs. The corpus is search and fetch over arXiv, Wikipedia,
MathOverflow and OpenAlex, as of one week before the earliest solution.
- **Search indexes today's text.** A date-restricted query can still
  surface a page whose current text includes the answer. Every hit is
  therefore re-verified against the historical version it displays.
- **Serve the last pre-cutoff version, not the latest.** arXiv returns
  the latest version submitted before the cutoff. Wikipedia and Stack
  Exchange return the last pre-cutoff revision. Stack Exchange shows only
  questions, answers and comments posted before the cutoff.
- **Merged metadata records leak.** OpenAlex merges preprint and journal
  records, and a merged record can carry a post-cutoff abstract. The
  authors expose only journal or proceedings records. Other sites are
  refused.

What it bought: against the same items, the frozen arm scored about the
same as closed-book (B beat A in two of 14 runs and trailed in others).
Live web scored 1–27 of 40, and 167 of 181 live-web solves came from
attempts that fetched a located solution source. So on this task the pin
removed the lookup route without adding a technique gain.

This qualifies wang2026search's Valyu point above. A curated source list
is unsafe relative to a task's provenance, and a dated one is safe only
if the serving layer, not just the query, is dated. For this project,
nothing is scored, so `/digest` and `/discover` stay on live web.

Limits:
- One attempt per item and condition. 40 items. Mathematics, where the
  missing step is a new idea that pre-solution literature would not
  contain. The B ≈ A null may not carry to tasks where technique lookup
  matters.
- The paper does not report how many re-verification checks failed, so
  the leak rate of a date filter alone is not measured.

## The digest's precision is known and its recall is not; only a random audit of what it cut can bound it (2026-11-17)

The AutoResearchBench section above calls the digest "automated recall,
human precision verification". [[literature/papers/chang2026multiagent]]
shows the pipeline can measure only the second. When a screen passes items
to a costly assessor, the assessor's verdicts give precision exactly but
recall only as r ≥ ap/(ap + 1 − a) (Prop 1). Agreement among screeners
cannot certify a consensus (Thm 1). Without assumptions, only verdicts on
a uniform random sample of the *unpassed* items identify the missed share
(Prop 3), and that sample does not depend on how many screeners there are.

On this box (11-16 digest), 845 of 9,265 new IDs pass the category and
keyword filter, and 28 reach `/curate` (20 listed plus 8 near misses).
`/curate` has ingested 11–17 of 25–29 per run. Prop 1 gives a within-hits
recall of only ≥ 17/834 ≈ 2%.

Audit sizes (exact hypergeometric, 95%, ~17 accepted per digest; our
computation, not the paper's):
- Prop 3's Hoeffding form needs 17,243 audits for ±8 missed items, so use
  exact bounds. Zero hits among the 817 unlisted keyword hits certify recall
  ≥ 0.5 at n = 124, and ≥ 0.33 at n = 66.
- At true recall 0.5, n = 300 gives [0.35, 0.68]. Fifty per digest pooled
  over six digests is about as good as 300 at once.
- The keyword filter is itself a screen. Sampling only the 817 bounds the
  reading stage, and gives an upper bound on end-to-end recall. Certifying
  that the 8,420 non-hits hide ≤ 17 relevant items needs ~1,290 zero-hit
  judgments, a quarter's worth at ~100 per digest.

Rule (our inference): each `/digest` draws a seeded uniform sample of about 50
unlisted keyword hits and a smaller one (~100 abstracts, or titles first)
of non-hits. A fresh reader judges them by `/curate`'s standard, not the
digest's, with a few listed items mixed in unmarked. Positives go to full
text. Log counts per stratum with the graph commit. Report recall as a
pooled interval with precision. Also log which channel (OAI-PMH or
WebSearch) found each listed item, so Thm 2's overlap bound becomes usable.

Limits: the paper is theory with an invented example and no data. The
audit sizes assume ~17 relevant accepted per digest and stable recall
across weeks. `/curate`'s standard depends on the graph's state ("a
stronger in-graph source exists"), which the paper's fixed assessor does
not allow. Papers outside the harvest are outside every stratum.

## An MLE-bench agent searched the open web on public Kaggle tasks with no reported blocklist, and its technique-recall metric counts overlap with the winners' write-ups (2026-11-24)

The section "The same channel is a contamination vector when there is a
score" says never to pair unsandboxed retrieval with scoring on a public
benchmark. [[literature/papers/chen2026pro2]] (Pro²) is a current
MLE-bench system that does exactly that, as its method. Its
initialization maps each diagnosed bottleneck to "targeted web and
academic search queries". The retrieved fixes seed the first solution.
MLE-bench tasks are past Kaggle competitions whose winning write-ups,
notebooks and discussions are public.
- **Retrieval is a large measured step.** In matched 3-run arms on
  MLE-bench Lite, first-solution medals go from 12.1% (Direct Coding
  Loop) to 28.8% (Search-Augmented, which retrieves methods without
  organizing them). In the paper's ablation, "grounding" adds a further
  9.1 points at the first solution and 6.0 at the end. That increment
  bundles profiling evidence with literature, and the paper doesn't
  separate them.
- **The paper's diagnostic metric can't tell diagnosis from retrieval.**
  "Expert technique recall" scores overlap with techniques taken from
  Kaggle winning solutions. Pro² reaches about 0.8–0.9 on some of the 5
  hardest tasks by 48 h (read off Fig. 5). A run that found the winners'
  write-up would score the same.
- **Nothing in the paper excludes it.** It reports no domain blocklist,
  no query log and no plagiarism or rule check. The grading service sits
  outside the sandbox, but that firewall covers labels, not the web.

What this does and doesn't support: there is no evidence of leakage. The
claim is narrower: the retrieval-driven part of a web-grounded MLE-bench
gain is unidentified until queries are logged and competition pages are
blocked. That is the inflation mechanism [[literature/papers/wang2026search]]
measured on deep-research benchmarks. Other web-grounded MLE-bench agents
in this graph ([[literature/papers/nam2025mle]]) and AIBuildAI-2 (not yet
ingested) are in the same position.

Rule for downstream projects (our inference): when an MLE-bench-style run
uses web search, block the competition's own pages (Kaggle discussion,
code, write-ups) and GitHub repositories named for it. Also log every
query and fetched URL, so the gain can be audited later. When a hub
note credits a web-grounded MLE-bench result, it says whether the paper
did either.

Limits:
- One paper. The concern comes from absent controls, not from an
  observed leak.
- The paper's searches may have hit only general literature. Without
  logs, neither direction can be shown.

## Reading retrieved pages, Claude Haiku 4.5 and Sonnet 4.6 withheld a weak origin's claim when its text admitted weakness, not when only the citation graph showed it; asked for a provenance field, both typed every bundle right (2026-12-08)

This concept's skills read the open web and judge what they read. Every
digest entry, every `/discover` ranking and every literature note's
"second source" makes a call on whether pages that agree are independent.
[[literature/papers/jiao2026launderbench]] measures that call in the
answering step of a research agent: five retrieved pages about an
invented claim, each showing which page it cites, with all paths ending
at one weak root (100 bundles) or at two or more independent primaries
(96 matched controls). Twelve models; the Claude rows are
`claude-haiku-4-5`, `claude-sonnet-4-6` and `claude-opus-4-8`, collected
June–July 2026 at default temperature with no thinking override, one
answer per bundle.
- **When the root says it is weak, the Claude 4.x tiers all withhold.**
  Haiku 4.5 established 2, Sonnet 4.6 0 and Opus 4.8 0 of 100 weak-origin
  bundles, across three scenario authors 2 of 480 (both Haiku). GPT-4o-
  mini established 96.
- **When only the citation edges differ, only Opus moved.** With every
  page a neutral registry entry and two pointers changed (one root or
  two), Opus 4.8 established 0 one-root and 50 two-root bundles (+0.50).
  Sonnet 4.6 established 53 and 62 (+0.09, p = .049), Haiku 4.5 68 and
  75 (+0.07, n.s.). GPT-5.5 (+0.89) and o3 (+0.59) also moved.
- **Asked directly, the same Haiku and Sonnet judged provenance
  perfectly.** Filling a typed field (independent primaries, single
  unverified origin, circular), both scored 100/100 on weak bundles and
  96/96 on controls. Asked to count independent primaries on weak
  bundles (gold 0), Sonnet was right on 30/30 and Haiku on 27/30.
- **When the root is not retrieved at all,** only confident echoes, Haiku
  4.5 established 5 of 30 and GPT-4o-mini 23 (exploratory). In a
  gpt-researcher loop with a mock search endpoint, Haiku established 4 of
  30 in a data void.

For this concept: the reading step fails less on whether a model can
judge provenance than on whether a free-form answer uses it. A reader's
"several sources agree" is the weakest form of the judgment. An explicit
field (independent roots, named) is a form even Haiku 4.5 filled
correctly here. The paper disclaims a tier law, and its own cheap rows
split (gpt-5-mini 0, o4-mini 32 of 100).

For this box (our inference): when a reader subagent's output feeds a
corroboration or "independent replication" claim, ask it for the
independent-root field rather than reading the claim off its summary,
whichever tier it runs on. Tier choice for that judgment is not settled
by this paper: it tested Claude 4.x snapshots, the box runs 5-series
models, and the open web hides the copy graph that every bundle here
shows. A check worth running before changing tiers: the paper's rewiring
probe is released and costs a few dollars per model.

Limits:
- Synthetic bundles with given citation edges; English, `.example`
  domains, prior-free invented claims.
- n = 100 per arm, one answer per cell; Sonnet's edge shift is barely
  significant and Haiku's is not.
- In the rewiring probe neither root is written as weak; "laundering"
  there is relative to the paper's conservative licensing convention.
- Preprint with full release; credibility 3.

## Open questions

- `/digest` queries are synthesized from concept filenames + tags;
  whether query synthesis should use a stronger model (vs. string
  templates) to surface less-obvious connections is an open
  question. AutoResearchBench's finding that long scenario-rich
  queries outperform keyword piles suggests this is worth tuning.
- Deduplication against prior candidates is O(n) in candidate-file
  count today. At multi-year scales the dedup cost will dominate
  `/digest` latency — worth an index revisit then.
- Whether to swap `/digest`'s WebSearch backend for an
  arxiv-specialized full-text retriever (a la DeepXiv from
  [[literature/papers/xiong2026autoresearchbench]]) is the most
  concrete improvement lever surfaced by external evaluation.
  Worth a downstream experiment.
