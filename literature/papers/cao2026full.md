---
kind: paper
title: "Full Visibility Makes Agent Swarms Converge Prematurely"
authors: ["Xiaoyang Cao", "Yanlong Liu", "Xuan Jiang", "Ao Qu", "Sraavya Sambara", "Mian Wu", "Yanchen Liu", "Yuhan Tang", "Awad Abdelhalim", "Jinhua Zhao", "Paul Pu Liang", "Michiel A. Bakker"]
institutions: ["Massachusetts Institute of Technology", "Baidu", "Princeton University"]
year: 2026
venue: "arXiv 2612.10221 (cs.MA), v1 2026-12-07, preprint (11 pages with appendix)"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.10221"
code_url: null    # No release named. It runs on CORAL, which the paper calls open-source without a URL. The follow-graph patch, run logs and revised grader are not released.
citations: null
source: "raw/papers/cao2026full.pdf"
added: "2026-12-14"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/shared-substrate-contagion]]"
  - "[[concepts/async-worker-pool]]"
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/evolutionary-expansion]]"
tags: ["multi-agent", "agent-swarm", "visibility-network", "follow-graph", "shared-leaderboard", "herding", "premature-convergence", "lineage-diversity", "hill-number", "takeover", "local-grader-overfitting", "case-specific-code", "per-case-feedback", "held-out-judge", "ale-bench", "ahc014", "coral-harness", "small-n", "glm-5.3-flash", "qwen3-coder-next", "wildcat-wells"]
---

# Full Visibility Makes Agent Swarms Converge Prematurely

## TL;DR

Swarms of 32 coding agents (GLM-5.3-Flash in OpenCode, on the CORAL
harness) improve one ALE-Bench program, and only the visibility network
changes: see nobody, follow 3 or 6 others, or see all 31. Under full
visibility the swarm piles onto one program lineage early (mean 0.43M
output tokens per agent, against 0.82M when each follows 3), and its
score on the official judge goes flat from about 0.4M. Later, code fitted
to the local grader's 20 cases appears and nearly every agent ends up
holding it. Only 8% of the 0.4–0.8M local gain shows up on the official
judge, against 92% with 3 followed peers.

The two findings have different strength. **Premature convergence is
shown directly**, in 4 of 4 runs, before any case-fitted code exists.
**Containment of the overfitting by sparse networks is mostly not
tested**: in 7 of the 13 sparse runs no case-fitted attempt was ever
flagged, so there was nothing to contain. And the score advantage is a
difference in *late gain*. At 0.8M the k=3 lead in level is 0.016, and it
comes from one of three runs.

## Claims

- Full visibility makes agents herd: they copy the best program they can
  see, much earlier than in sparse networks (abstract, Herding).
- The swarm commits to a lineage on a very small lead, so "the outcome
  depended on small early differences" (abstract; the body says "may
  therefore have depended").
- "Once one agent started gaming the local grader, nearly every agent
  quickly copied it, so over 90% of those late gains did not hold."
- "Sparse networks gained 5 to 16 times more on the held-out test set"
  after fully visible swarms stalled, and "stopped overfitting from
  spreading in 12 of 13 runs".
- "Early convergence under full visibility still appeared when we
  prevented overfitting." Note the claim is about convergence, not score.
- Swarm evaluations should report diversity and a score on a grader the
  agents cannot see, next to the best local score (Discussion).

## Methods

- **Harness.** CORAL ([[literature/papers/qu2026coral]]; four of its
  authors are on this paper). Each graded attempt is a git commit with
  parent, score and description. No internet. Same prompt, seed program
  and tools in every condition. The prompt does not say whom to follow or
  whether to copy.
- **What visibility covers.** Attempts and their code, **and also the
  notes and skills agents write**. Full visibility is unmodified CORAL.
  The other arms replace its leaderboard with a directed follow graph.
- **Six conditions, 20 main runs.**

  | Condition | Runs | Each agent sees |
  |---|---|---|
  | Independent | 3 | itself |
  | Static k=3 | 3 | 3 others, fixed random graph |
  | Static k=6 | 4 | 6 others, fixed random graph |
  | Random rewiring | 3 | 3, one swapped at random every 3rd attempt |
  | Dynamic | 3 | up to 3, chosen by the agent |
  | Full visibility | 4 | all 31 |

  The "13 sparse runs" are the middle four rows.
- **Local grader.** AHC014 on 20 test cases whose content is hidden. The
  agent gets the mean score and the *running time per case*; the stored
  attempt record also holds the *score per case*. That per-case channel is
  what made fitting possible.
- **Held-out.** The official ALE-Bench judge: 100 private cases of the
  same problem, never seen or run by the agents, graded after the runs on
  one fixed CPU model. Scores are relative to the human contest winner.
  What gets regraded is the one program the swarm's own grader ranks top
  at each of six budgets (0.1–0.8M). So it is held out over instances, not
  over problems, and nothing was selected on it.
- **"Gaming the local grader" means case-specific code.** It is not
  grader tampering or reading the cases. Agents tell the 20 cases apart
  and branch on them. The example (Fig. 5) is a table keyed on the input's
  size (N, M) that sets a lucky random seed for 17 of the 20 cases. Two
  detectors:
  - *Final programs*: text search for the 20 cases' size parameters, or
    conditions tied to a case by a comment.
  - *Spread*: an attempt is flagged if its **description** names a code
    change for one case. An agent "carries" overfitted code if its best
    program **or any ancestor** was flagged. Equal-scoring later attempts
    by others count as copies. All 14 inspected flags were right; recall
    is unmeasured and the authors call the counts lower bounds.
- **Diversity.** Effective number of lineages (Hill order 2 over the root
  attempt of each agent's current best), share of agents holding a copy
  (same score to ten digits), and effective distinct behaviours. Takeover:
  the first budget at which over half the agents descend from the root of
  the run's final best program.
- **Budget.** Output tokens per agent, thinking included. Runs stopped on
  wall-clock, so they end at different budgets: 0.72–0.93M for full
  visibility and k=6, 0.85–1.05M for the other sparse arms, 1.13–1.19M for
  independent. A run that ended early is carried forward at its final
  program.
- **Side experiments**, one to three runs per condition ("too few to
  estimate effect sizes"):
  - *Revised grader*: mean score, slowest time and timeout count only.
    Five conditions (no dynamic), **one run each**, stopped at 0.55M, on a
    later harness version.
  - *Geometry*: 14-point Heilbronn problem in a convex region with
    Qwen3-Coder-Next, 16 / 32 / 64 agents.
  - *Wildcat Wells*: the Mason and Watts 2012 network game with
    Qwen3.6-35B-A3B and Qwen3.8-27B.

## Results

- **Main runs (Tables 1 and 2).** Official score of the swarm's own pick;
  gain is 0.4M → 0.8M:

  | Condition | 0.4M | 0.6M | 0.8M | local gain | official gain | held |
  |---|---|---|---|---|---|---|
  | Independent | 0.615 | 0.642 | 0.642 | 0.027 | 0.027 | 99% |
  | Static k=3 | 0.633 | 0.684 | **0.713** | 0.086 | 0.080 | 92% |
  | Static k=6 | 0.617 | 0.657 | 0.689 | 0.081 | 0.072 | 89% |
  | Random rewiring | 0.623 | 0.688 | 0.696 | 0.111 | 0.073 | 66% |
  | Dynamic | 0.681 | **0.716** | 0.707 | 0.064 | 0.026 | 40% |
  | Full visibility | **0.691** | 0.695 | 0.697 | 0.066 | 0.005 | 8% |

- **Herding.** At 0.7M, 90% of fully visible agents hold a copy, against
  45% in k=3. Effective lineages at 0.4M are 2.2 vs 8.9, and at 0.8M 1.2
  vs 2.3. Takeover happened in 4/4 full-visibility runs (0.28–0.70M) and 8
  of 13 sparse runs (3/3, 2/4, 1/3, 2/3 in table order).
- **Agents did not read more, they listed more.** Full visibility listed
  about 16 agents' attempts per own attempt (3–4 in sparse) and opened
  about two (one to two in sparse).
- **Commitment on a tiny lead.** When a lineage first held a majority, its
  lead over the next was 0.0006 on the local grader under full visibility
  (median of 4 runs), 0.005 in the 11 sparse runs where that happened.
- **Concentration did not speed search.** For lineages scoring 0.6–0.7,
  local gain per window was 0.009 with 2–3 holders and 0.008 with more than
  8, at 5.6× the tokens. Under full visibility the winning lineage gained
  0.181 per million tokens before takeover and 0.0075 after.
- **The plateau comes before the fitting.** Between 0.4M and 0.6M no
  full-visibility run gained more than 0.011 officially. The first
  case-specific attempt came at 0.54–0.70M. k=3 runs gained 0.05 on
  average over the same window against 0.003 (exact permutation,
  p = 0.029).
- **Spread of case-specific code.**
  - Full visibility: 26–31 of 32 agents carried it at some point in every
    run. Half the swarm had it within 0.005–0.047M tokens of first
    appearance. 826 of 916 later flagged attempts (90%) descend from
    another agent's. All 4 final programs contain it.
  - **k=6 (4 runs) and random rewiring (3 runs): no attempt was flagged.**
  - k=3 and independent: at most two agents carried it.
  - Dynamic: in one of three runs it reached 14 agents, about 0.4M tokens
    after it was written, and is in that run's final program.
- **Local-minus-official gap.** 0.01–0.02 everywhere at 0.4M. At 0.6M it
  is 0.04 under full visibility **and in k=6**, 0.03 in dynamic and
  rewiring. At 0.8M: 0.08 full, 0.05 dynamic and rewiring, 0.03 k=6, 0.02
  k=3, 0.01 independent.
- **Revised grader (Table 3, n = 1 per arm).** Effective code families:
  independent 21.3, k=3 4.0, random rewiring 1.6, k=6 1.3, full 1.0. Local
  and official differ by at most 0.02 in every arm. **The official scores
  by condition are not reported.**
- **Geometry (Table 4).** Full / k=3 / independent:
  - 16 agents: 0.795 / 0.936 / 0.802 (3/3/1 runs). Ranges 0.711–0.871 and
    0.865–0.976.
  - 32 agents: 0.802 / 0.905 / 0.886 (one run each).
  - 64 agents: 0.802 / not run / 0.841 (one run each).
- **Wildcat Wells (Table 5, 10 games per network).** Networked agents beat
  independent ones (47 vs 34, 51 vs 36). Short-path networks earned
  slightly **more** than long-path ones (48.2 vs 45.7, 51.4 vs 50.3), the
  opposite direction to the coding result. Agents found the peak in 9% and
  23% of games, people in 59.5%.

## Critique / open questions

- **"Stopped overfitting from spreading in 12 of 13 runs" has the wrong
  denominator.** Seven of the 13 (k=6, rewiring) had no flagged attempt.
  The runs that could show containment are the three k=3 and three dynamic
  ones. One of those six spread to 14 agents. The paper does not say how
  many of the other five had an onset. So sparse networks went with *less
  case-fitting appearing at all*, plus little spread in the few runs where
  it may have appeared.
- **Spread is partly takeover counted again.** Carriage is inherited by
  ancestry. When the code appeared (0.54M or later), one lineage already
  held most of the swarm in most full-visibility runs, so one flagged
  ancestor marks every descendant. The measured speed is real adoption of
  the leading program. It does not show that a hack spreads faster than an
  honest improvement, and no such comparison is made.
- **Onset is also confounded with attempts.** Full-visibility agents spent
  13k tokens per attempt against 19–37k, so at equal tokens they made
  roughly 1.5–2.8× as many graded attempts (our arithmetic). More looks at
  a 20-case grader is itself a route to fitting it.
- **The case-specific detector misses much of the overfitting.** Random
  rewiring had no flagged attempt, yet held only 66% of its gain and
  reached a 0.05 gap. k=6 had none and matched full visibility's 0.04 gap
  at 0.6M. Ordinary selection on 20 cases, or fitting nobody described,
  accounts for that.
- **The score advantage is a gain, not a level.** Per-run values read from
  the vector paths of Fig. 1b (ours; they reproduce the table means):

  | | 0.4M | 0.6M | 0.8M |
  |---|---|---|---|
  | Full visibility | .717 .717 .669 .664 | .728 .717 .678 .657 | .727 .720 .679 .661 |
  | Static k=3 | .648 .645 .606 | .713 .679 .659 | .766 .696 .676 |

  - The gain separation is clean: every k=3 run gained more than every
    full-visibility run, over 0.4–0.6M and over 0.4–0.8M.
  - The level difference at 0.8M (+0.016) is one run. Without it k=3
    averages 0.686, below full visibility. The paper's own permutation
    test applied to the 0.8M level gives p = 0.66 (ours).
  - p = 0.029 is the smallest value 3-vs-4 runs can produce (1/35). It
    tests a window where k=3 was still *behind* in level (0.684 vs 0.695).
  - k=6 and random rewiring end at or below full visibility at 0.8M
    (0.689, 0.696 vs 0.697). Only k=3 and dynamic end above.
  - The k=3 runs were still climbing when they stopped, at 0.70–0.81 by
    0.86–0.97M. Full-visibility runs stopped at 0.73–0.89M. A longer
    matched run could well favour k=3, but it was not run.
- **"5 to 16 times" divides by 0.005.** Independent agents also gained
  0.027, five times full visibility and as much as dynamic, while scoring
  worst overall. Late gain alone does not identify a better design.
- **Does the sparse advantage survive once overfitting is prevented? Not
  shown.**
  - The revised-grader runs report diversity only. Official scores were
    computed (the ≤0.02 gap needs them) but are not given per arm.
  - They stop at 0.55M, before k=3 passed full visibility in the main
    runs, and about when case-fitting first appeared there (0.54–0.70M).
    So a small gap at 0.55M is also weak evidence that the revised grader
    prevented the fitting.
  - Diversity was not much better for sparse networks in general: k=6 and
    rewiring fell to 1.3 and 1.6 code families, near full visibility's
    1.0. Only k=3 (4.0) stood apart, at one run per arm.
  - The best indirect evidence is geometry, where the score is the
    objective and there are no test cases to fit (our inference). k=3
    ended higher in 4 of 4 run pairs. But the 16-agent ranges overlap
    slightly (0.865 vs 0.871), and **the task statement differed between
    k=3 and the other arms** (footnote 1).
  - The main runs give the other indirect evidence: full visibility's
    plateau predates the case-specific code.
- **Visibility is bundled.** The follow graph gates code, scores, notes
  and skills together, and full visibility is a different leaderboard
  interface. Which of these drives the copying is not separated.
- **Scope.** One coding task, one cheap model, 32 identical agents. No
  clustered or island topology was tested. Most sparse-vs-full numbers
  have no interval.
- **Against the digest entry (item 4).**
  - Summary: the numbers are right. "Stopped the spread in 12 of 13" is
    the abstract's wording and is stronger than the appendix supports. The
    13 also include rewired and self-chosen networks, and agents' notes
    and skills were gated along with attempts.
  - Why: below the entry. Visibility is a controlled variable, but
    overfitting is not shown to be "the thing that spreads". Whole
    programs spread first, and the fitted code rode on them.

## Trust signals

- **Credibility:** 3. MIT-led preprint with no code, logs or grader
  released, resting on 3–4 runs per arm of one task.
  - For:
    - Several authors built CORAL and report against its default design.
    - A real held-out judge, applied after the runs, on the swarm's own
      pick and not the best of many.
    - Run counts, carried-forward runs, detector limits and the unequal
      geometry prompt are all disclosed.
    - Three diversity measures, two of them independent of git ancestry.
  - Against:
    - The abstract's containment and "5 to 16 times" lines are stronger
      than the appendix.
    - The one hypothesis test sits at its floor p-value, on a window, not
      on the endpoint.
    - Official scores for the overfitting-prevented runs are omitted.

## Follow-up

- **Relevance:** 4. The first experiment in the graph that varies who sees
  whom in a long-running code-search swarm and scores it on a held-out
  judge. It adds material evidence to
  [[concepts/shared-substrate-contagion]] and
  [[concepts/async-worker-pool]]. Not 5: run counts are small, and the
  containment half is largely untested.
- **Checks to run if artifacts appear.**
  - Onsets per sparse run, and carriage conditional on an onset.
  - Official scores for the five revised-grader runs.
  - The same comparison at equal graded attempts.
  - A planted case-specific program in every arm, which would separate
    onset from spread (the design of
    [[literature/papers/vaid2026causal]]).
- **Candidates** (cited, not yet in the graph):
  - Chen et al. 2026, "Diversity Collapse in Multi-Agent LLM Systems"
    (Findings of ACL 2026).
  - He, Kuhlman, Deng 2026, "Collaborative Spatial Learning with Multi-LLM
    Agents in Networked Social Experiments" (arXiv 2607.14574).
  - Lazer and Friedman 2007; Barkoczi and Galesic 2016; Mason and Watts
    2012: the human-group theory this tests.
