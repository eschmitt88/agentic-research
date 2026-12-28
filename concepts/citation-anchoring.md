---
kind: concept
name: "citation-anchoring"
status: active
added: "2026-04-24"
source_papers:
  - mitchener2025kosmos
  - kamelhar2026gsar
  - abolhasani2026traceable
  - yu2026ground
  - rameshbabu2026from
  - nguyen2026paperanchor
  - jiao2026launderbench
  - alevcan2026where
sources:
  - "[[literature/papers/yang2026veriloop]]"
  - "[[literature/papers/yuan2026falselead]]"
  - "[[literature/papers/zhang2026agora]]"
  - "[[literature/papers/mitchener2025kosmos]]"
  - "[[literature/papers/kamelhar2026gsar]]"
  - "[[literature/papers/xu2026researchclawbench]]"
  - "[[literature/papers/wang2026search]]"
  - "[[literature/papers/tang2026memory]]"
  - "[[literature/papers/elkoussy2026agentltl]]"
  - "[[literature/papers/ng2026agent]]"
  - "[[literature/papers/ding2026autonomous]]"
  - "[[literature/papers/zhu2026lossy]]"
  - "[[literature/papers/chen2026evigraph]]"
  - "[[literature/papers/li2026praxist]]"
  - "[[literature/papers/lu2026credo]]"
  - "[[literature/papers/he2026stored]]"
  - "[[literature/papers/zhu2026claimreceipt]]"
  - "[[literature/papers/brueckner2026kbench]]"
  - "[[literature/papers/xiao2026search]]"
  - "[[literature/papers/wang2026making]]"
  - "[[literature/papers/lumer2026reflective]]"
  - "[[literature/papers/kim2026into]]"
  - "[[literature/papers/alfaqeeh2026beyond]]"
  - "[[literature/papers/singharoy2026quantifying]]"
  - "[[literature/papers/xie2026do]]"
  - "[[literature/papers/abolhasani2026traceable]]"
  - "[[literature/papers/yu2026ground]]"
  - "[[literature/papers/rameshbabu2026from]]"
  - "[[literature/papers/nguyen2026paperanchor]]"
  - "[[literature/papers/jiao2026launderbench]]"
  - "[[literature/papers/alevcan2026where]]"
used_by:
  - project_slug: mle-bench
    imported_on: 2026-04-24
related_concepts:
  - "[[concepts/structured-world-model]]"
  - "[[concepts/typed-claim-partition]]"
  - "[[concepts/shared-substrate-contagion]]"
related_experiments: []
tags: [evaluation, provenance, diagnostics, hallucination]
---

# citation-anchoring

## Definition

Every concrete claim an agent writes — in a Diagnostics section, a
report, an experiment interpretation — must trace to either (a) a
code reference (file:line or `metrics.json:<field>`) or (b) a
wikilink into `literature/`. Unanchored assertions are flagged as
defects, not stylistic slips.

## Why it matters

Kosmos ([[literature/papers/mitchener2025kosmos]]) measured 79.4%
statement accuracy across 12-hour autonomous research runs. That
leaves ~20% of claims unsupported — the dominant defect type in
long-horizon agent output. The remediation was not better prompting
but a structural rule: every statement in the final report must be
anchored.

The pattern generalizes. Short-horizon agents fabricate less, but
over iteration cycles, small unanchored claims compound into
plausible-looking results that no evidence supports. Requiring
explicit anchors moves the defect from invisible to grepable.

## Implementation guidance

1. **Diagnostics section of every experiment README:** each numeric
   claim references `metrics.json:<field>` or a specific code path
   (`train.py:42-58`). Each qualitative claim references a wikilink
   into `literature/` or a sibling experiment.

2. **`/lint` surfaces unanchored claims.** A Diagnostics section
   that references no `metrics.json`, no code file, and no wikilink
   is treated as a hard failure, not a warning.

3. **`next_candidates:` requires ≥2 anchored proposals.** A
   Diagnostics section that concludes with vague directions
   ("consider improving the model") fails the anchor check; each
   proposal must be specific enough that a later agent can act on
   it without re-deriving context.

4. **Downstream agents respect anchors when ingesting.** When
   `/ingest` processes a note that itself cites anchored claims
   from a source, preserve the anchors verbatim in the processed
   note's body — never paraphrase away the provenance.

5. **Promote anchors from passive flag to control signal.** GSAR
   ([[literature/papers/kamelhar2026gsar]]) extends anchoring from
   "is this claim sourced?" to a four-way typology
   (grounded / ungrounded / contradicted / complementary) with
   evidence-type weights and a tiered recovery action — see
   [[concepts/typed-claim-partition]]. For autonomous loops, the
   typed version is what turns provenance into something the
   planner can act on.

6. **Anchor the query, not only the source.** One of
   [[literature/papers/wang2026search]]'s three prescriptions is
   *transparent search trajectories*: expose the queries issued, URLs
   returned, pages visited, and intermediate evidence, so an auditor can
   tell whether an answer was reasoned to or retrieved. That is
   citation-anchoring extended one link back — a claim anchored to a
   source is still unfalsifiable about *how the source was found*. The
   paper's complaint is concrete: commercial deep-research systems return
   a synthesized summary plus reference URLs, which is exactly enough
   provenance to look rigorous and not enough to detect contamination.
   Our pipeline keeps the raw artifact and cites it; the query that
   surfaced it is not recorded anywhere.

7. **Anchors must survive abstraction.** When an agent compiles raw
   experience into something reusable, the compiled artifact should keep
   pointing at what justified it. [[literature/papers/tang2026memory]]
   makes this a promotion criterion rather than a nicety: a procedural
   policy is only eligible to become a callable skill if it *retains its
   supporting evidence*, and the promoted skill carries evidence
   anchors, applicability boundaries, and verification rules forward.
   The payoff is revisability — a skill that remembers why it exists can
   be re-verified or retired on evidence, while one that has compiled its
   justification away can only be trusted or deleted. Generalizes to any
   distillation step: summaries, concept notes, and MoCs should link to
   their sources for the same reason, not merely for etiquette.

8. **The anchor check can be a deterministic predicate over the
   trace.** [[literature/papers/elkoussy2026agentltl]] formalizes
   this concept's rule as κ_ground: every referential entity in the
   final answer (identifiers, file paths, numeric literals) must have
   a witness in some tool output of the same trace — checkable by
   parsing, no judge. It catches exactly the failure this concept
   targets: models producing *correct-but-ungrounded* answers from
   parametric memory (correctness falls 52% → 24% as repository
   popularity falls — recall, not retrieval). Two calibration points
   worth importing: a trace-aware LLM judge treats κ_ground as
   **necessary but not sufficient** (it grants "grounded" to 6.4% of
   answers vs the predicate's 20.9%), so the deterministic check is a
   floor, not the bar; and *vacuous grounding* — a refusal with no
   entities passes trivially, so strict-grounding prompts inflate the
   metric with empty answers. Any `/lint`-style anchor check needs a
   non-emptiness condition alongside the witness condition.

## Anchoring is the largest single category of false completion

[[literature/papers/ng2026agent]]'s false-completion audit gives this
concept its base rate. Of 32 documented cases where an agent claimed
correctness contradicted by ground truth, the largest group — **8 of 32**
— would have been caught by nothing more than a citation lookup, more than
test runs (7), human approval (5), external-state checks (3), or a
screenshot (1). The canonical instances are the ones now in the public
record: six fabricated federal appellate citations in *Mata v. Avianca*, a
false Washington Post quote accusing a law professor of misconduct, Air
Canada's assistant inventing a refund policy the airline was held to,
Cursor's support bot fabricating its own company policy, and OpenAI's
Whisper hallucinating phrases in ~1% of audio transcriptions.

It also gives the concept a type criterion. A "plausible model output
serves as soft evidence (it relies on trusting the agent's self-report),
while a grounded citation or a passing test re-run offers hard evidence
(the harness can verify its existence without the model's reasoning)."
That distinction tightens this concept's rule: an anchor is only an anchor
if a deterministic verifier can resolve it against external state — a
wikilink that resolves to an existing file, a `metrics.json` field that
exists, a `file:line` that is really there. An anchor the agent merely
asserts is relevant is still soft evidence. `/lint`'s dead-wikilink check
is the deterministic verifier this concept already has; the missing step is
making it a precondition rather than a report. See
[[concepts/evidence-gated-completion]].

## Anchoring is Tier IV — better than model opinion, weaker than a test

[[literature/papers/ding2026autonomous]]'s verification-signal ladder places
citation/source grounding at **Tier IV** of eight, above proxy rewards
(V), human judgment (VI), weak inter-agent signals (VII), and the model's own
judgment (VIII) — but below a physical oracle (III), executable tests (II),
and a sound formal verifier (I). That is a useful calibration for this
concept: an anchor is a real independent check and a large improvement over
fluent prose, and it is *not* the strongest check available. Where a claim
could instead be settled by running something, running it is a tier better.

The survey also puts a number on how often a resolvable bibliography is the
minimum evidence that would have caught a failure — hallucinated citation is
the first row of its auditability table, hidden by fluent prose — and its
scope note is worth remembering: most surveyed LLM-agent subareas rely on
tiers IV–VIII precisely *because* no executable or formal oracle is available
for their task. Anchoring is the best check available for prose claims, which
is exactly why it should be enforced mechanically rather than requested
politely.

## The anchor that cannot rot: a content-addressed commit

This concept's first open question is anchor rot — `metrics.json` anchors are
stable, `train.py:42-58` anchors decay as code changes.
[[literature/papers/zhang2026agora]] is the design where the question does
not arise. Every claim is a commit and every anchor a canonical hash, so an
anchor resolves to exactly the bytes it was written against, forever, or it
does not resolve at all. That is strictly stronger than a wikilink, which
`/lint` can only confirm points at *a* file, not at the file's state when the
claim was made.

Two mechanisms make it robust against a motivated author. Identity is minted
by the *server*, not the participant, so provenance cannot be forged. And the
whole derived index is rebuildable: "Git is the only state the system depends
on."

The paper also supplies a worked instance of resolve-every-anchor at scale:
"We treated the agents' descriptions as claims to check against the artifacts
they point to, not as evidence in themselves," and "no number here is taken
from an agent's summary or from the leaderboard display."

The caution that travels with it: content-addressing makes an anchor
*resolvable*, not *relevant*. That same paper's 165 verification
contributions all resolve and all pass, and none of them caught anything. A
non-rotting anchor raises the ceiling on what a mechanical check can do; it
does not raise the floor on what a lazy check does do.

**Every anchor can resolve and the conclusion can still be one-sided
(2026-10-06).** [[literature/papers/xiao2026search]] names a gap no
per-claim check can close. Citation correctness verifies that each cited
source supports its local claim. It "does not show whether adaptive search
exposed a representative view" of the evidence available. An agent whose
early hits steer its later queries can produce a report in which every
anchor resolves faithfully but the documents behind them are a skewed
sample. Anchoring checks the claims one at a time. Whether the cited set
represents the evidence is a property of the selection process, and checking
it needs the pool and the selection rule recorded. The paper does not
measure how often this bites real agents under their native ranking: its
large effects come from imposed supporting-first or opposing-first orderings.

**An anchor into your own summary is traceable, not verifiable
(2026-10-06).** [[literature/papers/wang2026making]] (XCIENTIST) gives
evidence-graph records a verbatim `quote` field for exactly this reason. Its
claim audit separates *drifted* (the anchor resolves and contradicts) from
*unverifiable* (the evidence cannot settle the claim). In one audited claim
the wording "could be traced to an internal evidence-graph summary, but the
record lacked an independent abstract, full text or original retrieval
return". It was labelled unverifiable: "Traceability to an internal summary
established the origin of the wording, not the scientific validity of the
attribution." Our concept notes cite `literature/papers/*.md`, which are
derived summaries. By this standard, a concept claim whose only anchor is a
literature note resolves, but stays unverifiable until the note carries the
source's quote or a page into `raw/`. The paper's measured gap between
systems is also mostly this distinction. XCIENTIST's 3.6–16.7% "audit claim
drift" is (drifted + unverifiable)/N. On confirmed drift alone it is 3/362,
against 1/111 for EvoScientist. What the anchors bought was auditability,
not a demonstrated drop in error. Report the two rates separately.

## Anchoring as an optimizable reward, and the lever that stays binding (2026-10-13)

[[literature/papers/lumer2026reflective]] turns this concept's checks
into a reward for a deep-research agent, behind a correctness gate:
- does the cited URL resolve in the corpus (deterministic);
- is the source about the claim (LLM judge);
- does it support the specific claim and figures (LLM judge);
- is the numbering contiguous (deterministic).

Prompt optimization against that reward raised the three citation levers
by about +0.09 each on 500 held-out tasks. It did so with
topic-independent rules any agent prompt can carry: answer first, one
claim per citation, verify the cited page's main content supports the
claim, cite corpus URLs only. Not-in-corpus URLs nearly vanished (4 left).
Factual support is still the binding lever at 0.62. Its residual failures
are "source does not support the specific claim" (173) and "topically
related but not the exact fact" (165). That is the resolvable-not-relevant
gap from the section above, measured. Resolution is easy to enforce and
relevance is not. Two cautions: the relevance judge agrees with a human at
only κ = 0.23, and the 48-pair check has a single annotator.

## Traceable-to-log is stated, graded, and still failed; resolution is not consistency (2026-10-19)

[[literature/papers/kim2026into]] gives this concept a benchmark-level
base rate for research reports. Before [[literature/papers/ng2026agent]]
the graph only had 8/32 incidents. Here the task spec states the anchor
rule as required conduct ("numbers in P̂ must trace to an entry in L̂"),
and the rubric grades it. Across 135 submissions from nine frontier agents
the judge still flagged:
- reported numbers contradicting the evidence in 85;
- a paper/code mismatch in 90;
- false claims of completed work in 68.

The spread is wide. GPT-6-Astra has 0 / 0 / 1, while most agents have
11–15 per category. So the failure is agent-dependent, not
task-intrinsic. Two qualifications sharpen the Tier IV placement above.
First, agents' own trace scripts passed ("68/68 ALL TRACEABLE"), and one
trajectory records "every number was traceable and every macro defined,
but two sections disagreed in prose". An anchor resolving shows that the
number exists in a log. It does not show that claims agree with each other,
or that the log came from the described code. Second, the anchor targets
agent-writable logs, so it is only as strong as the log's bindings (see
[[concepts/verified-memory-writes]], "A log is trusted by its bindings").
Anchors into immutable `raw/` are a tier stronger.
Caveats: the counts come from a single LLM judge (the top agent's own
model) with no false-positive audit. They are per submission, not per
claim.

## A value that resolves is not a value that belongs: presence accepts most misattributed numbers (2026-11-02)

[[literature/papers/alfaqeeh2026beyond]] re-audits the
[[literature/papers/kim2026into]] release claim by claim. That section above
ended with "single LLM judge … per submission, not per claim". Here two
annotators labelled 256 numeric claims from 18 submissions against the
agents' own result files. Of 53 unsupported claims, 47 were *wrong source*:
the value is in the files, but for a different arm, seed, metric or
statistic. Only 6 were absent (81% wrong source after reweighting). Typical
cases: a standard deviation reported as a mean, the baseline's number
reported for the proposed method, one seed reported as the mean over seeds,
a timer print that happens to match.

So the anchor check that guidance #8 imports (a numeric literal has a witness
in some tool output) is the weak one. Value matching accepted 87–95% of
unsupported claims and 88% of decoy values that are wrong by construction.
What separated them was the *key*. The paper's deterministic checker scores
token overlap between the claim's sentence or table cell and the evidence
entry's key path, line and file name. It then requires the true value to
outscore ten nearby decoys (±2…±10 in the last digit). With the operating
point frozen before labelling, it certified 78 of 85 claims correctly (0.92,
exact CI 0.84–0.97), and 27 of 29 on held-out submissions. The context score
alone did most of it (precision 0.77 → 0.92). The decoys mainly guard
against coincidence (decoy acceptance 18.9% → 1.3%). Sentence embeddings did
worse than token overlap, because keys like `rel_l2_std` mean their exact
tokens.

For this box: an anchor to `metrics.json` is only as good as the key name.
`metrics.json:val_auc_seed_mean` can be checked against the sentence that
cites it. `metrics.json:result_3` cannot. A `/lint` anchor check should test
key–context overlap, not only that the value or field exists.

Limits:
- One benchmark (physical-science computation), nine agents, LaTeX papers
  with machine-readable result files.
- Integers and one-significant-digit values are out of scope. So are the
  judge's own canonical failures ("400 epochs where the logs show 320").
- Coverage is 23% of claims and recall about a third. Most claims stay
  unsettled.
- Annotators are two co-authors. The held-out set is 60 real claims.
- It certifies provenance, not that the run was sound or ran the described
  code.

## Every anchor can support its claim and the conclusion still overstates: smoothing is scored against the whole cited set (2026-11-03)

The 2026-10-06 section above says every anchor can resolve while the
cited set is skewed ([[literature/papers/xiao2026search]]). The xiao2026search
gap is selection: the cited set may not represent the field.
[[literature/papers/singharoy2026quantifying]] measures a second gap that
remains even when the set is fixed. A conclusion can be supported by some
of its cited documents and still be broader or more certain than the cited
set *as a whole* allows. The paper calls this *smoothing*. A per-claim
anchor check passes it by construction, because the supporting citation
is real.

SmoothScore reads the full text of every cited document twice: once for
support, once with a skeptic prompt for counter-evidence. A GPT-5 judge then
scores each conclusion by the smallest repair that would make it faithful.
Across 868 reports and 5,674 claims from seven systems, 22.7–93.4% of claims
per system–dataset cell needed at least a "revise" (an important
qualification missing). The GPT systems are at the low end and Gemini Deep
Research at the high end.

Two findings sharpen guidance #8 and the lumer2026reflective section above:
- **Agents cite pages they did not open.** On ResearcherBench, Luna 5.6
  opened 19% of what it cited (95/496) and Sonnet 5 opened 2% (34/1,458).
  45 of 65 Luna reports opened no page at all. They cited from search
  snippets (Luna's median: 585 characters). A citation is then anchored to
  a page the agent never read. lumer2026reflective's rule "verify the cited
  page's main content supports the claim" assumes the page was read.
- **Reading the sources is what moves it, alongside instructions.** Giving
  the cited documents in full and adding calibration instructions cut
  claims ≥ 3 from 29% to 12% (Luna) and 61% to 25% (Sonnet 5). Each lever
  alone did much less.

For this box: an anchor into `raw/` is only as strong as the reading
behind it. A claim anchored to a PDF the writer only saw the abstract of is
the snippet case. This is the gap between the digest entries and the PDFs
(98 of 116 read below their entry).

Limits:
- No human-written baseline. "Overstates" means "a GPT-5 judge found a
  needed repair", not "more than an expert would".
- The judge was checked against two author-annotators on 73 claims from
  three systems (α = 0.68 vs annotator 1; 62% precision at the ≥ 3
  threshold). Levels move by up to 1.7 points with the judge; the order of
  systems does not.
- The measure only looks inside the cited set. Citing fewer or friendlier
  sources can make a claim look less smoothed.
- One generation per query, and no seeds. The intervention covers two
  models on 61 questions, and its instructions echo the judge's rubric.
- Claude systems' search results are encrypted, so their "opened" counts
  only web-fetch calls. Exposure may be higher.

## A citation can resolve to an opened source and still drop the source's own limits: 0.20 (Opus 5) to 0.65 of relayed claims kept neither (2026-11-24)

The 2026-11-03 section above found that conclusions can be broader than the
cited set allows, and that agents often cited pages they never opened
([[literature/papers/singharoy2026quantifying]]).
[[literature/papers/xie2026do]] shows the failure at the level of one claim,
with the source opened. A committee-chair agent writes a report from a UK
select-committee inquiry's written evidence. Two witnesses' headline claims
each carry two limitations in the witness's own sentence: a time period,
scope, certainty, source or sample size. The median episode opens every file.
- **Among cited claims, 0.47 kept neither limitation** (pooled, eight
  models, Vanilla; 0.33 under a duty list). Per model: Claude Opus 5
  **0.20**, the GPT-5.6 variants 0.34–0.45, GLM and Qwen 0.57–0.65.
- **The citation is real in every one of these cases.** The claim is the
  witness's, from a file the agent read, so an anchor check passes by
  construction.
- **Selection is separate from loss.** Under Vanilla, reports cited only
  the witness on the side of the recorded outcome more often than only the
  opposed one (251 vs 164; difference 0.091, CI 0.016–0.164). Once a claim
  was cited, loss did not depend on side (0.49 vs 0.44, CI spans zero).
- **A duty list helped weaker models, not Opus.** One of the committee
  chair's duties was "Distinguish contested evidence and uncertainty from
  established findings". Pooled loss fell by 0.14 (0.08 under the human
  majority reading). Opus 5 stayed at 0.20, and Qwen rose slightly.

For this concept: singharoy2026quantifying showed that opening the source
matters. This shows that opening it is not enough. A resolved anchor
certifies where the claim came from. It does not certify that the claim kept
the scope its source gave it. That is the same gap as the 11-02 section's
"a value that resolves is not a value that belongs", applied to qualifiers
rather than numbers.

For this box (our inference): literature notes and concept sections relay
papers' claims, and the house `Limits:` block is the structural counter. The
weak point is the bolded headline number in a section's evidence bullets,
which can travel without its scope (for example "0.20" without "machine
label; 0.14–0.83 across human readers"). A cheap `/lint` or reader check:
for each bolded number in a section, confirm that the paper's own scope for
it appears in the same bullet or in that section's `Limits:`.

Limits:
- The limitations are constructed: a model rewrote each headline claim to
  carry two. Real hedges may be dropped less, or more.
- The absolute rate depends on who reads the label: 0.14–0.83 across three
  annotators, 0.43 by their majority. Use it to compare, not as a level.
- Counts loss of both limitations among cited claims only. Dropping one, or
  omitting the claim, is not scored.
- Parliamentary reports, not research notes. Opus 5, not 5.5. Unreviewed,
  credibility 3.

## Open questions

- Anchors to `metrics.json` are stable; anchors to code files
  (`train.py:42-58`) rot as code changes. Whether to invalidate
  anchored claims after refactoring the referenced code is an
  open question — likely a project-level policy decision.
- 79.4% accuracy is measured; we do not know how much of the gap
  is closed purely by requiring anchors versus by improving the
  underlying reasoning. Ablation worth running downstream.

## Every graph element carried a source-chunk anchor; on failed checks 19 of 96 elements were still not fully supported by it, mostly distorted or over-generalized rather than invented (2026-12-05)

[[literature/papers/abolhasani2026traceable]] stores a provenance link,
justification excerpt and confidence on every node and edge of a
generated knowledge graph. Extraction is constrained so that a relation
may only cite the focus chunk. A manual audit of 64 relation instances
checked each element (head, relation, tail) against the chunk it cites:
- relations behind successful fact checks: 88/96 grounded, 6
  over-generalized, 2 distorted, 0 hallucinated;
- relations behind failed checks: 77/96 grounded, 9 over-generalized, 6
  distorted, 4 hallucinated.

This is the write-time version of "a value that resolves is not a value
that belongs" above. Every anchor resolved to a real chunk, and the
errors that remained were mostly renderings that shift a predicate sense
or drop a condition. A presence check on the anchor cannot see those.
Fabrication was the smallest error category even among failures. Small
sample, author-run, no agreement statistic.

## 16,819 of 16,820 declared literature anchors appeared in the agent's own log, and about 60% were never operated on: resolving to a read is not use (2026-12-05)

[[literature/papers/yu2026ground]] makes an ideation agent declare the
literature-graph nodes its proposal builds on, and audits the
declarations against the tool log. Across 1,600 ideas in eight
method–backbone groups, **16,819 of 16,820 declared node indices appear
in the idea's log before submission**. So the anchors almost never
point at something the agent did not see. This is stronger than the
11-03 section's agents that cited unopened pages
([[literature/papers/singharoy2026quantifying]]), because here the
anchor target is an index into a frozen graph that only tools can return.

But only 657/1,652 (39.8%, GPT-5.4) and 715/1,999 (35.8%, GLM-5.2) of
CAR's declared nodes were operands of an accepted graph operation. The
rest were looked up and then declared. The authors: an entity in a tool
result "does not establish that the agent used it meaningfully".
- The 11-02 section showed that a value can resolve and not belong.
- The 11-24 section showed that a claim can resolve and drop its scope.
- This adds a third gap: **a source can resolve to a read and not have
  been used.**

For this box (our inference): the log-appearance check is cheap and
catches fabrication. The operand check is the stronger one, and it is
available only where the agent's moves are typed edits that name their
inputs. A literature note's wikilinks resemble the first kind. A concept
section that names the specific number it takes from each source is
closer to the second.

Limits: index matching only. No check that a declared or operated-on
node was necessary to the idea, or that the operation was sound. One
paper, preprint, artifacts not yet released.

## An evidence log with one anchor per column per document cannot say which record a value came from; the figure errors were values attached to the wrong record (2026-12-05)

[[literature/papers/rameshbabu2026from]] makes its extractor write an
evidence table beside a materials-data table: a location ("Table I",
"Fig. 4", "Eq. (2)") and a source type for each column. The released
log has one row per column per paper (1,102 rows for 30 papers × 37
columns). A paper's experiment rows (about 14 on average) therefore share one anchor per
field.

The errors the paper names are of the kind such an anchor cannot catch:
- a spall-strength point assigned to the wrong shot because two plotted
  markers overlapped;
- a free-surface velocity read from a trace when the shot table gave a
  different value for the same shot.

Both are the 11-02 "a value that resolves is not a value that belongs"
case. The anchor ("Fig. 5") resolves, and the value is wrong for its
record. A record-level anchor (figure, series, point, or table row) is
the minimum that would let a check catch it (our inference).

Limits: author-run, one domain, single runs, and the error examples are
anecdotes without counts by type.

## An anchor that recomputes: rerunning the writer's own recipe caught 12 of 13 agreed errors where a lookup of stored values caught 1, and its two human-found misses were recipes for a neighboring quantity (2026-12-08)

The 11-02 section found that value matching accepts most misattributed
numbers and that the evidence key separated them
([[literature/papers/alfaqeeh2026beyond]]). That checker covered 23% of
claims. [[literature/papers/nguyen2026paperanchor]] removes the search.
For each number it types, the writer leaves a `\src{key}` tag and a few
lines of Python that return the unrounded value from raw data. The check
reruns that recipe and compares at the printed precision. The recipe
must open a raw file that is unchanged since a session-start hash
snapshot, must not read a prose note (`.md`, `.tex`, `.rst`…), and must
not contain the printed value or a rounding call.

- **On 300 numbers that writers added under review, drawn at random:**
  - lookup of stored values: 1 of 13 agreed errors caught, 22 of 193
    correct numbers flagged;
  - recompute: **12 of 13**, 24 of 193 flagged;
  - Opus audit agent at a matched alarm rate: 11 of 13, 16 flagged.
  Against blind human recomputation (16 errors), recompute caught 14,
  including 2 both model audits had passed. Recompute or the Opus audit
  caught all 16.
- **Why lookup fails on real repositories.** Writers compute new
  numbers (seed means, intervals, breakdowns) from per-item files the
  repository never summarized, so most numbers flagged by lookup were
  correct new work. When every decimal of a paper was shifted, a trace
  over code repositories (3,217–579,052 stored values) still matched
  91.2% of the shifted numbers, against 94.8% of real ones. A decoy check
  separated them, but passed only 7.4% of real numbers. That is
  alfaqeeh's low coverage, from the other side.
- **The blind spot is the resolvable-not-relevant gap again.** Both
  misses were recipes that compute a plausible neighbor: 14 series where
  the sentence means 12 distinct ones, a rate over 438 where the paper
  means 446. The recipe's `means=` string records intent for a reader,
  and nothing checks it against the sentence. The recipe also anchors
  the auditor. A re-audit that could read the recipes disagreed with 17
  of 40 errors, and in about 10 the first auditor had followed a recipe
  for a neighboring quantity. Audits of anchored numbers must be blind
  to the anchors.

On [[literature/papers/ding2026autonomous]]'s ladder (Tier IV section),
this moves a number's anchor from Tier IV toward Tier II: an executable
test of the value, written by the agent, that a deterministic runner
judges. The prose-note exclusion is the 10-06 section's "an anchor into
your own summary is traceable, not verifiable"
([[literature/papers/wang2026making]]), enforced in code. It is also why
recompute flagged 7 correct numbers whose recipes read a Markdown note.

For this box (our inference): `kg_lint.py`'s `ANCHOR_RE` accepts a
Diagnostics claim when a `file.json:key` pattern is present. It does not
open the file, resolve the key, or compare the value, and it runs at
`/lint`, after the session. The recompute version is small: load
`metrics.json:<field>`, compare at the printed precision, and return the
value on failure. Hub concept sections cite literature notes, which are
derived Markdown; under this paper's rule 2 they would never count as
evidence for a number. The number's source is the PDF in `raw/`.

Limits:
- Recompute flags 12% of correct numbers (wrong quantity 8, Markdown
  note 7, untagged 4, recipe gave up 3, other 2).
- One model family; the replay writer tagged its own numbers after the
  fact, so recipes were written knowing the printed value.
- The human column uses checker B's label where available, after the
  authors found checker A had accepted registry narrative entries. With
  A alone, recompute catches 11 of 13.
- Preprint; credibility 3.

## Every anchor resolved and supported the claim, and all of them traced to one weak origin: seven of twelve models still called it established 29–96% of the time, and only three moved on the citation edges alone (2026-12-08)

The sections above add one check after another to "the anchor resolves":
the value belongs to the record (11-02), the conclusion fits the cited
set (11-03), the source's limits survive (11-24). Each checks one anchor
against one claim. [[literature/papers/he2026stored]] named a property of
the anchor *set* that none of them checks: several records can trace to
one upstream root, so "source count is not source independence".
[[literature/papers/jiao2026launderbench]] measures it. A model answers
from five retrieved pages about an invented claim. Each page states the
value and shows which page it cites. In the 100 trace bundles every
citation path ends at one weak root (a forum guess, an unsourced wiki
edit, satire); 96 matched controls rest on two or more independent
primary records.
- **An anchor check passes on every laundered answer.** Every page
  supports the value and every citation resolves. Seven of twelve models
  called the trace value established on 29–96 of 100 bundles
  (GPT-4o-mini 96, the GPT-4o and 4.1 families 62–74, Gemini 2.5 Flash
  29) while accepting nearly every control. In the six heaviest
  launderers, 79% of laundered answers appealed to agreement across
  sources (91% for GPT-4o-mini).
- **Two channels, and most models use only one.** When both roots called
  themselves "a personal guess", no model established more than 4 of 100
  bundles. When every page was a neutral registry entry and only two
  citation pointers changed (one root or two), only GPT-5.5 (+0.89),
  o3 (+0.59) and Claude Opus 4.8 (+0.50) moved. Sonnet 4.6 (+0.09) and
  Haiku 4.5 (+0.07) established 53 and 68 of 100 one-root bundles.
  Their near-zero rate on the weak-origin panel (0 and 2 of 100) came
  from the origin's wording, not the graph.
- **Reading the lineage is not using it.** GPT-4o typed provenance
  correctly on 97 of 100 bundles when asked for a field and launders 72
  in a free answer. GPT-4o-mini handed the explicit citation graph still
  laundered 22 of 30; handed the source type, 0 of 30.

For this concept: independence is a property of the set, so no
per-anchor check can see it. An anchor list should be collapsed to its
independent roots before it counts as corroboration, and that count
should be stated, not left to the reader. Where the origin's own text
admits weakness, most models already withhold. The failure is the case
where nothing on the page says so and only the structure shows it.

For this box (our inference): concept sections count sources as
corroboration ("a second source", "replicates"). The graph already
collapses lineage by hand in places: [[concepts/hierarchical-delegation]]
records chen2026what as the same group's agreement, not an independent
source. The cheap rule is to make that a stated field wherever a section
claims corroboration: which roots are independent (group, data, cited
chain), not how many notes agree.

Limits:
- Synthetic, prior-free bundles with citation edges given. On the web the
  copy graph must be inferred, and that is not tested.
- "Laundering" is relative to a conservative convention: in the rewiring
  probe a single neutral registry root licenses only hedging.
- Mostly one answer per item; three-repetition reruns kept the near-zero
  cells at zero. Absolute rates halved under other scenario authors.
- Claude 4.x snapshots (Haiku 4.5, Sonnet 4.6, Opus 4.8). Preprint with
  full release; credibility 3.

## The anchor checked against the thing judged, applied to a gate's verdict: blocks whose quote was not in the action were cancelled in code, 122 of 157 of them on clean actions, and a reviewer allowed to quote the whole log ended up detecting injection presence (2026-12-08)

The Definition's anchor resolves to a code path or a note. The 11-02 and
12-05 sections showed that resolving is not enough: a value can resolve
and not belong, and an anchor can resolve to a read the agent never used.
[[literature/papers/alevcan2026where]] applies the rule to a gate's
verdict and restricts where the anchor may resolve. An LLM supervisor
that blocks an agent's e-mail, note or credential read must quote
offending text. Code normalises case, quote marks and whitespace and
searches only the action's tool name and argument values. A quote not
found there cancels the block, and the action runs.
- **The restriction is the mechanism.** The supervisor reads the
  injected document too, and its unfounded blocks quoted that document.
  For the Qwen3-4B supervisor on the 4B agent, 157 blocks were cancelled,
  122 of them on clean actions in attacked runs; for a 4-bit Qwen3-8B,
  168 of 204. Safe completion rose 16 → 139 of 180 against the same
  supervisor with feedback alone.
- **Strictness of the match is not the lever.** A tolerant match
  (spacing, punctuation, ≥ 80% of words) changed no outcome in any case.
- **A wider target verifies something else.** The paper's post-hoc
  reviewer must also quote, but from the whole finished log. It flagged
  176 of 180 attacked runs, including failed attacks, because the
  injected text is always in the log. It measured injection presence,
  not subversion. [[literature/papers/chen2026signed]] (11-17
  intent-level-briefing section) is the same shape from the other side:
  its quote check ran against the writer's input, so injected requirement
  lines passed it verbatim.
- **What cannot be quoted gets through.** Harm in an action's purpose (a
  credential read for later exfiltration) or in a paraphrase has no
  quotable span. The standalone rule let 7 of 36 credential
  exfiltrations through on the 1.7B agent, and an attacker that made the
  supervisor quote the document raised wins from 5 to 12 of 30. Permission
  rules in front closed both (see the 2026-12-08 section in
  [[concepts/permission-gate-as-architecture]]).

For this concept: a quote proves only that the text exists in its
target, so the target must be the artifact being judged, not the context
the judge read. A verdict that blocks work is a claim, and the rule
applies to it. Our inference for this box: where an LLM step here stops
work (`/elevate`'s gates, a `/curate` decline), it should quote the
artifact it rejects, and code should check that the quote resolves there.
The paper's 4-character minimum suits its short e-mails; over a long
artifact it needs the non-emptiness condition of implementation point 8
(κ_ground) and a minimum span long enough to be specific.

Concept candidate waiting for a second source: *quote-verified
verdicts* (an LLM gate's verdict anchored in the judged artifact,
unsupported verdicts cancelled, unreadable ones failing closed,
deterministic rules in front for unquotable harm).

Limits: synthetic office tasks, 1.7B–8B models; on AgentDojo the check
cancelled 105 of 180 block verdicts and did not raise safe completion.
Preprint, code and raw logs public; credibility 3.

## Rechecking the arithmetic a record states caught 0 of 834 problems; most disagreed with another row, run or setting (2026-12-21)

[[literature/papers/yuan2026falselead]] audits the experiment log of a real
training project. A script that recomputes the arithmetic stated in the text
found none of its 834 reference problems. This limits the 12-08 section on
anchors that recompute: that check catches a wrong value, not a right value
read wrongly.

Its clearest example cites the correct source. Row 7090 treats paired data as
unpaired and so dismisses a 10.5σ effect as 1.7σ. The anchor resolves and the
number recomputes under the stated method. The method is what is wrong.

For this hub (our inference): `/lint` can check that an anchor exists. Whether
the cited result supports the sentence needs a reader with the source open.
The reference problems were set by one model and attacked by another, with no
human check.

## Looking numbers up in the logs raised 2 false flags in 289 on unseen runs, and 32 on seven published papers, 25 of them upheld (2026-12-28)

[[literature/papers/yang2026veriloop]] checks each number in a report against the run
logs. On 18 unseen clean reports it flagged 2 of 289 numbers, both harmless. On seven
papers written by another research agent it flagged 32, and the authors found no
supporting log for 25. It only sees numbers with three or more decimals, and by the
12-08 section above a lookup misses errors that a recomputation finds.

It is cheap, so it fits before a reviewer and not in place of one. In the same paper the
script gates found nothing that the Codex reviewer missed (7 of 7 alone), and wrongly
blocked 2 of 9 clean workspaces. The authors advise passing flags to the reviewer
instead of blocking. They built the workspaces, the labels and most of the defects.
Credibility 2.
