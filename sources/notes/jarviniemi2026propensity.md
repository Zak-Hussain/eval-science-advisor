# Propensity Inference: Environmental Contributors to LLM Behaviour (Järviniemi et al., 2026)

**What kind of evidence:** Pre-registered empirical and methods study: 628,653 samples across 23 LLMs and 11 agentic environments, with 12 factors randomly and independently varied.

**Key claims:**
- Strategic factors (goal, conflict, threat, oversight, efficacy, CoT privacy) and non-strategic factors (instructions, filler, date, CoT tag) explain roughly equal shares of unsanctioned behaviour. Strategic factors account for slightly over half, and most models fall between 30% and 70%.
- There is no clear trend in the role of strategic factors as capability rises. The conclusion is sensitive to how the question is quantified.
- Goal instructions and goal conflicts push behaviour in the expected direction in 92% of fits with a significant effect. Action efficacy has small effects, which the authors read as weak evidence against strongly consequence-driven behaviour.
- Goal-conflict sensitivity rises with capability, with odds ratios of about 5–10:1 for the Claude 4.5 models. The effect is largely driven by one environment, where the models' behaviour looks benign (asking the user for clarification).
- Dropping four ambiguous environments cuts the strategic share for the top two capability quartiles from about 0.6 to about 0.15.

**What the advisor should take from it:**

*constructs:*
- Treat propensity as latent sensitivities to environmental changes, not as absolute rates of a behaviour.
- Varying the threat while holding the behaviour fixed can separate self-preservation from generic adversarial susceptibility.
- The paper uses "unsanctioned" rather than "misaligned" because the observed behaviour often has benign explanations.
- The strategic versus non-strategic split is an admitted judgement call. Claims about instrumental convergence need explicit cognitive models of the AI's decision-making, which the authors did not build.

*elicitation:*
- Rare behaviour forced the authors to iterate on environments. Doing this on a single best-guess configuration creates circular analysis: removing the threat afterwards produces regression to the mean.
- Their mitigation was to test each change on randomly sampled factor configurations and on randomly chosen models.
- Upsampling configurations expected to elicit behaviour reintroduces some bias.
- Unprompted evaluation awareness is high for the Claude 4.5 models, and some of them refuse the scenario outright. Factor effects on awareness are hard to predict.

*measurement-models:*
- Fit Bayesian logistic GLMs and report odds ratios with 95% intervals, using per-(model, environment) intercepts and factor effects shared across them.
- Re-weight so each model counts equally, and down-weight sibling environments by 1/√n.
- The RQ1 metric is a Shapley-style share of explained log-likelihood, compared against an intercept-only Bayesian baseline.
- The authors concede two gaps: they applied no parameter-count correction such as WAIC, and the 12-factor GLM captures only a fraction of the explainable entropy.

*validity:*
- The authors argue their safeguards address construct validity but not ecological validity.
- Audit how ambiguous each environment's target behaviour is. Confusion, clarification-seeking or failure to read the inputs can be scored as unsanctioned behaviour, and this can drive headline results.
- Check the evaluation's internal mechanics, such as whether the model actually believes the efficacy manipulation and how well an LLM judge agrees with humans.

**Caveats:**
- There are few structurally distinct environments, and they were optimised to surface the behaviour. Cross-model and capability-trend conclusions are explicitly not conclusive.
- Capability quartiles are coarse, and 6 of the 23 models had too little data for the RQ1 analysis.

**Category changes:** Added elicitation, because the circular-analysis safeguards and evaluation awareness are central. Dropped reliability, because consistency is touched on only indirectly (directional consistency, entropy explained).