---
kind: paper
title: "Suggested Change Is a Separate Test for Memory-Retirement Gates"
authors: ["Xupeng Chen", "Chenqian Le"]
institutions: ["Dimension Gate", "New York University"]
year: 2026
venue: "arXiv 2610.15710 (cs.AI), v2 2026-11-29, preprint, 18 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2610.15710"
code_url: null    # App. A: code, labels, contract and outputs "will be released upon publication"
citations: null
source: "raw/papers/chen2026suggested.pdf"
added: "2026-12-28"
relevance: 3
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/verified-memory-writes]]"
  - "[[concepts/typed-claim-partition]]"
  - "[[concepts/programmable-evaluator-oracle]]"
  - "[[concepts/agent-native-memory]]"
tags: ["memory-update", "memory-retirement", "premature-deletion", "supersession", "pending-evidence", "stale-benchmark", "typed-decision-model", "jev", "anyjev", "mem0", "llm-annotators", "llm-majority-gold", "human-labels", "label-provenance", "pre-registration", "held-out-failure", "correlated-errors", "threshold-shift"]
---

# Suggested Change Is a Separate Test for Memory-Retirement Gates

## TL;DR

Should a memory system delete "I drive a blue sedan" when the user later says
"Test-drove a hatchback today"? The authors split "changed" into *established*
and *suggested*, relabel 500 test pairs, and test gates that decide to retire a
stored claim. Jev, a small typed decision model, used as a yes/no gate retires
**39.2% [30.1, 49.1] of the 97 claims whose change is only suggested**. A gate
written from the authors' contract cuts that to **15.5% [9.6, 24.0]**, and loses
15.3 points of detection against a preregistered budget of 10 (p.5–6).

**The rates rest mostly on LLM labels.** 72 of the 97 hints have LLM-majority
gold; people labelled 25. On those 25 the gates retire **80% and 48%** (p.6). On
a held-out split the better gate retires 24.4%, over the 20% bar (p.12).

## Claims

- Changed/unchanged labels reward a gate for deleting on a hint. Only 72 of 179
  "changed" pairs in the STALE benchmark meet the contract's bar for an
  established change (p.1, p.4).
- A binary Jev gate fails the safety bar. The contract gate passes on the test
  set by its point estimate only (§5.1).
- The prompt and input make the difference, not having three options (§5.2).
- Do not delete on a binary score from a gate that was never scored on suggested
  changes. Attach the remark as pending evidence instead; this was not tested
  end to end (abstract).

## Methods

- **The contract.** SUPERSEDED (retire), NEEDS-CONFIRMATION (keep and attach the
  remark) or COMPATIBLE (do nothing). The annotators' test: if you must write
  "assuming…" to reach SUPERSEDED, it is NEEDS-CONFIRMATION (p.3).
- **Pairs.** From STALE's 400 scenarios: 179 change pairs, 179 cross-session and
  142 same-conversation controls for test, and a separate vault of 176 (p.3).
- **Measures.** Detection on established changes, premature retirement on
  suggested ones, false invalidation on the rest. Bar: at most 20% premature and
  5% false (p.3).
- **Gates.** Jev binary (an existing prompt; sees the claim and the later
  remark), Jev three-way (contract prompt; also sees the earlier utterance),
  Claude Sonnet 5, an entailment model, Mem0's update step and AnyJev on
  Qwen3-8B, and two simple rules (p.5).
- **Registration.** Hypotheses hash-frozen before sampling, with eight dated
  addenda. The later tests have their own written plans (p.3, p.14).

## How much rests on human labels

| Set | Items | Labelled by a person | Gold otherwise |
|---|---|---|---|
| All test pairs | 500 | 72 | majority of three LLMs |
| Suggested changes, test | 97 | **25** | 72 LLM-majority |
| Established changes, test | 72 | 28 (ours, from Table 5 and the vault counts) | 44 |
| Suggested changes, vault | 41 | 16 | 25 |

- **Two of the three LLM annotators are the same family** (Claude Sonnet 5 and
  Claude subagents); the third is GPT-6 Astra. Pairwise agreement on change pairs
  is κ 0.28, 0.22 and 0.60 (p.4).
- **People often disagreed with the majority.** The author overturned 8 of 20
  items where Astra cast the deciding vote, which triggered the preregistered
  switch to human labels, and 5 of 20 in a random audit. Only one of those five
  changes a retire decision (p.4, p.13).
- **The human labels are not independent either.** One author did 41. The other
  68, test and vault together, were first filled in by a Codex agent running
  Astra. A second person, now also an author, then labelled them on a page
  without the agent's labels and matched its retire decision on **68 of 68**, at
  a median of 6 seconds an item. The authors
  decline to call this an independent reading (p.4).
- By our count 15 of the 25 human-labelled hints come from the one author's
  batch of 41 (p.16) and 10 from the second person's.
- **A blind relabel by an outsider was planned and not run**, for lack of an
  annotator (p.18).

**What this does to the results**

| Hints labelled by | Binary gate | Contract gate |
|---|---|---|
| People (25) | 80.0% [61, 91] | 48.0% [30, 67] |
| LLM majority (72) | 25.0% [16, 36] | 4.2% [1, 12] |
| All 97 | 39.2% | 15.5% |

(Rates p.6; the split intervals are ours.) 12 of the contract gate's 15 premature
retirements fall on the 25 human-labelled items. Those items mostly reached a
person *because* the LLMs had split, so they are harder by selection. The gap
mixes hard items with flattering labels, and the data cannot separate the two.

The ranking of the gates does not depend on it. With no human labels at all the
figures are 41.0% and 17.0%, and every verdict stands (p.6). What depends on the
LLM labels is the claim that any gate is *safe enough*.

## Results

- **Main table (Table 1, p.6).**

  | Gate | Detects established (n=72) | Retires on a hint (n=97) |
  |---|---|---|
  | Jev, binary | 93.1% | 39.2% |
  | Jev, contract three-way | 77.8% | 15.5% |
  | Claude Sonnet 5, contract text | 80.6% | 14.6% (n=89) |
  | Entailment model | 80.6% | 36.1% |
  | Mem0 update step, Qwen3-8B | 33.3% | 8.2% |
  | AnyJev three-way, Qwen3-8B | 45.8% | 12.4% [7.2, 20.4] |

- **Clear non-changes are easy for Jev.** 0 of 141 same-conversation controls
  retired. On the 18 STALE "changes" that gold calls compatible, the binary gate
  retired 4 and the three-way 3 (p.5).
- **It is the prompt and the extra input.** With the contract prompt and input, a
  plain yes/no answer retires 18.6% and three options 17.5% (p = 1.00; Table 6,
  p.18). Prompt and input were not separated from each other.
- **Raising the threshold does as well.** The binary gate at 0.65 gives 79.2%
  detection and 17.5% premature, not preregistered (Fig. 3, p.7).
- **The held-out split was worse.** On the vault the contract gate retires 24.4%
  [13.8, 39.3], the binary gate 43.9%. A cascade picked from 26 candidates went
  from 6.5% on development data to 26.8% (p.11–14).
- **Label names matter.** Swapping the option names while keeping the
  definitions drops detection from 77.8% to 51.4% (p.6).
- **Correlated gold hides errors (Prop. 1, p.11).** Measured error is too low
  when the system shares more than half of the gold's mistakes. In one small
  case, 27 vault items, the escalation model shares 7 of 11.

## Critique / open questions

- **The abstract is at the evidence and unusually open about it.** It gives the
  25-item split, the 48% and the AI pre-fill. It leaves out that the contract
  gate failed on the vault and that its interval on test crosses the bar.
- **The robust finding is about labels, not about Jev.** A benchmark that calls
  every hinted change "changed" cannot see premature deletion. This is partly by
  definition, since the contract excludes changes in a related attribute. On
  same-attribute pairs 30 of 89 are not established (p.13).
- **"A three-way gate cuts it" should read "a better prompt with more input
  cuts it".** The paper says so; a quick reader will miss it.
- **No outcome is measured.** Nothing shows what a premature deletion, or a pile
  of pending remarks, costs an assistant later.
- One English benchmark of generated chats about personal facts, one pinned
  version of a hosted model whose training data may include STALE (p.5).
- Pair-level intervals treat pairs from one scenario as independent, and
  p-values are unadjusted (p.3).

## Relation to the graph

- [[literature/papers/khan2026surfacing]]: a groundedness score marked true
  records superseded 123 times against 3 rejections, under a planted lie. Here
  there is no adversary, and the gate still removes true claims on a hint. Both
  place the damage at supersession.
- [[literature/papers/chhikara2025mem0]]: the update step tested here is Mem0's.
  It errs the other way, detecting a third of established changes, though with a
  small substitute model and not Mem0 as deployed.

## Trust signals

- **Credibility:** 3. Two little-known authors, unreviewed, with nothing released
  yet. Raised from 2 for frozen hypotheses, a preregistered label check that went
  against them, a reported held-out failure, and a full account of how the human
  labels were made.

## Follow-up

- **Relevance:** 3. A clean distinction for [[concepts/verified-memory-writes]]
  and a good example of label provenance. Personal-fact chat memory, small human
  sample, no downstream effect, so it moves no concept alone.
- **For this box (our inference).**
  - A later note that only suggests an earlier claim is out of date should be
    attached to it, not replace it. The "assuming…" test is a usable rule for
    `/ingest` and `/lint` when they meet a possible contradiction.
  - When LLMs supply the gold, report the result separately for items people
    labelled, and say why those items reached a person.
- **What would change this note:** the planned blind relabel by an outsider, a
  second benchmark, or a downstream test of pending evidence against deletion.
- **Candidates** (cited, not in the graph): Chao et al. 2026, STALE (arXiv
  2605.06527), already listed by two notes; Patel 2026, Supersede (arXiv
  2606.27472); Zhang and Li 2026, ConsistencyGate (arXiv 2607.22962).
