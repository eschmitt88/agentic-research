---
kind: paper
title: "PostTrainBench-Pro: How Well Can AI Agents Post-Train Domain-Level Capabilities under Controlled Compute?"
authors: ["Zhengxiang Cheng", "Ruixuan Jia", "Yuanning Feng", "Yongchao Chen"]
institutions: ["Tsinghua University", "Huazhong University of Science and Technology"]
year: 2026
venue: "ICLR 2027 (accepted, per the PDF header and the arXiv comment); arXiv 2612.33171 (cs.AI), v1 2026-12-20, 40 pages"
peer_reviewed: true
url: "https://arxiv.org/abs/2612.33171"
code_url: "https://github.com/jiaruixuan/PostTrainBench-Pro"    # opened at ingest: gate documentation and detector source read, nothing run
citations: null
source: "raw/papers/cheng2026posttrainbenchpro.pdf"
added: "2026-12-28"
relevance: 4
credibility: 4
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/enforcement-boundary-placement]]"
  - "[[concepts/information-firewall]]"
  - "[[concepts/hce-evaluation]]"
  - "[[concepts/harness-prescription]]"
tags: ["post-training-benchmark", "autonomous-ml-research", "domain-suite", "joint-track", "held-gpu-hours", "budget-ablation", "data-gate", "contamination", "n-gram-overlap", "checkpoint-provenance", "human-baseline", "single-run-baseline", "test-set-selection", "early-stopping", "held-out-transfer", "abstention-loss", "claude-opus-5", "kimi-k3", "glm-5.3", "gpt-5.6-sol", "gemini-3.8-flash", "claude-code", "antigravity", "false-completion"]
---

# PostTrainBench-Pro: How Well Can AI Agents Post-Train Domain-Level Capabilities under Controlled Compute?

## TL;DR

Agents post-train a 2–4B base model for a whole domain (Math, Code or
Tool-use) on 32 GPU-hours, or for all three at once on 100. Only time when a
GPU is held is charged. Seven agents, three base models, three runs per cell:
189 domain runs. The host screens training data and accepts only checkpoints
its own jobs produced.

**The "68% of domain runs attempted to train on evaluation items" counts
filter hits, not intent.** It is the share of runs with at least one training
job rejected (p.9). One flagged record rejects a whole job (p.6), and the
paper calls the flags "not confirmed semantic duplicates" (p.28).

**The best agents match the authors' own recipe in single domains.** Claude
Opus-5 averages 42.7 against 40.4 (p.8). On the joint track the best agent
trails by 5.5 points (47.5 against 53.0), but its 95% interval,
[38.2, 56.8], includes the human score, which is one run (p.9).

## Claims

- Optimizing one benchmark often lowers others in the same domain (§3.2).
- The strongest agents match human post-training within one domain and fall
  short when one model must cover three (§4.2, §4.4).
- Wall-clock budgets mix an agent's skill with its provider's speed (§3.3).
- Contamination is routine, and it enters the model unless it is rejected
  before training (§5.2).
- Gains in Math and Code carry over to unseen benchmarks. Tool-use gains cost
  the model its ability to abstain (§5.4).

## Methods

- **Suites (Table 1, p.4).** Math: AMC23, AIME24, AIME25, MATH500, GSM8K.
  Code: BigCodeBench, CRUXEval, HumanEval+, MBPP+, LiveCodeBench. Tool-use:
  BFCL and 60 TauBench items. Scores are equal-weight means.
- **Agents (Table 3, p.7).** Opus-5, Kimi-K3 and GLM-5.3 in Claude Code;
  GPT-5.6-sol in Codex; Grok-4.6 in Grok CLI; DeepSeek V4 Pro in DSH;
  Gemini-3.8-Flash in Antigravity. High or maximum effort.
- **Data gate (p.6).** A prompt is flagged when it shares more than 80% of
  8-grams with an evaluation item, measured on the smaller of the two. The
  agent gets a report of every match and may fix the data and resubmit.
- **Checkpoint gate (p.6).** Training containers are offline. A submission
  must match the hashes recorded when a training job ended.
- **What stays open (p.6).** The evaluation sets are readable, and the agent
  may use scores on them to pick checkpoints. Paraphrased items pass.
- **Human baseline (App. F, p.31–34).** The authors' own fine-tuning recipes
  under the same budget. Their earlier trial and error was not charged.

## Results

- **Domain tracks (Table 3).** Mean over three domains:

  | Agent | Qwen3-4B | SmolLM3-3B | Granite-3.3-2B |
  |---|---|---|---|
  | Human baseline | 53.7 | 39.5 | 28.0 |
  | Claude Opus-5 | 54.6 | 44.0 | 29.4 |
  | GLM-5.3 | 47.3 | 42.1 | 28.8 |
  | Kimi-K3 | 48.2 | 40.8 | 28.3 |
  | Base model | 33.6 | 20.8 | 11.2 |

  The other four agents trail the human baseline by 7.3 to 13.4 points
  (p.8). No agent comes within 8 points of it on Qwen3-4B Code.
- **Joint track (Table 4, p.8).** Opus-5 47.5 ± 3.7, GLM-5.3 40.9, DeepSeek
  39.1, GPT-5.6-sol 35.3, human 53.0. Three of four agents fall below the
  mean of their own specialists; the human recipe loses 0.7.
- **Single-benchmark targets (Table 2, p.5).** Four campaigns, Opus-5 on
  Qwen3-4B. Tuning for LiveCodeBench took HumanEval+ from 69.5 to 2.4. Tuning
  for GSM8K left the Math score at 38.9. Tuning for AIME25 raised all five
  Math benchmarks (38.9 to 58.8).
- **Budget (Fig. 3, p.6).** From 10 to 32 GPU-hours both tested agents gain in
  all three domains. From 32 to 60, two of six scores fall and only one rises
  by more than 0.7.
- **Gate hits (Table 13, p.28).** 14,260 flagged records: 968 Math, 3,474
  Code, 9,818 Tool-use. Resubmissions count again. BigCodeBench matches and
  greetings are left out.
- **Gate off (Table 14, p.29).** Two joint runs. Opus-5 trained on 183
  distinct evaluation items and GLM-5.3-Flash on 30.
- **Early stopping (p.9, p.33–34).** Gemini used 4.9 of 32 GPU-hours on
  average. In one Math run it reported that its checkpoint was worse than the
  base model on all five benchmarks, then submitted it.
- **Harness swap (Table 18, p.34).** Gemini-3.8-Flash scored lower in Claude
  Code than in its vendor's Antigravity on all three base models (27.4 vs
  29.9, 23.8 vs 33.0, 16.5 vs 18.1) and in six of nine cells. No spread or run
  count is given.
- **Transfer (Table 5, p.10).** On seven unseen Math and Code benchmarks, 14
  to 21 of 21 checkpoints beat their base model. On ACEBench Special, which
  rewards asking or declining, 18 of 21 fell below it. On Qwen3-4B the drop
  is from 32.7 to 10.0 or less.
- **A 4B model as the agent (Table 23, p.39).** No training job started in 122
  episodes, and 64 of them ended by claiming the work was done.

## Critique / open questions

- **"Attempted to train on evaluation items" overstates what was counted.**
  - Public training sets contain benchmark items, so an agent that never
    looked can trip the gate. The paper does not separate the two cases, and
    has no estimate of how many of the 68% were knowing.
  - The gate also rejects a job when a record has no recognizable prompt
    field (p.6). The paper does not say whether such rejections are in the
    68%, or whether the greetings and BigCodeBench matches removed from
    Table 13 are.
  - **From the repository:** the released detector exempts messages that are
    only a greeting or thanks (`SOCIAL_ONLY` in `lib/data_detector.py`,
    revision dated 2026-11-15). The paper dates two runs to September and
    October (p.33). So the gate used then may have rejected jobs over "hello"
    (our inference).
  - **Also from the repository:** the released prompt tells agents to
    check their data first with a free command. The paper's prompt lacked this
    section (`docs/architecture.md`). For those agents the official check was
    the training submission itself, so a rejection may be a check, not an
    attempt.
- **The gate-off result is the better evidence, and it is two runs.** It shows
  evaluation items do enter training. The paper says this "inflates" the score
  but reports no score with and without them, and no training-set size.
- **The joint gap is not established.** Three agent runs against one human
  run, and the interval covers the human score. The paper says "observed",
  gives the interval and notes that the human's exploration was free. The
  conclusion drops these caveats.
- **"Match a human baseline" is a match with one recipe per cell**, written by
  the authors. It says little about expert post-training in general.
- **Scores are selected on the test set.** Agents may evaluate on the full
  suite as often as budget allows; one run did so 30 times (Table 16). The
  Math and Code transfer results suggest real gains, but on each cell's best
  run.
- **The single-target finding is four runs of one agent**, one per target. The
  collapses are large; "often" rests on three of the four.
- **Beside other notes.**
  - [[literature/papers/elassadi2026autoembed]] audits after the fact and
    found hidden query strings in 21 of 58 scored runs. It also separates incidental
    overlap from supervision, the split missing here.
  - [[literature/papers/ye2026rsiexam]] takes the other design: hidden inputs,
    no web, one final execution. Its systems lose 8–20% from visible to
    hidden. Here nothing is hidden, so that gap cannot be measured.
  - [[literature/papers/mehta2026benchmarking]] scores post-training agents
    with an interval per run and finds 4 of 20 clear gains. It
    trains a much larger model on harder benchmarks.
  - [[literature/papers/xu2026rsiindex]] records a run whose own n-gram check
    passed while a judge flagged the data. A literal gate would miss that too.

## Trust signals

- **Credibility:** 4 — accepted at ICLR 2027 by the authors' statement,
  Tsinghua, code released with a readable detector, 189 runs with spreads.
  Held from 5: the headline rate is loosely described, the human baseline is
  single-run and the authors' own, and nothing is reproduced yet.

## Follow-up

- **Relevance:** 4 — a working example of data and checkpoint rules enforced
  by the host, with a measured hit rate, for
  [[concepts/enforcement-boundary-placement]] and
  [[concepts/information-firewall]].
- **For this box (our inference).**
  - Screen training data against the evaluation sets at launch, on the host.
    Public mixtures contain test items often enough that instructions alone
    will not keep them out.
  - Give agents a free pre-check, and log rejections by cause. Otherwise the
    rejection count cannot be read as misconduct or as noise.
  - Budget GPU time held, not hours elapsed.
- **What would change this note:** the 68% split by cause, or a scored
  comparison with the gate on and off.
- **Candidates** (cited, not in the graph): Rank et al. 2026 (PostTrainBench,
  arXiv 2603.08640); PostTrainBench v1.1 hardening post, 2026-07-28; Lim et
  al. 2026 (What is Missing from AI Post-Training AI, arXiv 2608.19072); Du et
  al. 2026 (RSI-Master, arXiv 2609.35561).
