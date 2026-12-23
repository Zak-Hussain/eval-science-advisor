<!-- Built by pipeline/distill.py from sources/notes/. Edit the notes, not this file. -->
# generalization

## Measuring What AI Systems Might Do: Towards A Measurement Science in AI (Voudouris et al., 2026)

- Using independently defined π allows extrapolation from benign tasks to prohibited ones, and beyond the human frontier, much as tensile strength is estimated without causing failure. The hard part is defining a π that benign and dangerous tasks share.
- Propensity curves may be non-monotonic, since too much honesty can also be unsafe. Do not assume the sigmoidal shape typical of capabilities.

## AI and the Everything in the Whole Wide World Benchmark (Raji et al., 2021)

- Leaderboard success does not predict deployment performance. Interrogate whether the test domain, population and culture match the deployment context.
- Report disaggregated results on socially salient slices alongside aggregates.
- Recognise that "fixing" coverage by adding more categories is not a solution. The authors note annotation quality limits scale, so the scope claim itself must narrow.

## Measurement to Meaning: A Validity-Centered Framework for AI Evaluation (Salaudeen et al., 2025)

- External validity needs evidence across formats, contexts and populations, for example through stress tests, transfer tests and stratified evaluations. Matching the test's own conditions is not enough.
- Claims about downstream criteria need predictive evidence. For example, the paper notes GPQA has not been checked against later graduate-exam performance.
- For the claim that a model can *learn* a task, ImageNet's external validity means retraining and evaluating in new settings, not just transferring already-trained models.

## Measuring what Matters: Construct Validity in Large Language Model Benchmarks (Bean et al., 2025)

- Sample items so they represent the task space, using random or stratified sampling rather than convenience. Example: calculator-free exams such as AIME use easy numbers, so they will not predict performance on large-number arithmetic.
- Test known sensitivities, such as rephrasings and input permutations.
- Compare results against more realistic settings and against benchmarks of similar constructs, to establish convergent and discriminant validity.

## Building strong safety evaluations (Anthropic, 2026)

- Build scenarios from observed usage, red-teaming or incident data, and keep the scenario set evolving.
- Use spec-driven simulated users and vary dimensions (e.g. severity × tone) fully crossed.
- Cover languages, surfaces and tool/system-prompt setups that match the target deployment (their suites span 16 policy areas and seven languages).
- Report configuration, versions and dates. Never compare scores produced by different graders.

## Log analysis is necessary for credible evaluation of AI agents (Kirgis et al., 2026)

- Add deployment-oriented metrics, such as persuasion resistance, policy violations and costly actions, that can separate models with equal headline scores.
- Logs can reveal persistent bottlenecks (e.g., CAPTCHAs), hidden intermediate progress, and quality gaps. For example, about half of passing SWE-Bench patches would not be merged by maintainers.
- To link labels to outcomes, use risk ratios and mixed-effects or hierarchical models. Avoid causal claims without an experimental design.

## We Need A 'Science of Evals' (Hobbhahn et al., 2024)

- Quantify coverage at several levels: rewordings of an item, and entirely different questions about the same property.
- Seek statements that carry explicit statistical guarantees under normal use. Also assess how well results on current models predict future systems.

## Large Language Models Often Know When They Are Being Evaluated (Needham et al., 2025)

- The authors frame awareness as a distribution shift between testing and deployment, and recommend tracking it in future models. They flag sandbagging and alignment faking as worst cases that could lead to overestimating safety.

## Are Emergent Abilities of Large Language Models a Mirage? (Schaeffer et al., 2023)

- Forecasting capabilities of future, larger models is more feasible on continuous metrics, where performance tracks smooth scaling laws.
- Sparse sampling of model sizes, especially at the large end, exaggerates apparent abruptness. Sample scale densely before claiming unpredictability.
- For safety forecasting, the authors frame "sudden dangerous capabilities" as possibly a measurement artifact, while not ruling out real emergence.

## Signal and Noise: A Framework for Reducing Uncertainty in Language Model Evaluation (Heineman et al., 2025)

- Before trusting small-scale experiments to transfer, check benchmark SNR at the relevant compute scale.
- SNR changes with scale. Saturating tasks lose signal (SocialIQA 8.73→1.95 from 1.5B to 32B), while tasks such as MATH 500 only become informative later.
- A single high-SNR task can beat a multi-task average. HellaSwag beat the OLMES Core 9 average at all sizes.

## Pervasive Label Errors in Test Sets Destabilize Machine Learning Benchmarks (Northcutt et al., 2021)

- Benchmark rankings may not transfer to deployment data that is noisier than curated benchmarks. Model choice under realistic noise can favour smaller models.
- Concentrate annotation budget on test-label quality, even if training labels stay noisy.

## tinyBenchmarks: evaluating LLMs with fewer examples (Maia Polo et al., 2024)

- Validate efficient-eval methods on shifted test sets, as the paper does:
  - time-based splits (newest models held out);
  - organization-held-out splits (HELM);
  - specialized models.
- A random model split overstates robustness.
- Correctness-pattern methods can fail when new models have unusual strength profiles. Prefer representations that encode latent abilities.
- The same machinery predicted performance across prompt templates and model sizes on ANLI. This suggests it can make multi-prompt evaluation cheaper.

## Revealing the structure of language model capabilities (Burnell et al., 2023)

- The recovered structure is limited by task coverage. HELM appears to tap only these three abilities, so abilities such as creative writing may be missed, and new task paradigms are needed to find them.
- Scaling claims depend on which ability a task loads on. The authors suggest this may explain inconsistent task-level scaling results. Their idea of predicting untested tasks from ability estimates is proposed, not demonstrated.

## General Scales Unlock AI Evaluation with Explanatory and Predictive Power (Zhou et al., 2025)

- Interpretable demand features transfer better out of distribution than text-based predictors, which collapse when a whole benchmark is held out.
- Average accuracy gives no instance-level discrimination (AUROC 0.5) and is calibrated only in-distribution.
- Coverage of the multidimensional demand space limits out-of-distribution prediction.

## Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations (Miller, 2024)

- Treat a headline score as an estimate of a skill over a super-population of possible questions, not a fact about a fixed test set.
- Cluster SEs on the unit actually sampled, such as a passage or a source question. The paper judges Llama 3's reading-comprehension confidence intervals too narrow for this reason.
- When comparing models, report the paired difference, its SE and confidence interval, and the score correlation. In the paper's fictional example, the naive reading of which model was better reversed under paired analysis.
- Before running or building an eval, compute the minimum detectable effect from n and K. If it exceeds the difference you care about, don't treat the eval as informative.

## Observational Scaling Laws and the Predictability of Language Model Performance (Ruan et al., 2024)

- Forecast how an eval or intervention will behave on future, stronger models with weak-to-strong holdouts. Fit preprocessing such as PCA and imputation on the training split only.
- Preregister fitted functional forms so that later models give a genuine test of out-of-sample prediction.
- Apparent "emergence" may be an artefact of having few data points. Denser sampling across families can reveal a predictable sigmoid.
- Fitted weights mapped back to benchmarks show which base skills drive a target score. This is useful when judging what a new eval actually tracks (a hypothesis only, not causal evidence).

## Are We Learning Yet? A Meta Review of Evaluation Failures Across Machine Learning (Liao et al., 2021)

- Distinguish two kinds of transfer:
  - Algorithm transfer: does a method's advantage over baselines persist on another problem?
  - Learning-problem transfer: do performance trends across all models correlate between problems? This correlation can be strong, can plateau, or can be absent.
- Higher ImageNet accuracy did not predict higher CheXpert performance, although ImageNet pretraining helped. Do not assume upstream leaderboard rank carries over to deployment.
- Superhuman performance on one benchmark does not imply human-like ability. Context stripped out during task instantiation, such as sentence-level rather than document-level MT evaluation, hides errors.
- Evaluate on multiple datasets and metrics per task, including natural-shift and OOD sets.

## Position: Don't Use the CLT in LLM Evals With Fewer Than a Few Hundred Datapoints (Bowyer et al., 2025)

- Report error bars on eval scores. For benchmarks with tens to low hundreds of items, use Wilson or Beta-posterior intervals for single-model accuracy, not the CLT.
- Compare models with Bayesian intervals on the difference or odds ratio. The Bayesian approach also gives P(model A > model B) directly.
- Large benchmarks split into small subtasks should be analysed per subtask. Pooling across subtasks to justify the CLT is invalid because subtasks are not IID.
- The authors give no hard threshold for when N is "large enough". The safer default is a method that is fine for large N and better for small N.
