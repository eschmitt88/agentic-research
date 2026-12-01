---
kind: paper
title: "The Cost of Failure: Quantifying the Downstream Impact of Error Histories in LLM Agents"
authors: ["Jiahao Wang", "Ruichuan An", "Xinru Jiang", "Sihan Yang", "Hao Liang", "Bohan Zeng", "YiFan Zhang", "Aijun Yang", "Xiaohua Wang"]
institutions: ["Xi'an Jiaotong University", "Peking University", "Northeastern University", "Institute of Automation, Chinese Academy of Sciences (National Laboratory of Pattern Recognition)"]
year: 2026
venue: "arXiv 2611.35727 (cs.AI), v1 2026-11-26, preprint (8-page main text plus appendices A–J)"
peer_reviewed: false
url: "https://arxiv.org/abs/2611.35727"
code_url: null    # Appendix B.1 prints the core TFAS advantage function; no repository is named
citations: null
source: "raw/papers/wang2026cost.pdf"
added: "2026-12-01"
relevance: 3
credibility: 2
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/context-eviction-policy]]"
  - "[[concepts/scripted-tool-pipelines]]"
  - "[[concepts/lossless-context-offload]]"
tags: ["failure-history", "error-token-density", "context-pollution", "matched-prefix-intervention", "token-matched-control", "alfworld", "retool", "openthinkimg", "qwen3", "grpo", "advantage-shaping", "tfas", "eviction-priority", "observational-headline"]
---

# The Cost of Failure: Quantifying the Downstream Impact of Error Histories in LLM Agents

## TL;DR

When an agent's action fails, the failed call and its error message stay
in the transcript. The paper asks whether that retained text itself hurts
later decisions. Its answer comes in three parts: an observational density
measure (Error Token Density, ETD, the share of history tokens that are
failed actions plus their feedback), a matched-prefix intervention on
ALFWorld, and an RL method (TFAS) that trains agents to produce fewer
failures. About half the paper is the training method.

Four results matter for this graph:

1. **Failure content costs more than its length, by a small, flat
   amount.** Branching from the same ALFWorld prefix and environment
   state with the same remaining budget, inserting k invalid-action/error
   turns lowered success by 4.3–8.8 pp, against 0.9–5.9 pp for
   token-matched neutral turns (Table 1). The failure-specific excess per
   cell is 3.8, 1.9, 2.6 pp at ρ = 0.25 and 2.0, 3.0, 2.9 pp at ρ = 0.5
   for k = 1, 2, 3 (our arithmetic). That is the entry's 1.9–3.8. It does
   not grow with k. At k ≥ 2, half to two-thirds of the insertion cost is
   the neutral (length or turn) part (our arithmetic).
2. **Deleting the two most recent failure turns helped a lot, but with no
   length control.** D1 gave +2.0 to +2.5 pp. D2 gave +13.6 (ρ = 0.5) and
   +20.0 pp (ρ = 0.25). Deletion removes tokens as well as content, there
   is no "delete two non-failure turns" arm, and D1 and D2 run on
   different sets of eligible prefixes (the paper says both).
3. **The 40.1% → 6.7% gradient is mostly "any error vs none".** In
   natural Qwen3-8B rollouts (Fig. 2), success is 40.1% at ETD = 0 and
   16.7% in the lowest nonzero bucket (0, 0.1). Further buckets give
   14.1, 11.7 and 6.7%. So the first error carries 23.4 of the 33.4-point
   drop (our arithmetic). The paper labels this an association. The
   cross-model table (Table 2) is the same split: error-free minus
   error-containing success gaps of 17–66 pp, including GPT-5/5.1,
   Claude Sonnet 4, Gemini 3 Flash and DeepSeek V3.2. It is also
   observational.
4. **Training against failures raised accuracy in 6 of 6 settings, after
   very short training.** TFAS normalizes a trajectory-level
   valid-call fraction separately from task success within each GRPO
   group, then mixes the two advantages. Gains over outcome-only RL run
   3.3–10.0 pp. ETD falls 26.5–67.7% relative (Table 3). The same signal
   added at the reward level ("Tool Valid Reward") raised ETD in 3 of 6
   settings. Runs are 8–40 optimizer steps, and outcome-only RL barely
   moved ALFWorld (31.4 → 31.2 for 8B).

For [[concepts/context-eviction-policy]] the answer to "evict failures
first?" is a weak yes, with a scope that matters. The comparison arm is
token-matched filler, not useful history. So the paper shows a failure
turn is worse than filler. It does not show it is worse than an old
successful action or observation, and it does not test whether removing a
failure makes the agent retry it.

## Claims

- Retained execution-failure content lowers continuation success beyond
  the cost of added context, with environment state, remaining budget,
  turn count and added tokens controlled (ALFWorld only).
- Removing existing failure turns improves continuation success.
- Lower success after errors is general across text and vision-language
  agents and closed models (offered as prevalence, not causation; the
  paper keeps this distinction).
- Training principle: reduce avoidable execution failures before their
  feedback enters the context. Final reward alone cannot tell apart
  trajectories with the same outcome and different failure histories.
- TFAS improves overall accuracy and gives the lowest ETD in all six
  model–environment settings. Larger ETD reductions come with larger
  accuracy gains, "in exactly the same rank order".

## Methods

- **ETD.** Failed actions are malformed calls, exceptions and rejected
  environment actions. ETD = |τ_err| / |τ| over the final accumulated
  history. It weights a failure by its error text, not just its count.
- **Natural rollouts (Appendix D).** Qwen3-8B on ALFWorld via vLLM,
  greedy decoding, ≤ 256 new tokens per turn, repetition penalty 1.05,
  budget B = 20 turns, four rollouts per game. Bucket counts are not
  reported. Figure 2 shows shaded bands with no stated method.
- **Matched interventions (§3.3).** At normalized anchors ρ ∈ {0.25,
  0.5}, branch from the same unfinished prefix and state with the same
  remaining budget. E_k inserts k ∈ {1, 2, 3} state-preserving
  invalid-action/error turns. N_k inserts the same number of turns,
  token-matched. D_k removes the most recent k complete failure turns
  from an eligible prefix. Each branch is compared with continuing the
  unmodified prefix.
  - **Not reported:** the model (§3.3 does not name it; Qwen3-8B is our
    inference from §3.2), the number of prefixes or tasks per cell, the
    baseline continuation success, what a neutral turn contains, and how
    inserted failures are built (templated, sampled from the agent's own
    errors, or repeats of one action). Without the neutral content the
    "beyond length" claim cannot be fully read. Filler that looks like a
    successful observation and filler that is irrelevant text are
    different controls.
  - **Repeats (Table 12, ρ = 0.25 only).** Three evaluation seeds with
    tasks, anchors, content and budget fixed. E1 −4.6 ± 0.90 vs N1
    −0.9 ± 0.63. E2 −5.6 ± 0.43 vs N2 −3.7 ± 0.29. E3 −8.1 ± 0.29 vs N3
    −5.5 ± 0.29. D1 +2.6 ± 0.29, D2 +20.0 ± 0.63. The intervals are
    t-intervals on 3 seeds (they reproduce from the runs, our arithmetic).
    They cover seed noise only, not task sampling.
- **Cross-domain split (§3.4, Table 2).** ReTool (code-interpreter maths),
  OpenThinkImg (chart reasoning with vision tools) and ALFWorld. Five
  models each. Tool-using trajectories are split by whether they contain
  any execution error. Trajectories with no tool call count in Overall
  but not in the split, which is why Overall is often far below both
  halves (e.g. Qwen3-VL-8B: 48.8 overall, 16.2 / 73.8 split).
- **TFAS (§4).** R_tool = valid calls / tool calls per trajectory.
  A_tool and A_acc are each z-scored within the prompt group, then
  Â = (1 − λ)A_acc + λA_tool, broadcast to every response token. The
  tool advantage still ranks trajectories when every rollout in a group
  succeeds or fails. It gives no per-action credit.
- **Training.** verl + FSDP on A800s. Qwen3-4B-Instruct-2507 and
  Qwen3-8B on ReTool (DAPO, 40 steps, λ = 0.5, AIME 2025 eval) and
  ALFWorld (GRPO, 23 steps, λ = 0.17, KL 0.15). Qwen3-VL-4B/8B on
  OpenThinkImg (GRPO, 8 steps, λ = 0.5, CharXiv eval). Tool Valid Reward
  uses the same signal and weight, added before normalization. The λ
  sweep (Fig. 4) is on OpenThinkImg-4B only.
- **Repeats.** Appendix E says three runs per configuration, but only
  ALFWorld is reported (Table 11). ReTool and OpenThinkImg numbers look
  single-run.

## Results

- **Interventions (Table 1, pp change in success vs unmodified prefix).**

  | k | E (ρ .25 / .50) | N (ρ .25 / .50) | E − N (our arithmetic) | D (ρ .25 / .50) |
  |---|---|---|---|---|
  | 1 | −4.7 / −4.3 | −0.9 / −2.3 | −3.8 / −2.0 | +2.5 / +2.0 |
  | 2 | −5.7 / −6.0 | −3.8 / −3.0 | −1.9 / −3.0 | +20.0 / +13.6 |
  | 3 | −8.2 / −8.8 | −5.6 / −5.9 | −2.6 / −2.9 | – / – |

  At k = 1 the failure part dominates (81% and 47% of E is excess over
  N). At k = 3 the neutral part is 68% and 67% of E (our arithmetic).
- **Natural ETD (Fig. 2, Qwen3-8B ALFWorld).** 0: 40.1%. (0, 0.1):
  16.7%. [0.1, 0.2): 14.1%. [0.2, 0.4): 11.7%. ≥ 0.4: 6.7%.
- **Failure-conditioned split (Table 2, error-free minus with-error
  success, pp).** ReTool 19.0–41.6. OpenThinkImg 21.0–65.7. ALFWorld
  17.3–50.3. Error prevalence varies widely: Claude Sonnet 4 had errors
  in 77.1% of ALFWorld tool-using trajectories, Gemini 3 Flash in 5.0%,
  GPT-5.1 in 9.4%.
- **TFAS (Table 3), overall accuracy, outcome-only RL → TFAS.** ReTool
  4B 50.4 → 54.7, 8B 55.1 → 58.4. OpenThinkImg 4B 44.3 → 49.3, 8B
  49.2 → 52.9. ALFWorld 4B 17.8 → 24.3, 8B 31.2 → 41.2. ALFWorld repeats
  (Table 11): 8B 31.2 ± 2.98 vs 41.4 ± 1.65; 4B 17.5 ± 1.65 vs 24.2 ±
  0.76.
- **ETD after training.** ALFWorld 8B 8.7 → 2.8%, 4B 23.7 → 10.1%
  (Tool Valid Reward: 36.1%). ReTool ETD is under 2% for every policy,
  and OpenThinkImg under 3.5%. So in two of three environments failure
  text was a small share of context before training.
- **Err Acc** (success among error-containing trajectories): TFAS is best
  on ReTool, ALFWorld (8B 21.0 → 52.4) and OpenThinkImg-8B. It is not
  best on OpenThinkImg-4B (outcome-only 19.4 vs TFAS 10.7).
- **Gains track ETD cuts (Fig. 5).** The six settings have the same rank
  order on both. Two ALFWorld points lead both rankings, so environment
  is a confounder. n = 6 settings, not independent.

## Critique / open questions

- **Against the digest entry: at.** The numbers are right and the entry
  already frames the ETD gradient as association and the insertion as
  matched. What it leaves out: (a) the excess is flat at about 2–4 pp and
  does not scale with the number of failures. (b) "Deleting them helps"
  has no length control, and its +13.6–20 pp is the least controlled
  number in the paper. (c) Everything causal is one environment, one
  ~8B model and a 20-turn budget. (d) Half the paper is a training
  method the hub cannot use.
- **What "neutral" controls for.** Matching tokens and turn count rules
  out pure length. It does not rule out "any off-task turn", "a turn
  showing a non-progress action" or "a turn the agent did not write".
  The neutral turn is not described, so the excess could be a property
  of looking like the agent's own action history rather than of failure
  per se. One mechanism the figures show but do not isolate is
  self-imitation: Figure 3's baseline repeats one invalid action. If an
  inserted failure invites a repeat, that would explain why D2 (which
  can break a two-step loop) gains far more than D1. That is our
  hypothesis.
- **Deletion has a hidden cost the design cannot see.** A failure turn
  carries information ("this action is not admissible here"). The paper
  does not report whether D_k branches re-attempt the deleted action.
  In ALFWorld a retry costs one turn of a 20-turn budget. In a research
  pipeline a retried failure can cost a GPU job or a paid API call. This
  is the gap [[concepts/lossless-context-offload]] names: the deletion
  arm is a prune with no address and no one-line stub ("tried X; failed
  with Y"), and the stub arm is the one this hub would want.
- **Sample sizes are missing for the load-bearing table.** There are no
  per-cell n, no baseline success and no task-level intervals. The seed
  CIs are tight (± 0.3–0.9 pp) because tasks are fixed. Greedy decoding
  (Appendix D, if it also applies to the interventions) makes seed
  variation small by design. A 2 pp effect on a few hundred ALFWorld
  continuations could be inside task-sampling noise. We can't check.
- **TFAS gains come at very short training.** At 23 ALFWorld steps
  outcome-only RL did not move the base model (31.4 → 31.2). The dense
  validity signal helps most when outcome variance is zero in most
  groups. So "TFAS beats outcome RL" may be "a dense signal beats a
  sparse one early" more than "fewer failures in context". The Fig. 5
  rank match does not separate these. ReTool is evaluated on AIME 2025
  (30 problems). If each problem is sampled once, the 3.3 pp 8B gain is
  one problem (our arithmetic). The sample count is not stated.
- **Frontier relevance is observational only.** Closed models appear only
  in Table 2's split, where task difficulty confounds both error rate and
  success. Nothing here measures the cost of a retained failure for an
  Opus-class model. Neighbouring evidence in this graph is mixed:
  [[literature/papers/jain2026monitor]] flushed the chat after three
  invalid tool responses (gpt-5.6-luna, SymPy) and got 0/20 vs 1/20.
  [[literature/papers/fan2026empirical]] found a 30B model's out-of-
  interface emissions ended 66% of bash-only runs, which is the
  invalid-loop shape at a different scale.
- **Consistent with neighbours.** [[literature/papers/sun2026scipivot]]
  found an agent's own retained record lowered later choices. Here the
  retained record is the agent's failures. Both say that what stays in
  context is not neutral evidence. Neither isolates the mechanism.

## Trust signals

- **Credibility:** 2.
  - For:
    - A matched-prefix design with a token-matched control. Few
      papers in this graph run that control.
    - The paper keeps observational and causal claims apart in its
      own text.
    - Three-seed repeats with CIs for the ALFWorld intervention and
      main experiment.
    - Full hyperparameter tables, and the core TFAS code printed in
      Appendix B.1.
    - Reputable groups (PKU, XJTU, CASIA).
  - Against:
    - Not peer reviewed, and no released repository.
    - The causal table has no sample sizes, no baseline rate, and no
      description of the neutral or inserted-failure content.
    - Causal evidence is one environment and (apparently) one 8B model.
    - Training runs are 8–40 steps. Only ALFWorld has repeats reported,
      despite Appendix E saying all configurations were repeated.
  - Not 3: the one result this graph needs, the 1.9–3.8 pp excess,
    cannot be checked against noise or its control content from the
    paper. Not 1: the design is right and the authors are identifiable
    and careful in their claims.

## Follow-up

- **Relevance:** 3.
  - It is the first matched, token-controlled evidence in the graph
    that failure text in context has a cost beyond its length. That
    bears directly on the eviction-priority question in
    [[concepts/context-eviction-policy]], and on why
    [[concepts/scripted-tool-pipelines]] keeps intermediate failures out
    of the conversation.
  - Not 4: the effect is 2–4 pp on an ~8B model in a 20-turn toy
    environment. The control is filler, not useful history. The paper's
    main contribution is an RL method the hub cannot apply. It refines
    an eviction priority. It does not change the concept's guidance.
- **Checks a future reader can run cheaply.**
  - Ask the authors, or look for a v2, for per-cell n, the neutral-turn
    text and whether the inserted failures repeat a real agent action.
  - In this hub's own Claude Code transcripts, count tool-error turns
    per session (an ETD analogue) and see whether sessions with error
    runs end in a `/wrap` failure or a retry storm. That is
    observational, but cheap.
- **The experiment to want** (not in the paper): with failure, filler,
  old-successful-turn and one-line-stub arms, delete k turns from the
  same prefix on a frontier model, and log whether the deleted action is
  retried.
- **Candidates** (cited, not yet in the graph):
  - Li et al. 2025, AgentGit (arXiv 2511.00628), and Li et al. 2025,
    generator-assistant stepwise rollback (arXiv 2503.02519). Both
    rewrite failed histories at inference time, which is the harness-side
    version of the deletion arm.
  - Zhu et al. 2025, "Where LLM agents fail and how they can learn from
    failures" (AgentErrorBench, arXiv 2509.25370).
  - Liu et al. 2026, GDPO (arXiv 2601.05242), the decoupled-normalization
    method TFAS reuses.
