# Validating LLM-as-a-Judge Systems under Rating Indeterminacy (Guerdan et al., 2025)

**What kind of evidence:** Methods paper. It has a formal framework with identifiability and rank-consistency theorems, plus semi-synthetic experiments on real data (11 tasks, 9 commercial LLM judges) and fully synthetic simulations.

**Key claims:**
- When rating instructions allow several reasonable interpretations, forced-choice ratings lose information. The response-set distribution (all options a rater finds plausible) is identifiable from forced-choice data only if the task is "fully specified", for example by having an explicit Maybe or Tie option.
- Forced-choice agreement metrics rank judges the same way as response-set metrics only under a strong monotonicity condition that seldom holds.
- Judges differ widely in how they resolve indeterminacy under forced choice. On SummEval Relevance, estimated sensitivity ranged from 0.12 to 0.54 across judges.
- Selecting judges by forced-choice agreement can be badly suboptimal. On Civil Comments toxicity, the top judge by forced choice (Claude Sonnet 3.5) had 31% worse decision consistency than the true best (o3-Mini), which forced choice ranked 4th.
- Continuous multi-label MSE against response-set ratings selects the best judges once human sensitivity β ≥ ~0.2. Estimating the translation matrix from a small paired sub-corpus performs almost as well as oracle knowledge.

**What the advisor should take from it:**

*validity:*
- High judge–human agreement on forced-choice gold labels does not show that a judge will match human decisions downstream when items are indeterminate. Validate against the downstream use, such as filtering decisions or prevalence/attack-success estimates.
- Leave it to the downstream user to decide how indeterminate items are resolved (via a threshold τ). Sweep τ, because the choice is a policy decision.

*scoring:*
- Where possible, fully specify the rating task with Maybe/Tie options that have clear definitions.
- Otherwise, elicit "select all that could reasonably apply" ratings from both humans and judges, and score agreement with a continuous multi-label metric such as MSE.
- If only forced-choice labels exist, collect a small paired forced-choice/response-set sample to estimate the translation matrix. Failing that, run a sensitivity analysis over β.
- Categorical metrics (Hit Rate, Cohen's κ, Krippendorff's α) perform worst. Among forced-choice metrics, distributional ones do better.

*reliability:*
- Rater disagreement is not all noise. Intra-rater indeterminacy differs from error, and majority-vote or soft labels both hide it.
- In synthetic tests, ranking judges with MSE or JSD stayed stable under simulated rater error, while Hit Rate did not. Forced-choice selection effects mattered more than rater error.
- Fully specified tasks needed fewer ratings per item. In synthetic tests, 1 rating per item matched 3 ratings on an underspecified task.

**Caveats:**
- Human response-set ratings were never collected. They were simulated from forced-choice labels by varying β, with β held fixed across items within a task. The rating model also assumes raters are homogeneous.
- The framework covers only discrete-option scales.
- The paper is internally inconsistent in places:
  - The main text recommends KL(h,j), but the Figure 10 caption says KL(j,h) is the robust direction.
  - The auxiliary sample size is given as 100 in the main text and 200 in the appendix.
- Treat the metric-direction advice cautiously.

**Category changes:** none