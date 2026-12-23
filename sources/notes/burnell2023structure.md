# Revealing the structure of language model capabilities (Burnell et al., 2023)

**What kind of evidence:** Empirical study: exploratory factor analysis, both frequentist and Bayesian, of HELM benchmark results (29 LLMs × 27 tasks).

**Key claims:**
- Task scores form a largely positive correlation manifold (mean r = 0.56, median 0.6). Tasks annotated as testing the same ability correlate most strongly.
- Three factors best explain the data: comprehension, language modelling and reasoning. The Hull method, the scree plot and the Bayesian posterior all converge on three. Together the factors explain about 82% of variance (0.33, 0.31 and 0.17).
- The Bayesian EFA (Conti et al. method) largely reproduces the frequentist loadings. The exception is LSAT, which it assigned to no factor.
- The factors are moderately correlated: comprehension–reasoning 0.51, comprehension–LM 0.43, LM–reasoning 0.22 (CI includes 0).
- Model properties relate differently to each ability:
  - Log model size: comprehension r = 0.70, LM 0.49, reasoning 0.51.
  - Instruction tuning: LM −0.50, reasoning +0.44, comprehension 0.23 (non-significant).
  - Training tokens: no relationship, though tokens varied little across models.
- Some task loadings contradict their labels. The bias/truthfulness tasks (BBQ, TruthfulQA) load on reasoning. HellaSwag loads on comprehension. The deductive tasks (bAbI, Dyck) load only weakly on reasoning.

**What the advisor should take from it:**

*measurement-models:*
- Factor analysis across a population of models can recover a few latent abilities from benchmark matrices. Use an oblique rotation, since the abilities correlate (oblimin was used; varimax gave similar results).
- With small model samples, use several factor-number criteria (Hull, scree, Bayesian posterior) and a Bayesian EFA as a robustness check. Frequentist fit was poor here (CFI 0.70, TLI 0.61, RMSEA 0.26).
- The authors propose shrinking benchmarks to a few tasks per factor, chosen for the unique variance they explain.

*constructs:*
- LLM capability is not monolithic. Report ability profiles, not one aggregate score.
- Task format labels such as QA or summarization do not reveal which ability a task measures. Check empirical loadings before naming the construct a task targets.
- Language modelling (bits-per-byte) dissociates from comprehension and reasoning. Interventions such as instruction tuning can raise one ability while lowering another.

*generalization:*
- The recovered structure is limited by task coverage. HELM appears to tap only these three abilities, so abilities such as creative writing may be missed, and new task paradigms are needed to find them.
- Scaling claims depend on which ability a task loads on. The authors suggest this may explain inconsistent task-level scaling results. Their idea of predicting untested tasks from ability estimates is proposed, not demonstrated.

**Caveats:**
- The sample is small (29 models, many from the same families) and model fit is poor. The authors call for replication with more models or with ablations.
- The task ability annotations were made by a single expert (the first author), and factor naming is subjective. Several tasks fit their factors poorly.
- Training-length conclusions are weak because training tokens varied little. RLHF effects could not be separated from instruction tuning.

**Category changes:** Added generalization, because the paper discusses task coverage limits, differential scaling and predicting untested tasks.