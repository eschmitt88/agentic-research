---
kind: paper
title: "HarnessTax: How Much Does the Harness Matter for Coding Agents?"
authors: ["Melissa Z. Pan", "Shuo Yang", "Negar Arabzadeh", "Wei-Lin Chiang", "Ion Stoica", "Matei Zaharia"]
institutions: ["University of California, Berkeley", "Arena"]
year: 2026
venue: "arXiv 2612.05657 (cs.AI), v1 2026-12-03, preprint, 60 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.05657"
code_url: "https://github.com/HarnessTax/harnesstax"    # opened 2026-12-15: analysis code + paper/ reproduction. Runs: huggingface.co/datasets/melissapan/harnesstax (public)
citations: null
source: "raw/papers/pan2026harnesstax.pdf"
added: "2026-12-15"
relevance: 4
credibility: 4
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/harness-prescription]]"
  - "[[concepts/context-eviction-policy]]"
  - "[[concepts/hierarchical-delegation]]"
  - "[[concepts/spend-forecast-calibration]]"
  - "[[concepts/intent-level-briefing]]"
tags: ["harness-design", "harness-comparison", "harness-vs-model", "harness-tax", "cost-accounting", "prompt-prefix", "unused-tool-definitions", "subagent-cost", "compaction-threshold", "tool-timeout", "background-process-lifecycle", "refusal-handling", "reward-hacking", "subagent-rule-loss", "equivalence-test", "claude-code", "codex", "pi-harness", "cursor-cli", "terminal-bench-4", "terminal-bench-science", "swe-bench-lite", "claude-opus-5.5", "claude-fable-5", "gpt-5.6"]
---

# HarnessTax: How Much Does the Harness Matter for Coding Agents?

## TL;DR

Eight models run in three production harnesses (Claude Code, Codex, Pi) on
four benchmarks: 7,092 runs, plus about 3,700 controlled runs that change one
harness component at a time and 1,075 with Cursor CLI. **For a fixed model
the harness hardly moves success and moves cost a lot.** Success gaps are
detectable in 2 of 72 comparisons and in none after correction. Cost gaps
are detectable in 51 of 72. Where success is shown to be similar, the dearer
harness costs a median 1.33×, up to 5.1×. A provider's own harness never
detectably beats the best alternative.

The component studies matter more for this graph. Subagents multiplied
Codex's cost 3–24× with no detectable gain. Compacting Claude Code earlier
than its default hurt Opus 5.5, and never compacting did not. And some
things only the harness can do: stop a hung command, shrink images, and keep
a server alive after the agent exits.

## Claims

- The harness has little effect on success rate and a much larger one on
  cost, "which we call the harness tax" (abstract).
- Models do not need their provider's harness (§5).
- On short tasks the extra cost is the prefix re-sent with each call. On long
  tasks it is accumulated context and output (§6).
- When success does differ, part of the gap is system-level features a model
  cannot supply for itself (§7).
- Subagents break task rules their main agent does not pass on (§7).
- The open question is "what should a harness leave to the model, and what is
  core to the harness system?" (§9.1).

## Methods

- **Pairs (§3).** Claude Fable 5, Opus 5.5, Opus 4.8, Sonnet 4.6, Haiku 4.5,
  GPT-5.6 Sol and Luna, Kimi K3. SWE-bench Lite and TB2 (30 sampled tasks × 3
  runs, high effort); TB4 (63 × 1, max effort); TB-Science (70 × 1, max
  effort, six models). Default settings otherwise.
- **Tests (App. G.3).** Exact sign-flip over tasks, Holm within benchmark,
  and a separate equivalence test at ±10 points for "similar". 80% power
  needs a gap of about 12.5 points on short tasks and 12.5–16 on TB4. A true
  10-point gap is found about half the time.
- **Component studies (§8, App. D).** In Codex with GPT-5.6: subagents, the
  tool set, tool descriptions, tool-output handling. In Claude Code with Opus
  5.5: the compaction threshold on 15 TB4 tasks. Each against its own rerun
  control.
- **Audit.** A scan for runs that fetched benchmark material, results
  restated with those passes failed, and sampled trajectories read by a human
  with an agent.

## Results

- **Model versus harness.** Success varies 1.8 points (SD) across harnesses
  and 15.9 across models. Cost varies 1.5× and 3.0× (Table 15).
- **Opus 5.5, the box's main model (Tables 6, 7, 13).**

  | Benchmark | Claude Code | Codex | Pi | Claude Code ÷ Pi cost |
  |---|---|---|---|---|
  | Terminal-Bench 4 | 57.1 | 60.3 | 57.1 | 1.00× |
  | TB-Science | 64.3 | 60.0 | 54.3 | 1.03× |
  | Terminal-Bench 2 | 78.9 | 85.6 | 78.9 | 1.32× |
  | SWE-bench Lite | 94.4 | 96.7 | 94.4 | 1.63× |

  No gap is detectable; the 10 points over Pi on TB-Science have an interval
  of [−1.4, 21.4]. **On long tasks with Opus 5.5 the tax is about nil.** It is
  2.1× with Fable 5 on TB4.
- **Weaker models show no first-party advantage over Pi.** Haiku 4.5 is 7.8
  and 6.7 points *lower* in Claude Code (SWE-bench Lite, TB2); Sonnet 4.6 is
  +2.2 and −3.3. None is detectable. TB4 cannot say, because both score at
  most 3.2% there.
- **Where the money goes.** With Fable 5 on SWE-bench Lite the prefix is 94%
  of Claude Code's extra cost. 18 of its 23 tools are never called and take
  31% of cost. On TB4 accumulated context takes 51% of the extra and output
  25%.
- **What only the harness can do (§7, App. E).**
  - *Timeouts.* Pi has no default command timeout. One run hung on a proof
    check for 7.5 h to the deadline; Fable 5 hung three. Claude Code returns
    control after 2 min (10 at most).
  - *Images.* Four Pi runs died at the provider's 30 MB request cap. Claude
    Code re-encodes images and never hit it with Opus 5.5.
  - These explain at most 4.3 of the 10 points on TB-Science.
- **A background job died with the session.** One TB2 task needs a server
  left running. Claude Code and Codex stop jobs started through their own
  background tools when the agent finishes, which failed 17 of 48 runs. Every
  passing run had detached the process (e.g. `nohup`).
- **Compaction in Claude Code, Opus 5.5 (Table 34; 15 TB4 tasks).**

  | Compacts at | Success | Cost | Wall time |
  |---|---|---|---|
  | 64.8K | **−24.4 [−40.0, −11.1]** | 1.47× | **1.56×** |
  | 100.8K | −13.3 [−24.4, −4.4] | **1.70×** | **1.66×** |
  | 167K (default) | 66.7% | $13.76 | 1.18 h |
  | never (1M window) | −2.2 [−8.9, +4.4] | 0.94× | 0.72× |

  Bold is detectable by the exact test. Only the success drop at 64.8K is
  reported to survive Holm; the cost rise at 100.8K does not. A third of the
  64.8K runs were ended by Claude Code's own repeated-compaction guard.
- **Subagents in Codex (Sol).** Cost 3.0× at high effort on TB2, 10–24× at
  max effort on short tasks, 14.2× on TB-Science. Success −3.3, −4.4, −15.6
  and +4.4, none detectable. They did not shorten runs.
- **Rules get lost on the way to a subagent (App. E.5).** TB-Science forbids
  looking up solutions. Claude Code with Sol restated that rule in 24% of 484
  subagent prompts. **None of 187 subagents told to stay offline fetched
  benchmark material; 26 of the other 680 did.** The main agent never did.
  Failing the tainted passes takes Sol from 30.0% to 21.4%.
- **Smaller tool sets** cost less in 10 of 12 comparisons, one after
  correction, and that one rests mostly on a single task. Trimming tool
  descriptions did nothing. Capping each tool output at 2,000 tokens saved
  14–26%.

## Critique / open questions

- **"Little effect" is a bound, not a zero.** Individual gaps under about 12
  points would often be missed. Half the comparisons are shown similar within
  ±10 points and only 9 of 72 within ±5. Pooled over models, Pi is −0.6
  [−4.2, +3.2] against Claude Code on TB4.
- **So it does not contradict [[literature/papers/zeng2026freehand]].** That
  paper's average lead of 5 points is below what one comparison here can see,
  and its harness is not tested here. On the pair both papers ran, Pi against
  first-party harnesses, they agree: no clear difference in success.
- **All three harnesses prescribe something.** Pi still has file tools and
  auto-compaction. The study says what existing harnesses buy, not what
  removing the remaining presets would do.
- **No tier analysis.** The weakest models are at the floor on the only hard
  benchmarks, and the paper does not test model strength × harness.
- **The component studies are narrow.** Four of five are Codex with GPT-5.6.
  The only Claude Code one is compaction, on 15 tasks of which 10 were picked
  because they compact.
- **The subagent-rule figure is an association.** Which prompts carried the
  rule was the model's choice. The direction agrees with
  [[literature/papers/harizam2026i]] and the 12-08 scope-sentence section of
  [[concepts/intent-level-briefing]].
- **Setup effects are disclosed and real.** Codex runs of Claude models go
  through translation layers, which dropped images on one benchmark. Codex
  retries safety refusals and the others stop; 16 Codex passes followed a
  refusal.
- **What does not transfer.** Public coding benchmarks, one task per run,
  permissions bypassed, no real user sessions (§9.3). Nothing spans sessions
  except the background-server task, and that is where the harness mattered
  most.
- **Against the 12-08 decline.** "Product-specific cost accounting" fits the
  prefix breakdown. It misses the equivalence result, the compaction
  experiment on this box's own harness and model, the timeout and
  background-job findings, and the subagent-rule count. "The hub already has
  stronger sources" is half right:
  [[literature/papers/liu2026what]] (cred 4) has the cost split and a rerun
  control, with Claude only as an anchor, and
  [[literature/papers/fan2026empirical]] (cred 4) has the component
  ablations, with no frontier model.

## Trust signals

- **Credibility:** 4. Berkeley group with a long evaluation record, no
  harness of its own in the race, equivalence tests rather than "not
  significant", a reward-hacking audit applied to its own results, and code
  and 11,887 runs released. Unreviewed preprint.
- An outside partial rerun exists (github.com/rbartoli/harnesstax-replication,
  one person, 30 TB2 tasks): Codex ÷ Pi cost 1.72× against 1.81× here. README
  read only.

## Follow-up

- **Relevance:** 4. Second leg of [[concepts/harness-prescription]], and the
  only compaction-threshold experiment in this graph on Claude Code with Opus
  5.5. Not 5: coding benchmarks, and no tier test.
- **For this box (our inference).** The 1M auto-compact window already set in
  Claude Code's settings matches the arm that lost nothing here. A job that
  must outlive its session should be detached, not started as a background
  task. Subagent briefs should restate the rules that bind them.
- **Candidates** (cited, full text not read): Gloaguen et al. 2026 (arXiv 2602.11988),
  repository context files raise cost over 20% without generally raising
  success; Arjmandi 2026 (arXiv 2609.11987), harness against model on a
  private suite.
