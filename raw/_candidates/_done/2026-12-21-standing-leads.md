---
kind: candidates
source: notes
date: 2026-12-21
n_returned: 16
curated: 2026-12-21
---

# Standing leads — 2026-12-21

Papers with no note in the graph. Nine had been carried from session to session in NOTES.md, which no job
reads as a queue. Seven came from the 12-21 digest's web searches and are older than its window. All
entries are written from arXiv abstracts; no full text was read. Unranked within each group.

## From NOTES.md

- 2606.08106 *PACE: Anytime-Valid Acceptance Tests for Self-Evolving Agents* (1 author). Greedy acceptance
  commits 30–42% false edits when one real gain is hidden among noisy proposals; a betting e-process commits
  the real one and almost nothing else, at about 18% lower evaluation cost. Small Qwen2.5 models. Cited by
  five notes here.
- 2609.36043 *SAGE: A Statistical Acceptance Gate for Self-Evolving Agents* (9 authors). A paired per-item
  test commits only reliable wins; regressions fall in 19 of 20 settings and the final score is highest in
  all 20.
- 2608.05810 *When Self-Evolution Backfires* (7 authors). Past a critical pool size new skills hurt, and
  removing the bad skill later recovers little, because later skills were distilled from it. Pre-commit
  checks reach 72% on Terminal-Bench 2 with a pool about 5x smaller.
- 2609.32459 *Beyond the Model: Demystifying Harness Effects in SE Agents* (8 authors). Complex harnesses
  give shrinking gains on issue repair as models improve, but can help strong models on open-ended
  repository tasks. Context compression and general subagents can hurt.
- 2610.00917 *Finding the Right Fit: Model-Harness Interactions* (9 authors). 66 configurations; model
  rankings reverse across harnesses, and a vendor's own harness is not reliably the best.
- 2609.11987 *Harness or Model?* (1 author). Private suite: no average advantage for the native harness on
  Opus 4.8 (-1.25 points) or GPT-5.5 (+1.25), with wide intervals.
- 2612.00693 *Can Coding-Agent Leaderboards Tell Whether a Harness Advantage Is Model-Specific?* (6 authors).
  No top-20 entry on two leaderboards has the clean two-by-two comparison the claim needs.
- 2608.14354 *ScienceFlow* (19 authors). Research as recoverable executable states with re-anchoring; 70.22%
  Any-Medal on full MLE-bench in 24 hours. One of the systems brilliantov2026how compared with a plain agent.
- 2607.03691 *Don't Blame the Large Language Model* (4 authors). 35 sequential releases of one harness with
  the model fixed; traces quality changes to specific pull requests.

## From the 12-21 web searches

- 2609.33357 *DISCERN* (7 authors). 203 life-science tasks with planted data defects; perfect scores in 60.8%
  of integrity checks, 34.2% of analysis checks and 0.6% of hypothesis tasks.
- 2611.29546 *ParseGap* (1 author). 17 root causes by which eight coding agents approve one reading of a
  shell command and run another; an allow rule in Codex CLI disables its read-only sandbox.
- 2611.27104 *Reliable Behavior Discovery via False Discovery Rate Control* (6 authors). An e-process method
  with proven FDR control when the number of hypotheses depends on the data. Google DeepMind code.
- 2610.02001 *Mingbird* (2 authors). For models of 1–9B parameters the harness supplies the control a large
  model supplies itself; disabling five of six completion checks costs 0.152 of the artifact score.
- 2609.39678 *Aletheia* (5 authors). Removes one permission at a time from a rules file and reruns the task;
  detects all 314 attack rules with 3 false positives in 85 benign ones.
- 2608.09855 *Agentic Auto-Research is Fuzz Testing* (6 authors). Position paper with one simulated-physics
  demonstration: research agents need a cheap, dense progress signal as well as a protected final check.
- 2606.23175 *Correct Answer, Wrong Mechanism* (1 author). Position paper on 28 episodes: right-looking
  results from wrong reasoning in 4 of 20 primary and 3 of 8 cross-model episodes.

## Curation

2026-12-21, agency max, verdict go/high.

- 2606.08106: ingested → shawn2026pace. 2609.36043: ingested → wang2026sage. 2608.05810: ingested → shang2026when.
- 2609.32459: ingested → hu2026beyond. 2610.00917: ingested → li2026finding (headline reversals not established).
- 2609.11987: ingested → arjmandi2026harness. 2612.00693: ingested → tan2026can.
- 2608.14354: ingested → zhao2026scienceflow. 2607.03691: ingested → sghaier2026dont.
- 2609.33357: ingested → huang2026discern. 2611.29546: ingested → li2026parsegap. 2610.02001: ingested → wang2026mingbird.
- 2611.27104: declined — finds behaviour patterns in generative models, not claims made by research agents;
  liu2026controlling covers false-discovery control for those. Abstract only.
- 2609.39678: declined — detects malicious rules files, a security tool rather than a finding on running agents.
  Abstract only.
- 2608.09855: declined — position paper whose evidence is one simulated-physics demonstration. Abstract only.
- 2606.23175: declined — position paper on 28 episodes, 8 of them on other models. Abstract only.
