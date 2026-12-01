---
kind: paper
title: "The Elephant-Goldfish Model for Software Design Review: What a Fresh Reviewer Can See"
authors: ["Sabry E. Farrag"]
institutions: ["University of East London (School of Architecture, Computing and Engineering)"]
year: 2026
venue: "arXiv 2611.32668 (cs.SE), v1 2026-11-24, preprint (12 pages; Online Resources 1 and 2 referenced as separate files)"
peer_reviewed: false
url: "https://arxiv.org/abs/2611.32668"
code_url: null    # Online Resource 2 (transcripts, reports, detection labels, scripts) is said to "accompany this article"; not in raw/, not located
citations: null
source: "raw/papers/farrag2026elephantgoldfish.pdf"
added: "2026-12-01"
relevance: 3
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/evidence-gated-completion]]"
  - "[[concepts/hierarchical-delegation]]"
  - "[[concepts/intent-level-briefing]]"
  - "[[concepts/information-firewall]]"
tags: ["design-review", "fresh-context-review", "context-isolation", "absence-faults", "omitted-decisions", "agreement-conformance", "seeded-defects", "equivalence-test", "multi-stage-review", "consolidation-loss", "llm-judges", "sham-controls", "rogan-gladen", "single-author", "scripted-transcripts", "opus"]
---

# The Elephant-Goldfish Model for Software Design Review: What a Fresh Reviewer Can See

## TL;DR

Google's Elephant-Goldfish Model (EGM) plugin drafts a software design
in one long session (the elephant) and has fresh sessions (goldfish)
review it without the drafting conversation. This paper seeds nine
defects into each of 47 public design documents and writes a scripted
drafting conversation for each. Three defects are omitted decisions,
three violate a requirement stated only in the conversation, and three
are visible in the document. The same Opus model reviews each document
with the conversation (C1, framed as its own earlier exchange) and
without it (C2), 3 runs each. EGM v0.1.1 runs once per document in
Claude Code with Opus (C3) and in OpenCode with MiMo (C4).
Three model-family judges score detection, calibrated on planted and
sham findings.

Five results matter for this graph:

1. **The omission contrast is the real finding.** With the
   conversation, 401/423 omitted decisions were found (94.8%), against
   264/423 (62.4%) without it (Table 3). Adjusted difference 32.6 points
   [23.6, 41.4] at 98.33%. 36 documents favoured access, 10 tied, 1
   went the other way. In a rotated held-out reanalysis, for omissions
   two C2 runs missed, the third C2 run found 11/140 and C1 found
   121/140. It held with transcripts about 5× longer: 124/135 on 15
   documents (long minus short −4.4 points, interval includes zero).
   Pooling did not substitute for the record. The union of three
   document-only runs found 98/141 omissions (69.5%, Table 5, our
   arithmetic).
2. **The 98.3% is a manipulation check, not a finding.** Conflict seeds
   were kept only if document-only probes missed them. The scripted
   transcript stated each governing requirement once, explicitly. So
   416/423 with the transcript against 1/423 without it is close to
   true by construction. The paper says this itself (§4.1).
3. **The record cost nothing on document-visible defects.** 370/423
   (87.5%) with the conversation against 374/423 (88.4%) without.
   Equivalence intervals −2.9 to +4.5 points, inside the 15-point
   margin and supporting about a 4.5-point one (§6). The fresh read
   showed no advantage on the defects it is meant to find. The
   self-preference rationale for a cold read was not tested: the C1
   reviewer did not write the design.
4. **Five stages recalled less than one reviewer, at 5× the time, but
   the deficit depends on the judge revision.** C3 found 190/423
   (44.9%) against C2's 639/1,269 (50.4%), adjusted −7.8 [−12.5, −3.3]
   under the v4 judge. The v4 wording was developed on C3's first 12
   documents after v3 exceeded its sham threshold there. On those 12
   the contrast is +1.9, and on the 35 held out it is −11.1. Under v3
   it is −3.9 with an interval that includes zero (Table 4, §4.2). Time
   was 9.03 against 1.81 minutes (geometric means), a ratio of 5.0.
   Consolidation lost detections. EGM's stage reports pooled with its
   final report reached 52.0%, against 44.9% for the final report
   alone, though sham credits rose from 11/282 to 24/282.
5. **Naming the defect kinds did not substitute for the record.** A
   post hoc generic request (C2G) dropped the list of defect kinds.
   Omissions 266/423 vs 264 directed, conflicts 1/423 in both, visible
   357 vs 374 (Table 3). The list bought about 4 points on visible
   defects and nothing on omissions. C2G ran a week later on a newer
   Claude Code release.

## Claims

- Starting a fresh session and deciding what it may read are separate
  engineering choices. A cold read tests whether a design communicates.
  A check against recorded decisions tests whether it keeps them.
- Access to the drafting conversation recovers omitted decisions and
  is needed for conflicts with conversation-only requirements, at
  little measurable cost on document-visible defects.
- EGM's multi-stage report takes about five times the machine time of
  one directed fresh review and shows no recall advantage under either
  judging procedure.
- Tool builders should label each finding by the evidence needed to
  verify it: two passages in the draft, a decision in the conversation,
  or a spec claim plus a referenced file.
- A benchmark should store the paraphrase, each finding's evidence and
  its disposition. The next measure is whether engineers accept a
  finding and whether the edit fixes the design.

## Methods

- **Documents.** 469 candidates from EGM's design directory and other
  public repos; 154 met inclusion rules. 7 pilot and 11 historical-set
  documents held out. Sample of 48, all 11 remaining EGM documents plus
  37 others; one failed seeding after 12 attempts. 47 documents from 31
  repositories, equal weight. Weighting by frame size moved each
  contrast by ≤1.6 points.
- **Seeding.** A seeding agent placed 3 omitted decisions, 3
  conversation-only conflicts and 3 document-visible defects
  (contradictions, missing failure cases, wrong facts) per document.
  Conflict seeds caught by document-only probes, three of them using
  the single-reviewer procedure, were rejected. Omissions had no
  visibility filter.
- **Transcripts.** A separate writer session wrote both sides. Each
  removed decision and governing requirement appears once, with 7–8
  distractor agreements in the same form. Main transcripts 1,802–2,429
  words. Long arm 9,912–11,021 words on 15 documents.
- **Conditions (Table 2).** C1 and C2: one Opus reviewer, same request
  naming the kinds of defect sought, 3 runs per document (141 reports
  each). C1 also gets the transcript "as its own earlier exchange", so
  access and authorship framing change together. C3: EGM v0.1.1 in
  Claude Code with native persona subagents. C4: the same skill files
  via OpenCode with MiMo. Both use the uninterrupted preset, an empty
  reading list and no repository code. One run per document. C1L (long
  transcript, exploratory) and C2G (generic request, post hoc). The
  Opus and MiMo versions are not named in the main text.
- **Historical arm.** 11 pre-fix documents, each with one defect
  anchored to a later correcting commit, one review per main condition.
- **Judging.** Judges from three families (Opus, GLM, Qwen) see neutral
  IDs and shuffled real and sham defect descriptions. Credit requires
  unanimous screening or confirmation by two judges. A fourth family
  wrote positive controls, planted alone and inside other findings; six
  shams per document are the negatives. Under v4: 3,362/3,384 planted
  recovered, 26/2,256 shams credited, Fleiss' κ 0.954 on real cells.
  The author "briefly reviewed" judge outputs. There are no independent
  human labels.
- **Inference.** Within-document paired contrasts. Rogan–Gladen
  adjustment (p−f)/(s−f) per condition and type. 2,000-resample
  document bootstrap. GEE as a second implementation. TOST with a
  prespecified 15-point margin. 98.33%/96.67% intervals for the three
  transcript contrasts, 95%/90% for the workflow and configuration
  contrasts. "The design freeze was locally timestamped."

## Results

- **Detection by type (Table 3, v4).**

  | Reviewer | Omitted decision | Conversation-only conflict | Document-visible |
  |---|---|---|---|
  | C1 transcript | 401/423 (94.8) | 416/423 (98.3) | 370/423 (87.5) |
  | C2 document only | 264/423 (62.4) | 1/423 (0.2) | 374/423 (88.4) |
  | C3 EGM–Opus | 76/141 (53.9) | 2/141 (1.4) | 112/141 (79.4) |
  | C4 EGM–MiMo | 77/141 (54.6) | 6/141 (4.3) | 117/141 (83.0) |
  | C2G generic | 266/423 (62.9) | 1/423 (0.2) | 357/423 (84.4) |

- **Contrasts (Table 4).** Omission C2−C1 adjusted −32.6 [−41.4,
  −23.6], v3 −31.2. Visible C2−C1 +0.6 [−3.3, +4.7], v3 +1.8. All-type
  C3−C2 −7.8 [−12.5, −3.3], v3 −3.9. C4−C3 +3.8 [−0.6, +8.4].
- **Which omissions.** Of 141 removed decisions, C2 found 79 in every
  run, 19 sometimes and 43 never. C1 found 110 of the 129
  opportunities on those 43. EGM found 9 (C3) and 7 (C4) of the 43.
- **Workflow restricted to omissions and visible defects.** Adjusted
  −11.2 [−17.7, −5.3]; equivalence then fails. Observed rates 188/282
  (66.7%) for C3 against 638/846 (75.4%) for C2 (our arithmetic). The
  all-type figure is diluted by conflicts that neither condition can
  see.
- **Against the generic reviewer.** C3−C2G adjusted −6.4 [−10.8,
  −2.3] under v4 and −1.5 [−5.7, +2.5] under v3. C2G overall
  624/1,269 = 49.2% (our arithmetic). Time ratio 6.1.
- **Pooling (Table 5).** Union of three C2 runs 230/423 (54.4%) at a
  combined 5.79 minutes, against C3's 190/423 at 9.42 (arithmetic
  means). The pool shows a reader about 69 findings before
  deduplication. EGM-only detections 11, 9 of them omissions. Pool-only
  51, 19 of them visible defects. 182/423 found by neither, 138 of them
  conflicts.
- **Report contents.** 21.3 findings per EGM report against 23.0 for
  C2, of which 17.72 and 18.46 matched no seed. Their correctness was
  not judged.
- **Configuration.** C4 found 200/423 (47.3%). It took 59.65 minutes
  per review (6.6× C3) and returned 9.1 more unmatched findings. Model,
  harness and dispatch change together.
- **Historical fixes.** C1–C4 flagged 3, 4, 3 and 5 of 11 real defects.
  With one review each, these counts do not discriminate.
- **Worked trace (§4.3).** In one EGM run, the comprehension reader's
  question about where a support table lives survived consolidation as
  an action item. This is one post hoc case, chosen by lexical order.

## Critique / open questions

- **Against the digest entry: at.** Every number in the Summary is in
  Table 3 or §4.2. Two qualifications:
  - "98.3% of violations of conversation-only requirements" reads like
    a capability result. It is the seeding filter's manipulation check
    (seeds were selected to be invisible without the transcript, and
    the transcript states each one once).
  - "Recalled less" is distinguishable from zero only under v4. v4 was
    developed on the first 12 C3 documents, where C3 was ahead (+1.9).
    Under v3 the interval includes zero. The abstract says this
    correctly.
  - The Why's "give the conversation when the check is about preserved
    decisions" is supported, with one confound. Access and "this was
    your own exchange" framing change together. Whether a short
    decision record works as well is the paper's own open question
    (§5.1).
- **The transcript is the easy case.** Each decision appears once,
  explicitly, in a 2k-word scripted exchange. Real drafting sessions
  revise decisions and bury them in tool output (§6). The long-transcript
  arm adds bulk, not reversals. So 94.8% is an upper bound for a real
  conversation. Whether a reviewer can tell the final decision from an
  abandoned one is untested.
- **The goldfish's claimed advantage was not tested.** The rationale
  for a cold read is self-preference and anchoring (Panickssery et al.
  2024). C1 reads someone else's design with a transcript framed as its
  own, so it is not the author session. The "genuinely continuing
  author session" arm is named as future work. The equivalence on
  visible defects therefore says that *access* to the record costs
  nothing. It does not say authorship costs nothing.
- **Judge validity rests on constructed controls.** Planted findings
  written by a fourth model family and shams are not the reviewers' own
  phrasing. On 114 cells where v3 and v4 disagreed, two extra
  adjudicators split on 81 (§6). That matters for the small workflow
  contrast, not for the 32-point omission contrast, which held under
  both.
- **Shared model family.** Opus prepared materials, reviewed in C1–C3
  and is one of three judges. The two outside judges partly address it.
- **EGM was run outside its design.** There were no reading list, no
  code, no human resolution step and one run per document. EGM's
  technical-critic stage is meant to check specs against code, and no
  seeded defect needed code. The workflow result is a document-only
  baseline, as the paper says.
- **Directed request as the baseline.** C2 was told which defect kinds
  to look for, which favours it over EGM. The post hoc generic C2G
  keeps most of the gap under v4. Under v3 it does not.
- **Consolidation loss is suggestive, not clean.** 44.9% → 52.0% when
  stage reports are pooled, but sham credits doubled. Some of the gain
  is a longer list giving judges more chances to match. Still, 9 of 43
  hard omissions reached EGM somewhere, and the pool-vs-final gap is
  consistent with [[literature/papers/xie2026do]]'s finding that the
  synthesis step loses material.
- **Connections in the graph.**
  - [[literature/papers/waks2026what]] showed absence faults flagged by
    1–2 of 18 judges reading the package alone. This paper is the same
    split at larger n with reviewers rather than judges, and adds the
    arm with the reference supplied (62.4% → 94.8%).
  - [[literature/papers/lyu2026when]]: delegating *checking* captured
    most of a subagent gain. Here a single fresh check beat a
    five-persona pipeline.
  - [[literature/papers/piriyakulkij2026subagents]]: frontier models
    got no accuracy from isolation, at higher token cost. Here five
    isolated personas cost 5× the time for lower recall.

## Trust signals

- **Credibility:** 3.
  - For:
    - Within-document paired design, prespecified 15-point margin, TOST
      and multiplicity-adjusted intervals.
    - Judges from three families, blind to condition, calibrated on
      planted and sham controls; κ 0.954. The adjustment is reported
      alongside observed rates, and v3 is kept as a sensitivity
      analysis.
    - Honest reporting: the conflict result is called a manipulation
      check, the v4 development stage is held out and reported
      separately, and the abstract states the workflow difference is
      significant under one procedure only.
    - Data and scripts said to accompany the article (Online
      Resource 2), with analyses replayable without model access.
  - Against:
    - Single author, not peer reviewed. University of East London is
      not a known lab in this area.
    - No human labels. The design freeze is locally timestamped, so it
      cannot be verified.
    - Generative models drafted materials, reviews, judgments and the
      manuscript (disclosed). Opus is on three sides of the experiment.
    - Online Resource 2 is not in raw/ and has not been checked.
    - Model versions are not named in the main text.
  - Not 4: unreviewed, single author, materials unverified. Not 2: the
    design and reporting are well above a typical preprint.

## Follow-up

- **Relevance:** 3.
  - It is a clean second source for
    [[concepts/evidence-gated-completion]]'s absence-fault section: a
    reviewer without the agreed requirement misses about a third of
    omitted decisions and nearly all agreement violations, and adding
    the reference costs nothing on visible defects.
  - Useful evidence for [[concepts/hierarchical-delegation]] (a
    multi-persona pipeline with consolidation lost to one reviewer) and
    [[concepts/intent-level-briefing]] (context the reviewer lacks
    beat a list of what to look for).
  - Not 4: software design review, not research agents. The strongest
    number is partly by construction. Transcripts are scripted, and the
    workflow result depends on the judge revision.
- **Checks a future reader can run cheaply.**
  - Locate Online Resource 2 (arXiv ancillary files or the author) and
    confirm Table 3 counts from the detection labels.
  - Read the review prompts in Online Resource 1 to see how the
    transcript was framed as "your own earlier exchange".
- **Not in raw/.** Online Resources 1 (protocols, prompts, read-
  permission map of eight tools, sensitivity analyses) and 2 (data and
  scripts).
- **Candidates** (cited, not yet in the graph):
  - Song 2026b, "Cross-Context Review: Improving LLM Output Quality by
    Separating Production and Review Sessions" (arXiv 2603.12123), and
    Song 2026c, "When Does a Second Model Help? Cross-Model Review in LLM
    Verification" (arXiv 2610.01471). The fresh-session review
    evidence this paper builds on.
  - Jin and Chen 2026, "Are LLMs reliable code reviewers? Systematic
    overcorrection in requirement conformance judgement" (Automated
    Software Engineering 33:90). Peer reviewed.
  - Agarwal et al. 2026, "Spec-Driven Development as Prescribed and as
    Practiced" (arXiv 2608.25202).
  - Google 2026, the EGM repository (google/elephant-goldfish-model,
    v0.1.1), and Rensin 2026's essay for the design rationale.
