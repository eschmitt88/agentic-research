---
kind: paper
title: "Ramulus: A Multi-Agent System for Sustained Research, from First Idea to Closure"
authors: ["Guanlin Mo", "Kangke Cheng", "Hu Ding"]
institutions: ["University of Science and Technology of China"]
year: 2026
venue: "arXiv 2612.41435 (cs.AI), v1 2026-12-24, preprint, 28 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.41435"
code_url: "https://github.com/MoGuanlin/Ramulus"    # engine, prompts, both proofs, verification programs, problem statements; no campaign trees, journals or check reports in the file listing (2026-12-28)
citations: null
source: "raw/papers/mo2026ramulus.pdf"
added: "2026-12-28"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/structured-world-model]]"
  - "[[concepts/enforcement-boundary-placement]]"
  - "[[concepts/evidence-gated-completion]]"
  - "[[concepts/intent-level-briefing]]"
tags: ["multi-agent", "research-tree", "claim-tree", "single-writer", "engine", "fresh-agent-per-task", "selector-prover-checker", "campaign", "cross-campaign-continuity", "closure-condition", "route-review", "theorem-proving", "computational-geometry", "delaunay", "interval-arithmetic", "question-generation", "human-steering", "single-agent-baseline", "unequal-budget", "gpt-6.3-astra", "codex-cli"]
---

# Ramulus: A Multi-Agent System for Sustained Research, from First Idea to Closure

## TL;DR

A line of research is kept as a tree of claims on disk. Agents never write
to it: each does one task, files a report and ends, and an ordinary program
checks the report against the rules and is the only writer. With this the
authors obtained two proofs that the worst-case stretch factor of planar
Delaunay triangulations is 1.5934986…, where the best bounds had been
1.5932 and 1.5949 (p.8). The numerical steps are machine-checked; the rest
was checked by the authors. Someone else posted a proof of the same value
independently (p.13).

The result is real evidence that such a system can finish a hard problem.
**It is not evidence for why.** Three things to know before citing it:

- **"Judgment degrades over a long session" is cited, not tested.** The
  paper has no experiment on session length.
- **People supplied more direction than "fixed points" suggests.** The
  released problem statement for the campaign that closed the problem says
  the authors suspect the candidate value is both bounds, and suggests how
  to attack each.
- **The single-agent comparison is one unforced attempt per problem** with
  no budget given, against campaigns of 73 and 137 agent tasks.

## Claims

- One agent covers only a short part of a line of research, because its
  judgment degrades and its work ends with the session (abstract, §1).
- No single route contained the first proof. The closing claim used claims
  from three other routes, each by a different agent (p.20).
- A question is better judged after a first attempt than from its statement
  (§1, §2.5).

## Methods

- **The tree (§2.1).** A directory of files. The root holds the question, the
  closure condition and the accepted sources. Every other node holds one
  claim, its proof or refutation, and its check report, with two labels:
  proved / refuted / unresolved, and check passed or not. A claim is
  "established" only with both. Established claims are never edited; a
  correction is a new node. A claim attaches below the one it builds on and
  records any claims it borrows from other routes.
- **The engine (§2.2, App. A, p.24).** No language model. Each change is one
  transition: test preconditions, write, validate the whole tree, undo on
  failure, log to a journal. A rejected report returns with its list of
  violations.
- **Rules (p.24).** 510 in all: 264 enforced in code, 35 by permissions and
  **211 only as prompt instructions**.
- **Cycle of a node (§2.3).** A selector proposes a claim, a prover proves or
  refutes it, a checker tries to refute the proof, and a new selector decides
  to extend, return or end the route. A root agent schedules; it may request
  another route but writes no claims.
- **Rules against drift (§2.4).** A proposed claim must name the steps left
  to closure. Every third node triggers a review; a stalled route gets one
  more node under a condition written in advance. "Hard" and "failed
  repeatedly" are not accepted grounds for ending a route. No agent can
  change the closure condition.
- **Models (p.26).** GPT-6 Astra, then GPT-6.3 Astra in the two campaigns that
  proved the value; maximum effort, Codex CLI, no web search.

## What carries over between campaigns

Less than "the research continues" implies, and it passes through people.

- **The user picks it:** papers, or established claims of an earlier campaign,
  listed as accepted sources (p.7). The next campaign starts a new tree.
- **First proof:** three claims (the equations have one solution, the chains
  approach U∗, and they stay below it), plus three papers. The earlier
  campaign's programs and working notes came along as background that proofs
  may not cite (p.25).
- **Second proof:** one claim, the one that defines U∗ (p.12, p.26).

So the unit of transfer is a checked statement with its scope, chosen by
hand, and not the tree, its dead ends or its decisions.

## How much people steered

The paper says people "took part at fixed points": the topic paragraph, the
accepted sources, the problem statements, and which question to pursue
(p.20). For the direct proof it adds that the statement outlined a scheme for
the upper bound (p.4, p.12). The statements in the repository
(`delaunay-stretch-factor/problems/`, read 2026-12-28) show more:

- **Later chain campaign (`problem_chains.md`).** "We suspect that the latest
  lower bound constant … may correspond to both the achievable lower bound
  and the sharp upper bound". It suggests an exact potential for the upper
  bound, and for the lower bound "placing points on their arcs". The paper's
  account of this campaign mentions neither the suspicion nor the
  suggestions.
- **How far the hints were followed (our reading).** The lower bound was
  settled at node 1 by placing points on the arcs (p.10), as suggested. The
  upper bound was not: the potential route (nodes 4, 7, 12) did not close it,
  and the proof came from a price at gate crossings found on another route
  (p.11).
- **Direct campaign (`problem_direct.md`).** Names readings on edges fixed by
  the end labels and the opposite angle, their monotonicity in the angle, and
  the α + α′ ≤ π gluing step. That is the frame of the final upper-bound
  proof. Finding a function that reaches U∗ was the campaign's work.
- The authors are the experts who had proved the 1.5949 bound (ref. [13],
  arXiv 2609.07979). Others would write a weaker statement.

No mid-run intervention is described. The paper does not say that there was
none.

## Results

- **The two closing campaigns (Table 1, p.9).**

  | | Chains (later campaign) | Direct |
  |---|---|---|
  | Tree nodes / routes | 26 / 9 | 44 / 10 |
  | Agent tasks / checks | 73 / 21 | 137 / 42 |
  | Input tokens, cached share | 486.9M, 470.4M | 889.5M, 861.5M |
  | Output tokens | 2.04M | 3.83M |

  The earlier campaign's size and cost are not given.
- **The model alone (Table 2, p.14).** Web interface and single agent, one
  answer each per problem. All four report the lower bound. Upper bounds:
  just under 1.5949 twice on the first problem; 7/4 and 1.8 on the second.
  The single agent stopped by itself after 223 and 174 commands.
- **Posed questions (§4, p.16–17).** Ten questions from one paragraph; four
  answered at first attempt, three over every threshold. Of eight theoretical
  ones, both a single agent and a 17–18-task campaign claimed answers on the
  same three. The campaign passed both checks on 3 of 3, the single agent on
  0 of 3.
- **CapCert (§5).** A dense-retrieval study grown from one posed question; a
  complete result, with no comparison to how else it might have been reached.

## Critique / open questions

- **What backs the session-length claim (p.2).** Three citations. The Kosmos
  authors' remark that agents lose coherence after some number of actions is
  an observation. InquiTree (arXiv 2606.09550) does report judgment and
  anomaly detection falling during long interactions, on 30 papers. The third
  (arXiv 2604.18805) reports evidence ignored in 68% of traces, which is not
  about length; its abstract adds that the scaffold explains 1.5% of variance
  against 41.4% for the model, which cuts against a scaffolding paper and is
  not mentioned. (We read the last two as abstracts only.)
- **The paper's own single agents do not show decay.** They stopped early and
  said honestly that the value was open. That is a stopping problem.
  [[literature/papers/yao2026openfrontiers]] finds that agents stop early on
  open problems and solve more when resumed until the budget is spent. That
  control is missing here.
- **No ablation.** Fresh agents, the tree, the engine, the checker, the route
  review and the extra compute all change at once. One success per design.
- **The 3-of-3 against 0-of-3 is mostly about packaging.** Two of the three
  single-agent answers failed because proofs and programs were missing from
  the answer, while the campaign stores them by construction (p.17). It shows
  the value of keeping artifacts, not of better reasoning.
- **The checker may never have refused in the later chain campaign.** It has
  25 claims, 25 prover tasks, 21 checks and 21 established claims (p.5, p.11),
  which leaves no room for a repair. The paper gives no rejection count.
- **"Maintained by an ordinary program" covers bookkeeping, not truth.** The
  engine makes sure a second agent checked the claim. Whether the proof is
  right rests on a model, then on the authors; 41% of the rules are prompts.
- **Verification is by the authors.** Interval arithmetic covers numerical
  steps only. The independent proof supports the value, not these proofs.
- **Records not released.** The paper describes node cards, check reports and
  a journal (p.26). The repository listing has none, so routes and refusals
  cannot be audited. The paper says the proofs run to "more than 300 pages";
  the repository's are 101 and 115.
- **No human judged the posed questions**, though the paper itself cites that
  LLM judges do not reproduce experts (p.2).

## Trust signals

- **Credibility:** 3. University group, unreviewed. For: engine, proofs,
  runnable checks and full problem statements are public, and the value has
  an independent proof. Against: authors verify their own proofs, campaign
  records are not released, and one problem closed says nothing about the rate,
  as the authors state (p.20).

## Follow-up

- **Relevance:** 4. The clearest published design for a research state with
  one non-model writer, on a real result. Held from 5 because no component is
  isolated and the domain, proof, offers a sharper check than ML does.
- **For this box (our inference).**
  - Worth copying cheaply: established claims are never edited; the closure
    condition is written first and no agent may change it; a proposed step
    must name what would remain afterwards; a stalled line gets one more try
    under a condition fixed in advance.
  - Do not cite this paper for "long sessions degrade judgment".
- **Compare:**
  - [[literature/papers/jin2026toward]] (Arbor): the same persistent tree, but
    a long-lived coordinator plans over it. Ramulus gives every decision to a
    new agent. Neither paper tests that difference.
  - [[literature/papers/brilliantov2026how]]: on MLE tasks at equal time, one
    24-hour session was level with or ahead of four harnesses, Arbor included,
    on the two strongest models. It is the controlled test this paper lacks,
    on a different kind of work.
- **What would change this note:** a single agent resumed to the campaign's
  token budget; the checkers' refusal count; a second closed problem posed by
  non-experts.
- **Candidates** (cited, not in the graph): Cui 2026 (InquiTree, arXiv
  2606.09550), the one direct source on judgment over long interactions; Xu et
  al. 2026 (Viva la vida, arXiv 2610.04829), 24 of 93 shared lemmas came from
  rejected arguments; Liu et al. 2026 (Danus, arXiv 2607.06447).
