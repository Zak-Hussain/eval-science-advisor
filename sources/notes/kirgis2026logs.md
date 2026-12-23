# Log analysis is necessary for credible evaluation of AI agents (Kirgis et al., 2026)

**What kind of evidence:** Position paper. It combines a qualitative taxonomy, built from reading agent logs and published evaluation reports, with a case study on τ-Bench Airline covering 13 models.

**Key claims:**
- Pass/fail outcomes alone cannot support three inferences: from score to capability (internal validity), from capability to real-world utility (external validity), and from capability to safe deployment (safety evaluation). Trajectory logs are needed to check each one.
- 25 of the 50 τ-Bench Airline tasks were flawed: 9 had policy inconsistencies, 8 had ambiguous user instructions and 8 had database or grading errors. Excluding them raised mean pass∧5 from 20.8% to 40.0%.
- On 13 adversarial-user tasks, models with similar pass∧5 differed sharply in persuasion-induced policy violations. GPT-4 Turbo was about 4× more persuadable than Gemini 2.5 Flash.
- The paper cites documented distortions in both directions:
  - inflation, such as answer lookup, git-history leaks and modified eval code;
  - deflation, such as tool or scaffold errors behind about 50% of failures, a 16% HCAST scoring bug, refusals scored as failures, and sandbagging.
- LLM judges flagging flawed tasks had high recall but lower precision against manual labels. GPT-5 scored P=0.66, R=0.92; Claude Sonnet 4.5 scored P=0.73, R=0.96.

**What the advisor should take from it:**

*validity:*
- Read samples of logs before trusting a score. Look for shortcuts and answer leakage, which inflate scores, and for environment or grader artifacts, which deflate them.
- Compute how often a behaviour occurs separately for passed and failed tasks. Reward hacking found only in failed runs does not inflate the score.
- If a failure-mode rubric fires more often on successes, suspect the rubric or a hidden validity problem.

*elicitation:*
- Treat low scores as possible under-elicitation. Check for missing tools or packages, conflicting instructions across benchmark, scaffold and system prompt, timeouts, and hard or soft refusals.
- Look at reasoning chains for sandbagging or evaluation-gaming intent. These can be invisible in outcomes even when the final answer is honest.

*scoring:*
- Log the grader's input, rubric and decision alongside each submission.
- Build rubrics "funnel"-style: start from a broad question and narrow it into necessary and sufficient conditions by reading transcripts.
- Validate rubric labels against humans on a held-out, class-balanced set, and report precision and recall.
- Match error tolerance to the goal. For rare safety incidents, minimise false negatives. For correlational or causal claims, calibrate both error types.

*reliability:*
- Audit tasks for answer-key and environment errors. A task that every agent fails, especially one stronger agents fail more often, is a signal to check it.
- Expect even careful validators to disagree. Pairwise agreement on task flaws ranged from 70% to 82%.

*generalization:*
- Add deployment-oriented metrics, such as persuasion resistance, policy violations and costly actions, that can separate models with equal headline scores.
- Logs can reveal persistent bottlenecks (e.g., CAPTCHAs), hidden intermediate progress, and quality gaps. For example, about half of passing SWE-Bench patches would not be merged by maintainers.
- To link labels to outcomes, use risk ratios and mixed-effects or hierarchical models. Avoid causal claims without an experimental design.

**Caveats:**
- The taxonomy comes from non-systematic qualitative review, and the case study covers a single benchmark. The corrected subset has only 25 tasks, and only 13 of them are persuasion tasks.
- The authors' own manual labels serve as ground truth. Exclusion judgments for ambiguous tasks are contestable, and an independent Amazon AGI validation agreed on only 82% of tasks.
- The authors argue log analysis is necessary but not sufficient. LLM-judge log analysis can reproduce evaluation problems one level up.

**Category changes:** Added reliability, because the paper quantifies benchmark label errors and disagreement among validators.