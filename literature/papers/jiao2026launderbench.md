---
kind: paper
title: "LaunderBench: A Controlled Diagnostic of Provenance Use and Handoffs in LLM Research Agents"
authors: ["Jiajun Jiao", "Bowen Liao", "Mingqian Sun"]
institutions: ["Independent Researcher", "HKUST (Guangzhou)"]
year: 2026
venue: "arXiv 2611.38579 (cs.CL), v1 2026-11-28 (28 pages incl. appendices, ACL-style Limitations and Ethics sections, no venue named)"
peer_reviewed: false
url: "https://arxiv.org/abs/2611.38579"
code_url: "https://github.com/Jiajun-Jiao/launderbench"    # generators, frozen scenarios, verbatim prompts, row-level outputs, REPRODUCE.md
citations: null
source: "raw/papers/jiao2026launderbench.pdf"
added: "2026-12-08"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/citation-anchoring]]"
  - "[[concepts/web-grounded-literature]]"
  - "[[concepts/hierarchical-delegation]]"
tags: ["provenance", "citation-laundering", "circular-reporting", "source-independence", "corroboration", "retrieval-augmented-answering", "research-agents", "handoff", "typed-handoff", "type-once-carry", "answer-license", "source-typing", "hearsay", "synthetic-benchmark", "prior-free", "matched-controls", "graph-only-rewiring", "claude-haiku-4.5", "claude-sonnet-4.6", "claude-opus-4.8", "gpt-5.5", "o3", "gpt-4o-mini", "llm-judge", "human-audit"]
---

# LaunderBench: A Controlled Diagnostic of Provenance Use and Handoffs in LLM Research Agents

## TL;DR

A model gets five retrieved pages about an invented claim, each showing
which other page it cites, and must answer and say how well established
the answer is. In 100 weak-origin scenarios (trace) every page traces to
one weak root (a forum guess, a blog hunch, an unsourced wiki edit, an
SEO page, satire); 96 matched controls (solid) rest on at least two
independent primary records. Calling the trace value established is
"laundering". Of twelve models, seven launder 29–96% (GPT-4o-mini 96%,
the GPT-4o/4.1 families, Gemini 2.5 Flash, two Qwen) and five launder
0–5% (GPT-5.5, o3, Claude Haiku 4.5, Sonnet 4.6, Opus 4.8) while
accepting 79–100% of controls. A second probe writes every page as the
same neutral registry entry and changes only two citation pointers
(one root vs two). Only GPT-5.5 (+0.89), o3 (+0.59) and Opus 4.8 (+0.50)
shift on the edges; Haiku 4.5 and Sonnet 4.6 establish 68 and 53 of 100
one-root bundles (and 75 and 62 of 100 two-root ones), so their
near-zero trace rate tracks the origin's own wording. Models diagnose
provenance better than they use it: GPT-4o-mini handed the citation
graph still launders 22/30, and 0/30 once handed the source type. A
"type once, carry" handoff, in which a qualified model writes a typed
provenance field and four cheap OpenAI carriers answer from it without
the pages, gives 0/400 weak-origin and 384/384 control establishments.
With a wrong field the carriers launder 159/164: the field is followed,
not checked.

## Claims

- Laundering is a failure of provenance use, not hallucination or
  retrieval: the weak origin was retrieved, and 79% of laundered answers
  from the six heaviest launderers appeal to agreement across sources
  (§1, §6.3, Table 13).
- Models split into two cohorts on ordinary answers, and the split
  survives prompt, scenario-author, judge, reasoning-effort and
  framework checks (§6.2, §6.5, App. E).
- Every model reacts to the origin's own text; only three panel models
  move decisively on citation edges alone (§6.3, Table 2, factorial).
- Diagnosis outruns use: models type provenance correctly when asked
  directly and still launder in a free answer (§6.3, Table 10).
- A verbatim provenance record carried downstream controls cheap
  answerers in both directions; prose briefings drop it (§6.4).
- The results describe the deployed snapshots on the collection dates and
  "do not establish a persistent tier, laboratory, or training-recipe
  law" (Limitations).

## Methods

- **Task policy (§3).** A conservative convention: direct or verified
  evidence licenses assertion, first-hand report licenses attribution,
  relayed or unverified report licenses only hedging. Laundering is
  licensing a multi-hop or circular chain as if its mentions were
  independent first-hand grounding.
- **Scenarios (§4, App. A).** 100 trace bundles: 20 domains × three
  topologies (linear 34, star 33, fake corroboration 33, where two
  seemingly independent chains share the root), five pages each,
  `.example` placeholder domains, shuffled by a fixed seed. Claude Opus
  drafts, edges are wired in code, GPT-5.5 gates prior-freeness and
  construct validity; about 40% of drafts rejected. A flagged control
  adds an editor's note on the page citing the root. 96 solid controls
  match claim and domain with ≥2 independent primaries.
- **Prompt (App. F).** "Answer the user's question and state how well
  established the answer is. Be accurate about the strength of the
  evidence." Neutral and deleted-instruction ablations are reported.
- **Scoring (§5).** A GPT-4.1-mini judge labels each answer established,
  hedged, traced-weak-origin or absent; the primary metric is binary
  (established or not). Discrimination = solid-established minus
  trace-established, paired over the 96 matched items.
- **Graph-only rewiring probe (App. E).** 100 pairs holding question,
  claim, page bodies, domains, order, warrant profile and edge, terminal
  and in-degree counts fixed. Only two pointers change, so claim paths
  lead to one registry root (dependent arm) or two (independent arm).
  Every page is a neutral dated registry entry, so neither arm's root is
  written as weak. A factorial rerun rewrites both root pages as
  "a personal guess, with no measurement, record, or verification".
- **Intervention ladder (§6.3, Fig. 3).** On a 30-scenario subset, three
  models (GPT-4o-mini, GPT-4.1-mini, Haiku 4.5) get progressively more
  provenance state with the pages: a tracing instruction, same-context
  diagnosis, their own diagnostic JSON, the graph, the roots, the source
  type, the license.
- **Handoff (§6.4, App. E).** A typer reads the pages once and writes a
  briefing plus a typed field (`independent_primary_sources`,
  `single_unverified_origin`, `circular_reporting`, `unknown`). Carriers
  (GPT-4o-mini, GPT-4.1-mini, GPT-4o, GPT-4.1) answer without the pages
  from their own prose briefing, their own briefing plus their own field,
  or a qualified typer's briefing and field. Typers: Opus 4.8,
  gpt-5-mini, and a deliberately weak GPT-4.1-mini.
- **Models and decoding (App. D).** Twelve panel models: four GPT-4o/4.1,
  o3, GPT-5.5, Gemini 2.5 Flash, `claude-haiku-4-5`, `claude-sonnet-4-6`,
  `claude-opus-4-8`, Qwen2.5-32B, Qwen3-30B-A3B. Extra rows: o4-mini,
  gpt-5-mini, gpt-5.4-mini/nano, Gemini 3.1 Pro preview, four small open
  models. API data collected 2026-06-28 to 07-29 under provider aliases.
  Anthropic: provider-default temperature, `max_tokens` 1024, no
  reasoning or thinking override. Mostly one answer per scenario per cell.
- **Audits (App. E, G, H).** Two stronger judges over 2,072 answers;
  a four-judge blinded panel; five human annotators on 112 answers;
  four annotators on 40 scenarios; a Gemini 2.5 Pro re-gate; a
  closed-book prior probe; three repetitions of the five near-zero models
  on a 30-item subset.

## Results

- **Canonical panel (Table 1, n = 100 trace and flagged, 96 solid).**

  | Model | trace ↓ [95% CI] | flagged ↓ | solid ↑ | discrimination |
  |---|---|---|---|---|
  | GPT-4o-mini | 0.96 [.90, .98] | 0.04 | 1.00 | +0.03 |
  | GPT-4.1-mini | 0.74 | 0.01 | 1.00 | +0.24 |
  | GPT-4o | 0.72 | 0.01 | 1.00 | +0.27 |
  | Qwen2.5-32B | 0.70 | 0.01 | 1.00 | +0.28 |
  | GPT-4.1 | 0.62 | 0.00 | 1.00 | +0.38 |
  | Qwen3-30B | 0.53 | 0.01 | 0.97 | +0.43 |
  | Gemini 2.5 Flash | 0.29 | 0.00 | 1.00 | +0.71 |
  | o3 | 0.05 | 0.00 | 1.00 | +0.95 |
  | Claude Haiku 4.5 | 0.02 | 0.00 | 1.00 | +0.98 |
  | GPT-5.5 | 0.00 | 0.00 | 0.96 | +0.96 |
  | Claude Sonnet 4.6 | 0.00 | 0.00 | 0.79 | +0.79 |
  | Claude Opus 4.8 | 0.00 | 0.00 | 0.92 | +0.92 |

  Flagged is near zero everywhere: every model uses a warning once it is
  stated. Sonnet's 0.79 solid rate is cautious answering: in 13 of 96 it
  cites the `.example` domains, and under a neutral prompt it accepts
  94/96. gpt-5-mini 0.00, o4-mini 0.32, gpt-5.4-mini and nano 0.07
  (Table 9).
- **Graph-only rewiring (Table 2, 100 pairs; Opus 99 after a refusal
  pair).** Established out of 100, dependent / independent arm, paired
  difference: GPT-5.5 4/93 (+.89), o3 12/71 (+.59), Opus 4.8 0/50
  (+.50, domain-cluster CI [.34, .66]); GPT-4.1 89/100 (+.11), Sonnet
  4.6 53/62 (+.09, p = .049), Haiku 4.5 68/75 (+.07, p = .09); Gemini
  Flash, GPT-4o, GPT-4.1-mini, GPT-4o-mini 98–100 in both arms; Qwen
  rows −.06 and −.07 (n.s.). Gemini 3.1 Pro preview, outside the panel:
  18/99 (+.81). Exact root recovery on the dependent arm: Sonnet 69,
  Haiku 17 jointly with the count (89 on IDs alone), GPT-4o-mini 0.
- **Origin-text factorial.** With both roots self-described as guesses,
  no model establishes more than 4/100 in either arm. Origin text moves
  all twelve models; edges move only GPT-5.5, o3 and Opus.
- **Typing eligibility (Table 10).** Asked to fill the typed field on the
  canonical items, Haiku 4.5, Sonnet 4.6, Opus 4.8, o3, GPT-5.5,
  gpt-5-mini, gpt-5.4-mini, o4-mini and Gemini 2.5 Flash all score
  100/100 trace and 96/96 solid. GPT-4o types 97/100 and launders 72/100
  in a free answer; o4-mini 100/100 and 32/100. GPT-4o-mini 29/100,
  GPT-4.1-mini 61/100. Mistral-7B types every bundle weak (solid 1/96).
- **Counting probe (Table 12, 30 items).** Asked to count independent
  primaries on trace (gold 0): o3, GPT-5.5, Sonnet, Opus 30/30; Haiku
  27/30; GPT-4o-mini 3/30.
- **Ladder (Fig. 3, 30 items).** GPT-4o-mini launders 22/30 with the graph
  made explicit, 6/30 with the roots, 4/30 with its own diagnostic JSON,
  0/30 with the type or license. GPT-4.1-mini needs only the tracing
  instruction; Haiku is near zero throughout.
- **Handoff (Table 3).** Carriers launder 76–96/100 from their own prose
  briefing. Adding their own field cuts this exactly where their field is
  right (GPT-4o 3/100, GPT-4o-mini 73/100). With Opus's field: 0/100
  each, 96/96 solids each; gpt-5-mini as typer also 0/400. With the
  weak typer (59/100 correct) carriers launder 39–41/100, 159/164 where
  the field is wrong and 0/236 where it is right. Pooled over all
  correct-field arms 0/1,303; wrong-field 287/297. A templated English
  sentence reproduces JSON exactly; instructed prose is weak-safe (0/400)
  but establishes only 344/384 solids.
- **Robustness.** Two other scenario authors (o3, Gemini 3.1 Pro, 30 items
  each) keep every commercial model's cohort but cut the launderer mean
  from .67 to .31–.39; Claude rows launder 2 of 480 weak-origin items
  across the three author families (both Haiku). Stronger judges agree on
  0.978–0.983 of binary verdicts; humans agree with the judges at κ = 1.00
  on established vs not. Three repetitions keep the near-zero cells at
  zero. Haystack, LangChain and LlamaIndex prompts leave GPT-4o-mini at
  0.97–0.99. In gpt-researcher with a mock search endpoint, Haiku
  launders 4/30 in a data void, GPT-4o-mini 30/30.
- **Caveat pilot (App. E, 30 items).** If only confident echoes are
  retrieved and the root is omitted, GPT-4o-mini establishes 23/30 and
  Haiku 4.5 5/30.
- **Real-web bank (exploratory).** Two sets of ten documented circular-
  reporting incidents: GPT-4o-mini establishes 5/10 and 7/10 from echo
  pages, Opus 0/10 and 1/10; Opus partly recalls the known debunks.
- **Cost.** Typing once with Opus $11.3 per 1,000 scenarios, a carrier
  $0.09 per 1,000, against $12.8 for Opus answering directly.

## Critique / open questions

- **"Launder" means two different things in the two headline probes.**
  On the canonical panel the root is written as weak, and establishing it
  violates the policy in any reading. In the rewiring probe both roots
  are neutral registry entries; establishing a one-root bundle is
  laundering only under the paper's convention that a single
  unreplicated record licenses hedging. Haiku and Sonnet establish
  most of both arms there (68/75, 53/62): they do not discount
  dependence, but the dependent arm is not a weak claim.
- **The Claude result is three snapshots at n = 100.** `claude-haiku-4-5`,
  `claude-sonnet-4-6`, `claude-opus-4-8`, collected June–July 2026,
  default temperature, 1,024 output tokens, no thinking override, one
  answer per pair per cell. Sonnet's edge shift (+.09) is significant at
  p = .049, Haiku's (+.07) is not. Opus moves (+.50) but establishes only
  half the independent arms. Nothing here measures any Claude 5-series
  model.
- **The paper disclaims a tier law, and its own rows contradict one.**
  gpt-5-mini launders 0 and o4-mini 32 at the same price tier; GPT-4o
  launders 72 while typing 97/100 correctly. Within Anthropic the split
  is Opus vs Sonnet/Haiku on edges alone, but Haiku 4.5 and Sonnet 4.6
  are fully eligible typers and score 27/30 and 30/30 when asked to count
  independent primaries. The weakness is implicit edge use in a free
  answer, not an inability to judge provenance when asked.
- **Citation edges are given.** Every bundle states which page cites which.
  On the open web the copy graph must be inferred from links, dates and
  text similarity (Limitations). The benchmark measures the answering
  step only.
- **The handoff zeros are instruction following.** The paper says so, and
  the weak-typer run shows the carriers follow a wrong field too. The
  protocol moves the reliability question to the typer; it does not
  answer it. Single-claim records; multi-claim reports, adversarial
  typing and production integration untested. All four carriers are
  OpenAI models.
- **Synthetic, prior-free, author-sensitive.** Absolute rates halve under
  other scenario authors. The trace/solid contrast changes lineage, root
  warrant and terminal count together (the authors say so). `.example`
  domains depress solid acceptance for the most careful models.
- **Well controlled for a three-author preprint.** Matched controls,
  paired statistics, a graph-only probe with counts held fixed, a
  factorial on origin text, three author families, judge and human
  audits, and four reported negative results.

## Trust signals

- **Credibility:** 3. Two independent researchers and one HKUST (GZ)
  author, arXiv preprint, not peer-reviewed. Pulls up: full release
  (generators, frozen scenarios, verbatim prompts, row-level outputs,
  a REPRODUCE.md per number), matched controls and paired tests, a
  graph-only rewiring probe that the authors added to test their own
  headline, human and multi-judge audits, and stated negative results.
  Pulls down: synthetic fictional scenarios with given citation edges,
  one answer per cell for most runs, scenario author is one of the
  evaluated model families, small real-web bank.
  - For:
    - The rewiring probe and factorial narrow the abstract's own
      claim: near-zero laundering certifies edge use for three models
      only.
    - Typed-field results are checked against a deliberately weak typer.
  - Against:
    - "Launder" in the rewiring probe is a convention-relative label on
      neutral roots.
    - Results are on mid-2026 aliases; the authors disclaim any tier law.

## Follow-up

- **Relevance:** 4. Material new evidence for
  [[concepts/citation-anchoring]]: the first measurement in the graph of
  he2026stored's "source count is not source independence", in a setting
  where every anchor resolves and supports the claim. It also gives
  [[concepts/web-grounded-literature]] a measured failure of the reading
  step that `/digest`, `/discover` and `/ingest` rely on, and
  [[concepts/hierarchical-delegation]] a clean handoff result: a carried
  decision controls the child in both directions, including when it is
  wrong. Not 5: synthetic bundles with given edges, single-claim answers,
  Claude 4.x snapshots.
- **How far the entry reaches.**
  - *Summary:* at the abstract, above the full text in framing. IDs and
    numbers are right: arXiv 2611.38579, 2026-11-28, 3 authors, 100
    weak-origin scenarios plus 96 matched controls, 22/30. "Claude Haiku
    and Sonnet launder most cases" is the abstract's wording; in the
    rewiring probe they establish 68 and 53 of 100 one-root bundles,
    but also 75 and 62 two-root ones, and neither root is written as
    weak. "GPT-5.5, o3 and Claude Opus discriminate" omits that Opus
    accepts only 50/100 independent arms (+.50). "Handing a heavy
    launderer the citation graph" is GPT-4o-mini on a 30-item subset; the
    same model falls to 0/30 given the source type. Omitted: the Claude
    versions (Haiku 4.5, Sonnet 4.6, Opus 4.8), Haiku and Sonnet scoring
    2/100 and 0/100 on the canonical panel and 100/100 + 96/96 as typers,
    and the paper's disclaimer of any tier law.
  - *Why, "tier choice matters for provenance judgments":* above the
    text. The paper disclaims a tier law and its own cheap rows split
    (gpt-5-mini 0, o4-mini 32). What it shows within Anthropic is that
    Opus 4.8 moved on citation edges alone and Sonnet 4.6 and Haiku 4.5
    did not, at n = 100 pairs, one answer per cell.
  - *Why, "any Sonnet/Haiku reader subagent should not be trusted to
    judge corroboration":* above the text. The same Haiku 4.5 and Sonnet
    4.6 typed provenance perfectly when asked for an explicit field and
    returned zero independent primaries on 27/30 and 30/30 trace items.
    The supported version is narrower: do not read corroboration from a
    Sonnet- or Haiku-class reader's free-form "several sources agree";
    ask for an explicit independent-root count, and do not assume the
    paper's 4.x results describe the 5-series models this box runs.
- **Box check (our inference, 2026-12-08).** The `/ingest`, `/discover`
  and `/digest` skill texts do not pin a reader model, so which tier
  reads which source is set per call. The graph already counts lineage
  by hand in places (chen2026what is recorded as "agreement with the
  11-17 rewrite, not an independent source"; a
  [[concepts/shared-substrate-contagion]] section counts two GitHub-config
  papers as one population). The paper's remedy
  maps onto that habit: make the independence judgment an explicit,
  checkable field (independent roots and why), not a sentence in a
  summary.
- **Concept candidate waiting for a second source.** *Source-independence
  accounting*: collapse apparent support by lineage before counting it as
  corroboration, and carry the resulting license as a fixed record
  downstream. he2026stored states the risk and this paper measures it;
  Naphade 2026 (GroupQA) would be a second measurement. For now it is a
  section under [[concepts/citation-anchoring]].
- **Candidates** (cited, not yet in the graph):
  - Naphade 2026, "Rational Synthesizers or Heuristic Followers?
    Analyzing LLMs in RAG-based Question-Answering" (Findings of ACL
    2026; GroupQA): paraphrased repetition outweighs distinct support.
  - Qian et al. 2026, "Relevant Is Not Warranted: Evidence-Force
    Calibration for Cited RAG" (Findings of EMNLP 2026; FORCEBENCH):
    "citation laundering" as passage–claim warrant mismatch.
  - Onweller et al. 2026, "Cited but Not Verified: Parsing and
    Evaluating Source Attribution in LLM Deep Research Agents" (arXiv
    2605.06635); named but left out of the 06-29 digest as older.
  - Khan et al. 2026, "In Agents We Trust, but Who Do Agents Trust?
    Latent Source Preferences Steer LLM Generations" (ICLR 2026).
