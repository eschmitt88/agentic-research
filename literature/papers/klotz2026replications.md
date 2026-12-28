---
kind: paper
title: "Replications and specification range analyses with selectively blinded AI agents"
authors: ["Philipp Klotz", "Sebastian Kranz", "Simon Maier", "Alexander Rieber", "Dennis Steinle"]
institutions: ["Ulm University"]
year: 2026
venue: "arXiv 2612.38654 (econ.GN), v1 2026-12-23, preprint in Nature article format, 20 pages plus extended data"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.38654"
code_url: null    # instructions, agent sessions and analysis code promised "after publication"; the reproduction code accompanies the manuscript
citations: null
source: "raw/papers/klotz2026replications.pdf"
added: "2026-12-28"
relevance: 4
credibility: 4
status: deep-read
related_concepts:
  - "[[concepts/information-firewall]]"
  - "[[concepts/intent-level-briefing]]"
  - "[[concepts/programmable-evaluator-oracle]]"
  - "[[concepts/refusal-cost-symmetry]]"
tags: ["blinding", "replication", "specification-curve", "p-hacking", "multi-analyst", "anchoring", "directed-search", "llm-judge", "trueskill", "sabotage-control", "contamination", "recall-test", "opus-4.8", "gpt-6-astra", "social-science"]
---

# Replications and specification range analyses with selectively blinded AI agents

## TL;DR

Agents reanalyse 166 published social-science studies from the hypothesis and
the data alone, five independent sessions each. In each session the agent
first runs the specification it thinks best (Neutral), then searches for the
strongest defensible evidence for (Pro) and against (Contra) the hypothesis.
At the 5% level, **92% of published results are significant against 68% of
Neutral analyses, 96% of Pro and 7% of Contra** (Fig. 2a, p.5). The gap
nearly vanishes at the 0.1% level (39% against 37%).

The design's strong parts are its controls, not its headline: a judge from
another developer rates Neutral analyses *above* the published ones and is
validated against sabotaged copies matched to lie inside the same
specification range (494 of 498, p.14); an article-informed arm reaches 79%,
bounding what knowing the paper is worth; and a recall probe tests
contamination directly. Two things the abstract does not carry: the
hypothesis itself is taken from the published article, and the width of the
specification range is **agent-specific** — two newer Claude models found
wider ranges on the same studies (p.10).

## Claims

- Published results are significant more often than blind reanalyses, and
  about as often as analyses that were *told* to support the hypothesis.
- No single analytical choice explains the gap; it is many small ones,
  mostly sample and controls.
- Giving an agent the article halves the gap; giving it only the published
  identification strategy and estimator does nothing.
- A Contra search removes significance from nearly every published result, so
  that outcome carries little information; sign reversals are rarer and should
  be reported separately.
- The specification range widens with sample size.

## Methods

- **Sample.** 209 studies from Multi100 and the Institute for Replication →
  193 with accessible data under 500 MB → 171 whose published main estimate an
  agent reproduced in R (89%) → 166 after dropping 5 undirected test
  statistics (p.3–4, p.11).
- **Model.** Every agent is **Claude Opus 4.8 in Claude Code** unless stated:
  extraction, blinding, R reproduction, the five analysis sessions, the
  sabotage copies. Web search and fetch disabled; external access only for R
  packages (p.12). Component classification used Opus 5.5 and Sonnet 5.5,
  hypothesis matching Claude Fable 5.2, manuscript wording Fable 5.2.
- **Judge.** GPT-6 Astra through the Codex CLI at high reasoning effort,
  blind to which candidate is the published analysis. 54 candidates per study,
  ten Swiss rounds, every pairing judged twice with order swapped (540
  judgements per study, 88% agreement), TrueSkill ratings (p.13–14).
  Secondary judges: GPT-5.5 (31 studies), Gemini 3.7 Flash (24).
- **Arms.** Blind (hypothesis + data + a blinded data description); method-
  informed (+ identification strategy and estimator); article-informed (the
  article and the original replication package instead of the description).
- **Blinding.** The description says what variables measure, not their role,
  and strips place names, dates and file names; two authors each read 20 and
  found none that revealed the study (p.12). Each estimate's two-sided p
  becomes a hypothesis-aligned Z, and a study's specification range runs from
  its median Contra Z to its median Pro Z over five sessions.
- **Statistics.** Bootstrap over studies for excess significance, exact
  McNemar at study level, Spearman for associations. **Not preregistered,
  no multiple-testing adjustment** (p.16).

## Results

- **By design** (Fig. 2b,c). Observational studies 97% published against 65%
  Neutral; experiments 84% against 73%. The median Neutral analysis was not
  significant for 33% of significant published observational results and 15%
  of experimental ones.
- **Which choice did it** (Extended Data Table 1, p.20). 21,832
  single-component swaps. Adopting the published choice moved Z by a median of
  −0.22 to 0.09 across the twelve most frequent change types, and lowered Z
  more often than it raised it in seven of twelve. Adopting a *Pro* component
  moved it far more (median +0.24 to +0.28 for sample, treatment coding,
  controls). Combinations were not tested.
- **Contra** (p.6). Removed significance at the 5% level from 93% of the
  significant published results; opposite-sign significance in 19%. Re-estimating the Contra
  specification on the Neutral analysis's sample **halved the sign reversals**
  and left most of the lost significance standing. 361 of 830 Contra analyses
  redefined the sample, keeping a median 44% of observations (p.16).
- **Information arms** (Fig. 3a). Blind 68%, method-informed 69%,
  article-informed 79%, published 92%. On the 51 Multi100 studies with
  matched human reanalysts: humans 80%, article-informed agents 80%,
  method-informed 67%, blind 73%, published 96%. The median human reanalysis
  fell inside the blind agents' specification range in 76% of studies.
- **Judge** (Fig. 4). Order: Neutral > published > Pro > Contra > sabotaged.
  Same ordering with both secondary judges. Repeating the tournament with the
  headline estimate and all result statements stripped changed little, so the
  preference tracks how the analysis was done, not what it found. The judge
  did **not** rate article-informed Neutral analyses above blind ones.
- **Range.** Median width 4.45 Z. Spearman ρ = 0.41 with sample size
  (p < 0.001); median width 3.1 in the smallest fifth of samples, 5.9 in the
  largest; sign reversals 0% to 30% across those fifths.
- **Other models** (p.15). Opus 5.5, Sonnet 5.5 and DeepSeek V4.1 Flash (in
  the `pi` agent) on 53 studies: study-level Neutral Z correlates with Opus
  4.8 at ρ = 0.85–0.86, and each shows the same excess significance. Range
  width differs systematically.

## Critique / open questions

- **The published effect is selected, and so is the sample around it.** Three
  layers: (i) the 209 studies are already reanalysis-project picks — Multi100
  drew a stratified random sample of 62 journals, but the I4R teams "mostly
  selected studies from short lists of suggested articles" (p.8); (ii) a study
  enters only if its published main estimate reproduces in R, 171 of 193; and
  (iii) **H1 is extracted from the published article**, after the authors
  chose which hypothesis and which subgroup to report. In 20 of 166 studies
  H1 is not even the article's stated main hypothesis, because that one was
  undirected, null or untestable; dropping those moves the figures by a point
  (92/67 against 92/68, p.12). The authors name (iii) and argue its sign:
  testing the hypothesis the authors chose pulls blind analyses *toward* the
  published result, so the 24-point gap is if anything an underestimate. That
  reasoning is sound but untested — no arm asks a blind agent to pick the
  hypothesis. What the design cannot do at all is separate "the literature
  selects for significance" from "this sampling frame selects for
  significance": with 92% of published results significant, the reference
  class is the selected one.
- **Contamination is handled better than most, and the test is narrow.** 3
  recall sessions per study got H1 and the blinded description but no data,
  and were asked to name the article and its numbers. The article was named in
  37% of 498 sessions, a published estimate in **0.8%** and a sample size in
  0.6%. Where it was named, blind Neutral analyses were significant 66% of the
  time against 69% elsewhere, and their medians sat barely closer to the
  published Z (1.16 against 1.25). Web tools were off. Two gaps: the probe
  measures *explicit recall when asked*, not whether a remembered paper steers
  a specification the agent would not otherwise choose; and it was run on Opus
  4.8 alone, whose training cutoff the paper does not state. The useful bound
  is the article-informed arm: handing the model the whole paper is worth
  +11 points, so a diffuse memory of it should be worth less than that against
  the 24-point gap.
- **The model is one generation behind, deliberately or not.** Everything
  central is Opus 4.8, while parts of the pipeline use Opus 5.5 and Sonnet
  5.5. Since range width "differed systematically across models" and the two
  newer models found *wider* ranges (p.10), the headline range of 4.45 Z is a
  property of Opus 4.8. The significance shares replicate across four models;
  the range does not. The cross-model check is 53 studies, and DeepSeek ran in
  a different agent, so model and harness are confounded there (the authors
  say so).
- **Five sessions of one model are not five analysts,** as the authors
  concede. Sessions shared no context but share a prior, and the 0.85
  cross-model correlations suggest a common pull.
- **The judge is the load-bearing instrument and it is validated well.** Blind
  to provenance, from another developer, order-swapped, agreeing with itself
  in 88% of pairings, reproduced by two other judges, and tested against
  sabotaged twins **constrained to land inside the study's own specification
  range** so the result cannot give them away. That last constraint is what
  makes it a matched control and not a difficulty check. The remaining hole is
  the authors' own: no human expert ratings, and judge and analyst may share
  taste.
- **"Pro" and "Contra" are instructions, and they work as instructions.** The
  briefs ask for the strongest *ex-post defensible* evidence and never define
  defensible. Pro reaches 96% significant and Contra strips 93% — the brief
  moves the result almost at will. This is the cleanest statement in the graph
  of a directed brief determining a research output, and it is why the authors
  tell readers a lost-significance result "says little".
- **No preregistration, no multiple-testing adjustment,** and the bootstrap
  intervals for excess significance live in the supplement, not the main text.
  Data and instructions are promised only after publication.
- **Beside [[literature/papers/gunsilius2026inference]].** There, agents asked
  for "one compelling finding" on certified null data led with p ≤ 0.05 in
  52–97 of about 100 reports per model, and the fix is to replay the agent to
  estimate how often it would reselect that analysis. Here the same behaviour
  is instructed openly (Pro) and used as a measuring instrument instead of
  being corrected. Together: an agent's p-value is a function of its brief.
- **Beside [[literature/papers/eldridge2026multiplicity]].** There a warning
  prompt bought a zero false-finding rate with silence. Here the Neutral brief
  is unloaded in either direction, and 68% still clears 5% — a useful
  reference point for what a neutral instruction yields.

## Trust signals

- **Credibility:** 4. Five authors at one university, DFG-funded, written for
  a general-science venue but not yet reviewed, artifacts promised rather than
  posted. Raised by the design: a blinded, cross-developer judge validated
  against matched sabotage, three information arms, a direct contamination
  probe, four models, a human-reanalyst comparison on a matched subsample, and
  a simulation for the sample-size claim. Limitations are stated with their
  sign.

## Follow-up

- **Relevance:** 4. The strongest measurement in the graph of what an agent's
  brief is worth on a research result, and of what blinding buys. Bears on
  [[concepts/information-firewall]] and
  [[concepts/intent-level-briefing]]. Social science, not ML research, so
  held from 5.
- **For this box (our inference).**
  - When an agent reanalyses or checks prior work, withhold the prior result,
    not just the conclusion. Here withholding the method alone bought nothing
    (69% against 68%); withholding the whole article bought 11 points.
  - A "the result did not hold" verdict from an agent that was asked to break
    it is close to worthless: a directed search broke 93% of real findings.
    Require a sign reversal, re-estimated on the original sample, before
    treating a refutation as one.
  - Build the blinded artifact deliberately — strip roles, names, dates and
    file names — and have someone read a sample of it. Validate a judge
    against twins matched on the thing it must not use (here, the result),
    not merely against obviously bad work.
  - Report any spread an agent produces as agent-specific until a second model
    reproduces it.
- **What would change this note:** the same protocol with a current model as
  the analyst; human expert ratings beside the judge's; an arm where the agent
  picks the hypothesis; the released sessions.
- **Candidates** (cited, not in the graph): Aczel et al. 2026 (Multi100,
  Nature 652:135); Brodeur et al. 2026 (I4R, Nature 652:151); Alizadeh et al.
  2026 (agents reproduce social-science findings, arXiv 2606.11447; and
  homogenisation, arXiv 2606.11456); Gao and Xiao 2026 (agentic multiverse
  analysis, arXiv 2611.25198); Grundl 2026 (Claude Code as an empirical
  economist, SSRN 6219138).
