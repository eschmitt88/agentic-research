---
kind: paper
title: "STUN-Bench: Truly Unseen Tools for Evaluating Shared Tool Experience"
authors: ["Abhijit Chakraborty", "Ni Trieu", "Vivek Gupta"]
institutions: ["Arizona State University"]
year: 2026
venue: "arXiv 2611.30034 (cs.SE), the PDF in raw/ is v2 dated 2026-11-26, preprint (9-page main text in ACL format with Limitations and Ethics sections; 29 pages with appendices A–I)"
peer_reviewed: false
url: "https://arxiv.org/abs/2611.30034"
code_url: "https://abhijit85.github.io/STUN-Bench/"    # named in the PDF as the home of split, leak filter, harness, checkpoints and hashed logs; not checked
citations: null
source: "raw/papers/chakraborty2026stunbench.pdf"
added: "2026-12-01"
relevance: 3
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/information-firewall]]"
  - "[[concepts/selective-memory-retrieval]]"
  - "[[concepts/hce-evaluation]]"
tags: ["tool-retrieval", "tool-routing", "stabletoolbench", "toolbench", "contamination", "label-held-out-split", "holdout-grain", "shared-experience", "federated-agents", "crowding", "document-expansion", "two-index-router", "lexical-baseline", "retriever-exposure", "benchmark-audit"]
---

# STUN-Bench: Truly Unseen Tools for Evaluating Shared Tool Experience

## TL;DR

A tool router retrieves five candidate tools per request from an index
and a frozen LLM reranker (Llama-3.1-8B by default) picks one. Methods
that share experience across organisations add past requests about each
tool to that index. Their natural data source is the ToolBench
instruction pool (196,023 items). The paper audits that pool against
StableToolBench's test set and builds STUN-Bench, a split whose
experience pool labels and names none of 172 held-out tools. Five
simulated clients each get 5,000 pool items; Jina-v2 is the default
retriever; three seeds.

Five results matter for this graph:

1. **The pool holds the test set, and query dedup leaves the "unseen"
   tools labelled.** All 729 post-junk test queries appear verbatim in
   the raw pool (765/765 before the junk filter); a TF-IDF classifier
   fit on it scores 1.000. ToolBench's own retriever exclusion still
   leaves 314/765 (§3, Tab. 10). After the authors' leak filter (745
   exact + 1,171 near-duplicates at cosine ≥ 0.95), the pool still
   holds other queries for every gold tool of the two G1 "unseen"
   groups (95/95 and 77/77). A TF-IDF + linear SVM on the clients'
   25,000 items then scores 0.817, against 0.587 for the best LLM arm,
   and leads on the "unseen" groups too (Tab. 6). At a 0.90 filter it
   still scores 0.774 ± .032 (Tab. 17).
2. **Crowding: in a shared index, usage records push out tools nobody
   has used.** Under Jina-v2, held-out routing accuracy is 0.534 from
   descriptions alone and 0.278 ± .006 with pooled experience in the
   same index (SPUR; 0.284 unmerged). Tool-clustered 95% CI on the
   25.6-point loss: [−30.8, −20.6] (Tabs. 2, 28). Labelled queries are
   level (0.524 vs 0.528). The loss is in which candidates come back
   (≈24 points), not in what the reranker reads (0.7 points; Tab. 27).
3. **The loss depends on the retriever.** General-purpose retrievers
   (Jina-v2, BGE-base, BM25, Qwen3-Embedding-8B) lose 26–35 held-out
   recall@5 points on the split, 18–50 on a ToolBench single-tool pool,
   and 1.5–8 on an independent pool with no ToolBench ancestry
   (Tab. 3). Tool-trained retrievers lose 1.7–7.1. The authors' clean
   tool-trained BGE loses 2.3 points of held-out accuracy end to end,
   with an interval that includes zero (Tab. 20).
4. **Training exposure inflates a retriever's "unseen" score, and only
   in-pool.** Matched BGE retrievers that did and did not see the
   held-out tools' items differ by 5.6 recall@5 points on those tools
   (0.929 vs 0.873, tool-clustered [+3.2, +8.2], matched updates at the
   0.90 filter) and by half a point on the independent pool (Tab. 21).
   ToolBench's released retriever reaches 0.974 of held-out gold tools
   on the split and 0.005 on the independent pool (chance 0.001).
   Retraining its recipe without the held-out tools' items cut G1-tool
   recall@5 from 0.696 to 0.330 (Tab. 11).
5. **"Reverses a conclusion" is the authors' own leaky setup, and the
   leaky gain is fragile.** On the 0.95-filtered pool (every test tool
   labelled), SPUR beats descriptions over all 729 queries, 0.587 vs
   0.528. On STUN-Bench it falls below them, 0.422 vs 0.528 (Tab. 4).
   But at a 0.90 filter the leaky gain is already gone: SPUR 0.480
   (one seed) and CONCAT 0.532 (three seeds) against 0.528 (Tab. 17).
   The paper says it revises no published ranking and does not show
   that correcting exposure changes any published conclusion.

## Claims

- StableToolBench's Tool and Category test groups, which ToolBench
  calls "unseen tools", are labelled in the ToolBench instruction pool
  that retrievers and experience-sharing methods learn from. No
  released step removes them.
- Query-level decontamination is not tool-level exclusion: removing
  test-query duplicates leaves the held-out tools labelled.
- On a label-held-out split, pooled experience in the description
  index lowers held-out routing under general-purpose retrievers
  (crowding). Tool-trained retrievers lose much less.
- The split reverses the leaky setup's comparison of shared experience
  with descriptions alone.
- A two-index router (three description slots, two experience slots)
  is a conditional mitigation: it recovers most of the loss under
  Jina-v2, and with the clean retriever trades labelled accuracy for
  held-out accuracy.
- Secondary: pooled experience beats a client's own experience on tools
  only another client has used.
- Recommendations (§7): exclude at query and tool level before any
  draw and release the excluded ids; report held-out and labelled
  strata separately; include a lexical classifier fit on the same data;
  keep pooled experience out of the description index or reserve
  candidate slots for descriptions.

## Methods

- **Catalogue and test set.** StableToolBench, 3,180 tools after
  removing 192 junk entries; six test groups, 729 queries after the
  junk filter (765 before). Gold is a set of normalised tool ids; a
  route is correct if it hits any gold tool.
- **Leak filter.** Removes pool items that duplicate a test query
  exactly (745) or at Jina-v2 cosine ≥ 0.95 (1,171), leaving 194,107.
  319/729 test queries keep a pool paraphrase at cosine ≥ 0.90; that is
  reported and left in. A 0.90 variant (11,800 removed) is a robustness
  arm.
- **The split.** H = gold tools of G1-tool (95) and G1-category (77),
  |H| = 172. G2-category, also "unseen" in ToolBench, contributes no
  tools to H. A label rule removes items with any label in H (20,289);
  a mention rule removes items naming a held-out tool in query, gold
  names or attached tool/API/category metadata (83,114). 90,704 items
  remain (47%). 309 held-out queries (all gold tools in H; 286
  single-tool, 23 multi-tool); 420 labelled (340 with no gold tool in
  H, 80 mixed). Each run asserts that a supervised classifier's
  held-out accuracy is zero. The mention rule is worth about one
  recall point; the label rule carries the effect (held-out recall@5
  0.321 with the label rule alone, 0.775 with the mention rule alone).
- **Experience.** Five clients × 5,000 items, partitioned by category.
  Each writes a "compendium" per tool: metadata, usage scenarios
  written as requests, precautions from near-misses, API names. SPUR
  clusters scenarios at cosine ≥ 0.85 and keeps a per-field majority
  with a conflict log (Algorithm 1). CENTRALIZED pools without merging.
  CONCAT is a FICAL-style concatenation control. All are simulated:
  the pool's queries were LLM-written from tool descriptions.
- **Router.** Cosine retrieval, walking down the ranking until five
  distinct tools are found (cap 200 entries). The reranker reads
  description, "when to use" and "do not use when" text and routes to
  the argmax next-token log-probability over candidate indices.
- **Retrievers.** Jina-v2 (default), BGE-base, BM25, Qwen3-Embedding-8B;
  tool-trained ToolBench-IR and ToolRet-e5; and the authors' BGE-base
  fine-tuned on the label-held-out pool ("clean"), plus label-kept,
  size-matched-raw and raw-pool versions of the same recipe.
- **Other pools.** A ToolBench single-tool pool (482 tools held out per
  seed) and an independent pool from 32 ToolRet evaluation sets (5,140
  tools, 350 held out; 0 exact and 4 near-duplicate matches to the
  ToolBench pool). τ-bench retail end to end with GPT-4o (App. H).
- **Diagnostics.** Candidate source crossed with rendering; gold
  insertion at depth 5 and 200; slot sweep; reciprocal-rank and
  weighted-score fusion; mean vs best-entry tool scoring; template and
  model-generated expansion of every tool; a category-level hold-out
  (738 tools).
- **Statistics.** Three seeds (42/123/456); paired bootstrap 95%
  intervals clustered by query, and by tool (172 clusters) for the
  headline comparisons; pooled McNemar p-values treated as descriptive
  because seed rows are not independent. One equivalence test with a
  2-point margin declared before the run.
- **Label audit.** Two non-author annotators, written guidelines fixed
  in advance, 50 of 309 held-out queries; κ = 0.77 and 0.94.

## Results

- **Main table (Tab. 2, Jina-v2 + Llama-3.1-8B).**

  | Arm | Held-out acc | Held-out R@5 | Labelled acc | Labelled R@5 |
  |---|---|---|---|---|
  | DOCS-ONLY | 0.534 | 0.689 | 0.524 | 0.660 |
  | Shared index, SPUR | 0.278 ± .006 | 0.333 ± .006 | 0.528 ± .009 | 0.659 ± .009 |
  | CENTRALIZED | 0.284 ± .007 | 0.335 ± .007 | 0.523 ± .019 | 0.658 ± .015 |
  | Two-index router | 0.520 ± .002 | 0.614 ± .002 | 0.553 ± .015 | 0.724 ± .009 |
  | LOCAL-ONLY (2 seeds) | 0.410 | 0.493 | 0.398 | 0.493 |
  | QUERY CLASSIFIER | 0.000 | – | 0.637 ± .010 | – |
  | Clean BGE, DOCS-ONLY | 0.687 ± .010 | 0.878 ± .004 | 0.706 ± .006 | 0.930 ± .005 |
  | Clean BGE, shared index | 0.665 ± .019 | 0.807 ± .002 | 0.706 ± .011 | 0.924 ± .009 |
  | Clean BGE, two-index router | 0.723 ± .005 | 0.821 ± .002 | 0.676 ± .013 | 0.930 ± .005 |

- **Dose.** Held-out recall@5 0.689 with no experience, 0.493 with one
  client's compendium, 0.333 with all five (§6).
- **Depth.** Walked to 200 distinct tools, the shared index reaches a
  held-out gold tool for 0.558 of queries against 0.961 for
  descriptions. With gold inserted at that depth the reranker ends at
  0.400 against 0.650 (Tab. 26). Gold insertion at depth 5 still leaves
  the shared index below descriptions (0.526 vs 0.644; Tab. 13).
- **Where the score goes.** The nearest experience entry (about another
  tool) outscores the gold description for 59–78% of held-out queries
  under general-purpose retrievers and 22–36% under tool-trained ones,
  in the same order as recall loss (Tab. 18). The authors note that
  share and loss are linked by construction.
- **Retrievers (Tab. 3, held-out R@5, docs → shared).** Split: Jina
  .689 → .335; BGE .764 → .502; BM25 .689 → .421; Qwen3-8B
  .790 → .454; ToolBench-IR .974 → .924; ToolRet-e5 .845 → .827; clean
  BGE .878 → .807; label-kept .930 → .890; raw .962 → .920. Independent
  pool: Jina .169 → .112; BGE .181 → .112; BM25 .136 → .058; Qwen3
  .117 → .102; clean .219 → .216; ToolBench-IR .005 → .000.
- **Exposure (Tab. 28, held-out R@5 difference vs clean, tool-clustered
  CI).** Raw +8.4 [+5.1, +12.0]; size-matched raw +6.6 [+4.0, +9.4];
  label-kept +5.2 [+2.8, +7.7]; label-kept at 0.90 with matched updates
  +5.6 [+3.2, +8.2]; size-matched raw over label-kept at 0.90 +0.5
  [−0.7, +2.0]. No gain on the independent pool for any variant.
- **ToolBench-IR retrained (Tab. 11, recall@5 G1-tool / G1-cat /
  G1-instr).** Released set .696 / .777 / .721; held-out tools removed
  .330 / .307 / .739; size-matched raw .705 / .827 / .695. The released
  checkpoint scores .953 / .982 / .981, which the rerun does not
  reproduce on any group, so this corrects no published number.
- **Mitigations (Tabs. 13, 15, 16; App. F).**
  - Two-index router over all 729: best under Jina (0.539 vs 0.528) and
    BM25 (0.584 vs 0.561), level under BGE (0.602 vs 0.606).
  - Slot sweep under Jina (budget fixed in advance, swept later):
    held-out change −1.3, −1.5, −4.4, −10.6 with one to four experience
    slots; labelled (no held-out gold) +4.4, +4.0, +3.5, +3.5.
  - Reciprocal-rank fusion over a 200-entry pool took held-out recall to
    0.000; at 20 entries it halved it. Weighted score fusion tuned on
    held-out development tools chose experience weight 0 for every
    retriever and seed.
  - Scoring each tool by the mean of its entries instead of its best
    shrank the loss from 25.4 to 10.7 points and erased the labelled
    gain.
  - Generated expansion of every tool cut the added-experience loss to
    14.0 / 0.65 / 17.3 points (Jina / BGE / BM25), against 34.9 / 17.5
    / 34.1 under template expansion, but lowered recall on its own;
    descriptions without expansion still led under BGE (Tab. 25).
  - Clean BGE end to end: the router gains 3.56 held-out points
    ([+1.19, +6.04]) and loses 2.94 labelled points ([−5.24, −0.79]);
    the loss persists on the 340 queries with no held-out gold tool.
- **Category hold-out (Tab. 23, 738 tools).** Held-out recall loss 28.7
  / 19.3 / 11.1 (Jina / BGE / BM25), against 35.4 / 26.2 / 26.8 on the
  split.
- **Cross-client (Tab. 24).** On tools only another client holds,
  pooled experience 0.605 vs the client's own 0.425 (+18.0, [+12.2,
  +24.0]); vs descriptions +6.1 ([−0.5, +12.7]).
- **Exchange format (App. B).** SPUR vs CONCAT +0.14 points
  ([−0.55, +0.82]), equivalent inside the 2-point margin at the 0.95
  filter; at 0.90, SPUR is 5.8 below CONCAT (one seed). Injected
  contradiction costs any arm at most about 3 points, and on this
  benchmark a contradiction never changes the gold tool, so the
  conflict-handling mechanism "is not measurable".
- **τ-bench retail (Tab. 30).** Step accuracy DOCS-ONLY 0.679, SPUR
  0.663, CENTRALIZED 0.672, within one SD; no benefit from federated
  experience on 14 well-documented tools.
- **Published methods (Tab. 12).** Of sixteen methods that learn from
  ToolBench data, two state test-query exclusion and two state
  held-out-tool exclusion. ToolRet-train contains 532/729 test queries
  verbatim. Tool-MVR's code applies a query-id exclusion with no tool
  step; no claim about its numbers.
- **Label audit (App. A).** 1/50 gold labels cannot serve the request;
  23/50 are incomplete (partial, or another tool serves at least as
  well). Dropping all 24 moves the Jina held-out loss from 25.6 to 24.8.

## Critique / open questions

- **Against the digest entry: below.** The entry's facts hold. Two
  things it says go further than the paper:
  - **"Reversing the published conclusion."** The reversal is against
    the authors' own leaky-setup run of their own SPUR arm. The paper
    says FICAL "uses synthetic Public-API tasks, so we revise no
    published ranking" and "we do not show that correcting exposure
    changes any published system's conclusion or ranking."
  - **"Shared experience falls below descriptions alone"** holds under
    Jina-v2 and the other general-purpose retrievers. With the authors'
    clean tool-trained retriever the held-out loss is 2.3 points with
    an interval including zero, and overall accuracy is within one
    point across arms (Tab. 20).
  - "StableToolBench's unseen tools are labelled in the shared
    experience pool" is right in substance, with one correction:
    StableToolBench ships no experience pool. The labels are in the
    companion ToolBench instruction pool, which experience-sharing
    methods and retrievers draw from. Only G1-tool and G1-category are
    affected; G2-category adds no tools to H.
- **The leaky-setup gain is itself mostly paraphrase.** SPUR's +5.9
  over descriptions at the 0.95 filter is gone at 0.90 (SPUR −4.8 on
  one seed, CONCAT +0.4 on three; our arithmetic from Tab. 17), with
  every test tool still labelled. So the "reversal" has two parts: a
  near-duplicate leak between cosine 0.90 and 0.95 that the default
  filter keeps, and crowding under the tool hold-out. Tab. 4 pairs the
  0.95 leaky number with the split and so shows the largest contrast.
- **Crowding is shown for one router design.** The walk-down rule
  scores a tool by its best entry, so a tool with many entries gets
  many chances. Mean scoring removed about 60% of the loss (14.7 of
  25.4 points; our arithmetic). Other designs, such as a per-tool
  experience cap or retrieval over tools rather than entries, are only
  partly tested (the capped-expansion arm).
- **Simulated experience.** Client "experience" is ToolBench queries,
  which an LLM wrote from tool descriptions. Real logs would be less
  description-like. The authors say the size of crowding under real
  logs is untested. Experience that reads like a request is what
  displaces descriptions, so real user requests could crowd more, not
  less (our inference).
- **The paper reads as a method paper turned benchmark.** App. B, G and
  Tab. 9 develop a typed federated merge (SPUR) whose conflict handling
  could not be measured and which shows no advantage over
  concatenation. The v2 framing puts the split first. The v1 text is
  not in raw/, so what changed between versions is not checked.
- **Good practice worth copying.** Each run asserts in code that no
  remaining pool item labels a held-out tool and that a classifier's
  held-out accuracy is zero. Released logs carry hashes of prompts and
  loaded artifacts. Departures from protocol are tabulated (Tab. 14).
  That is the "rule in code" pattern applied to a split.
- **Grain lesson matches the graph.** [[literature/papers/chen2026false]]
  found a question-level fold split barely moved false agreement and a
  source-ID split took it near zero. Here a query-level dedup leaves the
  held-out tools labelled and a tool-level hold-out moves held-out
  recall by 5–8 points in a trained retriever. In both, the holdout has
  to be cut at the unit the system learns, not at the item.
- **Check for SkillRet.** [[literature/papers/cho2026skillret]]'s
  headline is that a fine-tuned retriever beats a larger off-the-shelf
  one by ~28 NDCG@10 points. Its query generation covers every skill at
  least once. If training and evaluation queries share skills, part of
  that gain could be the in-pool exposure measured here (0.974 vs 0.005
  for ToolBench-IR). Not checked; the SkillRet note does not say
  whether evaluation skills are held out of training.
- **Scale of the held-out set.** 172 tools, 309 queries, two test
  groups, one catalogue. Only the retrieval stage is replicated on
  other pools. Routing accuracy is top-1 tool choice, not argument
  validity or task completion.

## Trust signals

- **Credibility:** 3.
  - For:
    - Unusually careful statistics for a preprint: tool-clustered
      intervals for every headline, descriptive treatment of pooled
      McNemar tests, an equivalence margin declared before the run.
    - Controls that separate retrieval from reranking (rendering
      crossed with candidate source, gold insertion at two depths).
    - Matched-update retraining for the exposure comparisons, with the
      residual confounds listed (labels and mentions move together;
      ~7.6% update mismatch in one step).
    - Non-author label audit with reported agreement; protocol
      departures tabulated; null and negative results reported for the
      authors' own method.
    - Code, split, filter and hashed logs said to be released.
  - Against:
    - Not peer reviewed; three authors from one university group.
    - Release page not checked; the pool text is not redistributed
      (ids only).
    - Simulated, description-derived experience; one reranker size
      class; three seeds; 50 of 309 held-out labels audited, with 46%
      of the audited ones incomplete.
    - The rerun of ToolBench's retriever does not reproduce the released
      checkpoint.
  - Not 4: no peer review and no major-lab or verified release. Not 2:
    the reporting and controls are well above a typical preprint.

## Follow-up

- **Relevance:** 3.
  - It is a clean, measured case for [[concepts/information-firewall]]:
    decontaminating test items leaves the held-out labels in the pool,
    and the held-out stratum has to be cut at the learned unit (the
    tool). It also measures how far training exposure inflates an
    "unseen" score (5–8 recall points in-pool, none out of pool).
  - It is new retrieval-policy evidence for
    [[concepts/selective-memory-retrieval]]: query-shaped experience in
    a shared similarity index displaces entries that have no
    experience.
  - Not 4: the domain is tool routing over web APIs with simulated
    experience, not ML-research agents, and the firewall lesson repeats
    the grain point [[literature/papers/chen2026false]] already made.
- **Checks a future reader can run cheaply.**
  - Fetch v1 of 2611.30034 and diff the abstract and contributions to
    see whether SPUR was the original headline.
  - Open the release page and confirm the per-item removal list and the
    held-out tool hash are there.
  - Read SkillRet's split description for whether evaluation skills
    appear in training queries.
- **Candidates** (cited, not yet in the graph):
  - Bhat et al. 2026, "Benchmarking the benchmarks: a validity audit of
    tool-calling evaluation" (arXiv 2607.02577).
  - Zhang and Chang 2026, "What can component-replacement evidence
    establish? A critical scoping review of local decisions in LLM
    agents" (arXiv 2609.39989). Cited for why a new exchange format
    needs controls that separate retrieval from reading.
  - Fang et al. 2026, ToolAtlas, tool-side memory (arXiv 2607.11126);
    Kim et al. 2026, multi-agent transactive memory (arXiv
    2606.19911). Shared-memory methods this audit would apply to.
  - Yang et al. 2026, "Federated agent optimization" survey (arXiv
    2610.01195), which names credible evaluation of federated agents as
    open.
