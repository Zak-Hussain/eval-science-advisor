# Establishing Best Practices for Building Rigorous Agentic Benchmarks (Zhu et al., 2025)

**What kind of evidence:** Methods/position paper that proposes a checklist (ABC). It is backed by an audit of 10 agentic benchmarks, with targeted exploit experiments and one case study (CVE-Bench).

**Key claims:**
- Agentic evaluation is rigorous only if two conditions hold. Task validity: success is possible iff the agent has the target capability. Outcome validity: a positive grade iff the task actually succeeded.
- Of 10 audited benchmarks, 7 had task-validity flaws, 7 had outcome-validity flaws, and all 10 had reporting gaps.
- In τ-bench, a do-nothing agent passes 38% of airline tasks, because impossible tasks are graded as "state unchanged." An agent that dumps the whole database passes 40%.
- An agent can score 100% on SWE-Lancer by overwriting tests stored in a zip archive it can access.
- KernelBench's fuzzing varies only tensor values, which inflates kernel correctness by about 31%.
- Website drift broke 13 of 46 OSWorld Chrome tasks, underestimating a top agent by 28 points. Applying ABC to CVE-Bench cut overestimation by 33%; a naive SLEEP-in-log check alone inflated results by 32.5%.

**What the advisor should take from it:**

*validity:*
- Audit both links separately: capability→task success, and task success→grade.
- Run trivial baselines (do-nothing, answer-spamming) and an oracle solver. Treat a high trivial score, or an "always passes" target, as evidence of a shortcut or bug.
- Isolate the agent from ground truth and tests, and clear state between tasks. KernelBench leaked reference results through GPU memory.
- Freeze environments rather than depending on live websites, and report the intended construct and the evaluation subject (model or agent framework).

*scoring:*
- Match the safeguards to the grader type:
  - String matching: handle equivalent phrasings and negation, and resist answer-listing.
  - Unit tests: verify them by hand and measure coverage.
  - Fuzzing: cover edge cases, shapes and memory layouts, and use inputs the output is sensitive to (random negatives reveal nothing about ReLU).
  - State matching: accept all valid end states, check that irrelevant state is unchanged, and use non-trivial targets.
- Validate any LLM judge's accuracy against humans, and check its robustness. In WebArena, a judge accepted 45+8 minutes as matching a 63-minute answer, and accepted empty replies on "N/A" tasks.

*reliability:*
- Remove non-determinism (flaky tests, hard-coded timeouts) from end-to-end graders.
- Quantify ground-truth noise and report confidence intervals. In a worked BIRD example, an 11.65% gold-label error rate was propagated into intervals, which widened rank ranges substantially (e.g., rank 1 becomes possible ranks 1–13).

**Caveats:**
- Each checklist item was scored 0/1 by the authors, with no reported inter-rater agreement. The appendix reports contain inconsistencies, such as differing SWE-bench false-positive figures (5.2% vs 5.3%).
- The corpus is 17 benchmarks used by major providers between January 2024 and March 2025, so the checklist may be incomplete. Findings reflect benchmark versions at the time of writing.
- My inference: in the BIRD confidence-interval table, several top-model accuracies fall outside their own intervals. This suggests the correction formula should be applied cautiously.

**Category changes:** none