# Measuring What AI Systems Might Do: Towards A Measurement Science in AI (Voudouris et al., 2026)

**What kind of evidence:** Position/theory paper drawing on philosophy of dispositions, measurement theory and psychometrics. It includes a toy illustration but no new empirical data.

**Key claims:**
- Capabilities and propensities are dispositions: stable properties defined by what a system would do across contexts, not by observed performance.
- Capabilities vary with task-demand features of context; propensities vary with incentive features. Both are expressed as p(v | π, θ), where π is the context and θ is the system.
- Benchmarks and red-teaming fail as measurement for four reasons: they do not specify what they measure, whom they measure, whether they are valid, or how they extend beyond human competence and safe testing.
- The paper cites a review of 445 LLM benchmarks. Nearly half target phenomena with contested or undefined definitions, over a quarter use convenience sampling, and fewer than one in six use statistical tests.
- Data-driven IRT is circular: difficulty and ability come only from response covariance. Its estimates are population-dependent, and it cannot say what makes an item hard. Theory-grounded models, such as the Linear Logistic Test Model, are noted as exceptions.

**What the advisor should take from it:**

*constructs:*
- State the target as a disposition. Hypothesise which contextual features causally drive it, separating task demands from incentives.
- Define the subject explicitly, because each of these has different dispositions:
  - the base model
  - the deployed model with system prompt and filters
  - the model with tools
  - the full product stack

*validity:*
- An eval needs a defensible link between the items and the disposition. Flag confounds that move scores without reflecting the target: prompt phrasing, response format, instruction-following, output parsing and contamination.

*elicitation:*
- Treat red-team results as anecdotes from a small, human-chosen region of context. They cannot separate behaviour under contrived provocation from robust tendencies.
- For propensities, systematically vary incentive cues within ethical limits, for example:
  - moral justification of the request
  - user urgency or vulnerability
  - oversight signals

*measurement-models:*
- Operationalise contextual features a priori and independently of system performance. Place items on these scales before testing. Then fit response functions, from binomial regression to Bayesian hierarchical models.
- Report the response curve or surface, or an indicator derived from it (e.g. the maximum step count with high success), rather than mean accuracy.
- Prefer models whose difficulty is tied to item features over purely data-driven IRT.

*generalization:*
- Using independently defined π allows extrapolation from benign tasks to prohibited ones, and beyond the human frontier, much as tensile strength is estimated without causing failure. The hard part is defining a π that benign and dangerous tasks share.
- Propensity curves may be non-monotonic, since too much honesty can also be unsafe. Do not assume the sigmoidal shape typical of capabilities.

**Caveats:**
- The paper gives no empirical validation. The arithmetic and honesty examples are illustrations only, and the 62.5% MATH score is hypothetical.
- The authors acknowledge that no mature theory yet says which contextual features matter. Initial hypotheses will be partial or wrong.
- The extrapolation claims are asserted, not demonstrated. My own inference is that their reliability depends entirely on whether the hypothesised π holds outside the tested range.

**Category changes:** Added validity, because the paper argues construct validity directly and cites benchmark-validity evidence and confounds such as contamination.