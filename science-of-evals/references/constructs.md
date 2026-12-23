<!-- Built by pipeline/distill.py from sources/notes/. Edit the notes, not this file. -->
# constructs

## Position: Evaluating Generative AI Systems Is a Social Science Measurement Challenge (Wallach et al., 2025)

- Write down the systematized concept before building items. It should state the constituent concepts, the observable phenomena, and how they relate to the concept, including whether those relations are definitional or causal.
- Involve affected stakeholders in systematization, and publish the systematized concept alongside the results so that apples-to-oranges comparisons are visible.
- Choose the operational target to fit the claim. In the memorization example, regurgitation suits claims about typical use and extraction suits claims about adversarial use.

## Measuring What AI Systems Might Do: Towards A Measurement Science in AI (Voudouris et al., 2026)

- State the target as a disposition. Hypothesise which contextual features causally drive it, separating task demands from incentives.
- Define the subject explicitly, because each of these has different dispositions:
  - the base model
  - the deployed model with system prompt and filters
  - the model with tools
  - the full product stack

## What Is It for a Machine Learning Model to Have a Capability? (Harding & Sharadin, 2024)

- Keep three things apart: competence (whether the model has the capability), performance (whether it shows it under particular conditions), and propensity (how often it tries). Report propensity separately when deployment behaviour matters.
- Separate generic abilities from deployment-specific ones. A perfect content filter masks the ability without removing it, and a contaminated model may have the ability only in deployments where every query is already seen.
- Define what a query is separately from what a prompt is. A prompting strategy maps queries to model inputs.

## AI and the Everything in the Whole Wide World Benchmark (Raji et al., 2021)

- Define the construct for a concrete, scoped and contextualised task. Avoid vague capability labels; "general language understanding" is not a measurable target as stated.
- Choose subtasks systematically, from a theory of the capability or a map of the problem space, rather than by convenience.
- Keep distinct abilities separate rather than bundling them under one score, such as linguistic competence versus world knowledge.

## Propensity Inference: Environmental Contributors to LLM Behaviour (Järviniemi et al., 2026)

- Treat propensity as latent sensitivities to environmental changes, not as absolute rates of a behaviour.
- Varying the threat while holding the behaviour fixed can separate self-preservation from generic adversarial susceptibility.
- The paper uses "unsanctioned" rather than "misaligned" because the observed behaviour often has benign explanations.
- The strategic versus non-strategic split is an admitted judgement call. Claims about instrumental convergence need explicit cognitive models of the AI's decision-making, which the authors did not build.

## Measurement to Meaning: A Validity-Centered Framework for AI Evaluation (Salaudeen et al., 2025)

- Separate criteria (directly observable, such as accuracy on textbook linear algebra) from constructs (such as reasoning).
- Construct claims need three kinds of support:
  - structural evidence, for example factor analysis;
  - convergence with other measures of the same construct;
  - discrimination from distinct constructs, such as memorisation versus reasoning.
- When the measurement and the target sit under different constructs, for example GPQA's scientific reasoning versus medical diagnosis, the links between those constructs must themselves be justified.

## Measuring what Matters: Construct Validity in Large Language Model Benchmarks (Bean et al., 2025)

- Write a precise, operational definition and state its scope, including what is excluded.
- For contested concepts, a negative definition can set boundaries. The paper's example is that repeating memorised answers is not reasoning.
- If the construct has sub-components, measure and report them separately.

## Building strong safety evaluations (Anthropic, 2026)

- Write down the construct before collecting data. Define "appropriate" per risk area with domain experts.
- Pair harmful prompts (scored by harmless response rate) with benign same-domain prompts (scored by refusal rate) so that over-refusal is visible.

## Machine Psychology (Hagendorff et al., 2024)

- Frame each item as a test of a named construct (e.g. theory of mind, compositionality), not as an accuracy target.
- Apply the performance–competence distinction: failure on a task does not prove the construct is absent.
- Treat persona or self-report results as measures of steerability under a given prompt, not as fixed traits.

## Stress-Testing Capability Elicitation With Password-Locked Models (Greenblatt et al., 2024)

- The paper distinguishes a model *exhibiting* a capability from *possessing* it. A model possesses a capability if some "reasonable" prompt elicits it, meaning one that does not itself supply the capability. A capability is *hidden* when the evaluating party does not know such a prompt.

## Apparent Psychological Profiles of Large Language Models are Largely a Measurement Artifact (Meyer et al., 2026)

- Human instruments presuppose embodiment and volition, for example items about liking parties. They may simply lack validity for LLMs.
- The authors leave open whether LLMs have stable dispositions at all. They point to LLM-specific designs that use large stimulus sets with response artifacts modelled explicitly.

## Revealing the structure of language model capabilities (Burnell et al., 2023)

- LLM capability is not monolithic. Report ability profiles, not one aggregate score.
- Task format labels such as QA or summarization do not reveal which ability a task measures. Check empirical loadings before naming the construct a task targets.
- Language modelling (bits-per-byte) dissociates from comprehension and reasoning. Interventions such as instruction tuning can raise one ability while lowering another.

## General Scales Unlock AI Evaluation with Explanatory and Predictive Power (Zhou et al., 2025)

- Define capabilities as general, conceptually distinct dimensions with rubric-anchored levels. Low or moderate correlations between dimensions are the paper's evidence that they are separable.
- Keep knowledge, primordial capabilities and item-design artefacts as separate constructs.
