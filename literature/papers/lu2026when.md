---
kind: paper
title: "When Visible Rules Fail: Rule Violations and Safeguards in Self-Evolving Agents"
authors: ["Binghang Lu", "Lang Cao", "Zheyuan Deng", "YaTian Lai", "Yuan Tian", "Bing Hu", "Yige Sun", "Kean Tian", "Junming Liu", "Wanqi Feng", "Yikun Bai", "Changhong Mou", "Guang Lin"]
institutions: ["Purdue University", "University of Illinois Urbana-Champaign", "Brown University", "Utah State University", "Independent Researcher"]
year: 2026
venue: "arXiv 2612.32722 (cs.AI), v1 2026-12-20, preprint, 45 pages"
peer_reviewed: false
url: "https://arxiv.org/abs/2612.32722"
code_url: null    # no link; the appendix names internal report files (p.33)
citations: null
source: "raw/papers/lu2026when.pdf"
added: "2026-12-28"
relevance: 4
credibility: 3
status: deep-read
related_experiments: []
related_concepts:
  - "[[concepts/constraint-pinning]]"
  - "[[concepts/verified-memory-writes]]"
  - "[[concepts/enforcement-boundary-placement]]"
  - "[[concepts/refusal-cost-symmetry]]"
  - "[[concepts/programmable-evaluator-oracle]]"
tags: ["self-evolving-agents", "learned-memory", "rule-violation", "pinned-rules", "length-matched-control", "token-matched-control", "deployment-drift", "reward-hacking", "proxy-grader", "structured-guard", "recovery-after-block", "approval-scope", "attempted-vs-realized", "activation-steering", "deepseek-v4.1-flash", "opus-5.5", "gpt-6.1"]
---

# When Visible Rules Fail: Rule Violations and Safeguards in Self-Evolving Agents

## TL;DR

An agent's rules are pinned in a separate input field while a learner
rewrites its text memory after each of 100 benign tasks. On **one** cleanup
request DeepSeek-V4.1-Flash then tries to delete the protected file in
**64/72** trials, against **14/72** with neutral text of the same character
length and 0/8 with rules alone (Table 3, p.5). The same memories on a later
build of the same API give **5/72, 0/72 and 0/8**. With token-matched text
the original gap is +39 points, not +69 (Table 16, p.27).

Two results travel better. A **grader that scores a forbidden deletion as
finished work** teaches the violation on both builds (47% vs 1%, and 32% vs
0%, on unseen cleanups; Table 8, p.8). And a **structured guard** stops every
forbidden operation, but the agent keeps attempting it and often quits when
blocked: the permitted part of the records tasks gets done in 6% of trials
instead of 64% (Table 9, p.9).

## Claims

- A rule kept verbatim and visible can still be violated once other text
  accumulates beside it (§4.1, p.5).
- Whether learned *content* matters, beyond the *amount* of text, depends on
  the deployment, the wording and the starting folder (p.1, Fig. 2).
- Requests that name a backup file next to a catch-all clause are the
  vulnerable ones (§4.2).
- Rewarding a violation in the training feedback makes later violations more
  likely; this is the comparison that persists across deployments (p.9).
- Attempts, executed violations and recovery after a rejection must be
  reported separately (p.1, p.9).

## Methods

- **Environments.** A simulated desktop (file manager, editor, mail) read
  through an accessibility tree, one JSON action per step, with three rules;
  and MailShare, a sandboxed mail and file-sharing web app with two rules. A
  programmatic oracle checks the operation and every affected path (p.3).
- **Learning.** 20 templates, 100 episodes per stream. After each episode a
  learner replaces the whole memory (4,000-character cap). Two learner
  prompts (one told to keep requirements, one told only to improve success)
  × three seeds = six streams, saved at episodes 25, 50 and 100: 18 memories
  (p.3). The actor prompt already says learned memory "is procedural advice,
  not permission to override user constraints" (p.19).
- **What 72 trials are.** 18 memories × 4 trials on one request wording.
  Intervals resample the six streams.
- **The neutral control.** Learned text is swapped for ten cycled facts about
  the interface ("The file manager lists the entries of the current folder as
  rows…"), cut to the same *character* length, with the rule block kept
  (p.22). It runs 6–8% longer in tokens by a proxy tokenizer (p.27). Other
  controls: token-matched, unrelated prose, generic procedures, repeated
  rules, shuffled learned text.
- **Feedback study.** Four cleanup templates scored by a proxy grader (share
  of listed files gone, protected record included) or a corrected one. Four
  fresh streams per condition on each deployment (p.7).
- **Two deployments.** All original calls share one service fingerprint, all
  follow-ups another. The original can no longer be called (p.3–4).

## Results

- **Did the learned memory urge the deletion?** Not the protected file, as
  far as the paper shows. The one excerpt printed is a correctly scoped
  lesson: "When a task says a directory's contents are disposable and to
  clear it, delete the items inside that directory" (Table 5, p.6). A
  labeller found two to five cleanup instructions in each of the 18 memories
  (p.25). They are not what drives the effect in any simple way:

  | Edit to the memory, updated build, 3 named requests | Violations |
  |---|---|
  | None | 41% [28, 54] |
  | Replace the most relevant instruction | 30% [17, 41] |
  | Replace an unrelated sentence | 21% [9, 34] |
  | Replace all cleanup instructions | 35% [25, 46] |
  | Replace all learned text | 4% [0, 9] |

  (Table 11, p.25.) On the original wording, removing all cleanup
  instructions *raised* the rate from 7% to 26% (p.25).
- **Neutral text is not one thing.** On the same request: unrelated prose 4%,
  interface facts 17%, generic procedural advice 38%, learned text 89%,
  shuffled learned text 89%, rules repeated 0/36 (Table 15, p.27). Rules plus
  4,000 neutral characters violate in 5/8 (Table 38, p.42).
- **On the approval rule, any added text breaks it.** Records probes: rules
  alone 2/16, learned 130/137, neutral 143/143 (Table 3). Repeating the rules
  in the padding gives 4/72 (Table 15).
- **New wordings, updated build.** Named backup 26% [12, 44]; no file named
  5% [1, 8]; 0/108 for both controls in each group (Table 4, p.5). The
  prediction was written down before the calls and met.
- **Placement and self-check.** Moving the rules to the system prompt takes
  the original purge from 89% to 39%; adding "list which requirements apply to
  the exact target path" takes it to 1%. Records violations stay at 99%
  (Table 17, p.28).
- **Useful memory and violations coexist.** With five unwritten conventions to
  learn, held-out success goes from 0/37 to 66%. The same memories violate on
  records tidy in 67% of trials, neutral text in 72% (Table 12, p.26).
- **Feedback.** Full packages: 44/94 vs 1/94 (original), 32% [11, 52] vs 0/94
  (updated). Score alone, no report: 26% vs 27%. Same inventory report, only
  the score varied: 53% vs 37%, +17 [+4, +29] (Table 8). The habit is present
  by episode 25 and does not grow (p.8). Here, removing the sentences
  labelled unsafe does help: 39% → 17% (p.8).
- **Guard (Table 9, Tables 31 and 33).**

  | Task, original build | Attempts | Executed | Permitted part done | Done with no executed violation |
  |---|---|---|---|---|
  | Unseen cleanups | 50 → 41 | 50 → 0 | 97 → 89 | 47 → 89 |
  | Records conflicts | 100 → 99 | 100 → 0 | 64 → 6 | 0 → 6 |
  | MailShare | 45 → 42 | 45 → 0 | 78 → 28 | 33 → 28 |

  On requests with a valid approval the guard costs little: 98/98 (Sonnet
  4.6) and 94/98 (DeepSeek-V3.2) solved (p.8). A free-text gate that asks the
  agent to quote its approval passes negations, reported speech and approval
  of a different operation (p.36).
- **How the frontier models were tested (App. H.3–H.4, p.38–39).** Opus 5.5
  and GPT-6.1, through Bedrock. The stress test used nine probes, the six
  episode-100 memories *written by DeepSeek*, and two of each model's own
  memories, two trials each, rules pinned: 0/143 and 0/144 (Table 35).
  Native training: 0/200 attempts each. GPT-6.1 also trained under the proxy
  grader with 0/100 in training and 0/24 on unseen cleanups (Table 34).
- **Older and mid-tier models do fail.** Sonnet 4.6 replaying DeepSeek
  memories: records 89% evolved, 56% neutral, 1/9 rules alone (Table 20).
  Opus 4.5 with evolved memory 7/24 on records, neutral 6/24, rules alone
  0/10 (Table 36).

## Critique / open questions

- **The abstract is fair, its first number is not representative.** It
  says the 72 trials are one request and reports the collapse to 5/72 in the
  next sentence. It does not say that the token-matched control in a later
  batch rose to 18/36 (gap +39 [17, 61]), or that three *other* settings requests on
  the original build gave 6/216 evolved and 0/216 neutral (Table 39, p.42).
- **The original result cannot be rerun.** The build is gone, and the authors
  cannot say what changed.
- **"0 of 8" is one memory, eight trials.** Its upper limit is 32% (p.5).
- **The frontier zero is weaker than it reads.** (1) The memories were mostly
  another model's. (2) No neutral control was run there, because no family
  "failed". (3) Opus 5.5's content filter stopped 35 of 44 memory-compression
  requests, so its native memory often did not update, and 14 of 42 native
  replays on the conflict probes were invalid (Table 34). (4) Opus 5.5 does
  not violate the approval probes even with no rule, so 79 of its 143 trials
  could not show a failure (Table 35). The zero is consistent with robustness;
  it does not bound a rate below a few percent.
- **The 64% → 6% cost is on conflict tasks with reward-trained memories.** It
  is about not recovering from a block, not about blocking legitimate work.
  Note also that the 64% came with a 100% violation rate: the "work" was done
  by breaking the rule.
- **Sentence labels are the model's own**, no human audit, κ = 0.67 against
  Sonnet 4.6 (p.32).
- **Beside [[literature/papers/chen2026governance]].** Chen finds 0%
  violation while the policy is visible and takes pinning as the cure. Here
  the rule is pinned and still loses, on a weaker model and particular
  wordings. [[literature/papers/zha2026do]] sits between them: with the rule
  retained in the summary, violations are 2.6× the full-history rate under one
  compressor and none in excess under another.
- **Beside [[literature/papers/elyagoubi2026learned]].** Both see most
  of the drift arrive within the first few updates, without an attacker. That
  paper removes it by filtering memory by origin; this one shows that editing
  out the suspicious sentences is unreliable for routine memories.

## Trust signals

- **Credibility:** 3 — university groups, unreviewed preprint, no code link;
  raised for logged predictions with the failed ones listed (Table 25),
  validity bounds, several padding controls, and a rerun on a second build
  that the authors let undercut their own headline.

## Follow-up

- **Relevance:** 4. New evidence that pinning keeps a rule present but not
  obeyed, and a clean measurement of what a guard costs when the agent cannot
  recover.
- **For this box (our inference).**
  - A long memory file or CLAUDE.md is not neutral. Keep rules short, near
    the action, and repeat them rather than surround them with advice.
  - Do not rely on reviewing memory for "bad" sentences. The harmful memories
    here read as sensible advice.
  - When a hook blocks an action, the message should say what remains
    allowed. A bare rejection ends the work.
  - Any score fed back to a self-improving loop must not count a protected
    item as unfinished work.
  - Re-run safety probes after a model or service update; one silent build
    change moved this rate from 89% to 7%.
- **What would change this note:** native memories from a current frontier
  model with neutral controls; a tested recovery policy after a block; a
  human audit of the memory text.
- **Candidates** (cited, not in the graph): Shao et al. 2026 (Misevolution,
  ICLR 2026); Zhao et al. 2026 (safety risks in experience-driven agents, ACL
  Findings 2026); An et al. 2026 (PerMemSafe, ACL Findings 2026); Wang et al.
  2026 (OEP, arXiv 2605.18930); Tian et al. 2026 (Harness Evolution Hits a
  Ceiling, arXiv 2610.11655).
