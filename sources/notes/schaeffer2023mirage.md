# Are Emergent Abilities of Large Language Models a Mirage? (Schaeffer et al., 2023)

**What kind of evidence:** Empirical study combining a simple mathematical model, re-analysis of GPT-3/InstructGPT outputs, a meta-analysis of BIG-Bench results, and induced "emergence" in vision models.

**Key claims:**
- Apparent emergence can come from the metric rather than the model. If per-token loss falls smoothly, a metric needing all L tokens correct scales roughly as p^L, which looks sharp on a linear-log plot. Token edit distance and Brier score stay smooth on the same outputs.
- On 2-digit multiplication and 4-digit addition (4 GPT-3/InstructGPT models, 350M–175B), emergence under exact-match accuracy disappears under token edit distance.
- With more test data, even small models show above-chance accuracy. Accuracy falls roughly geometrically with target length.
- In BIG-Bench, an emergence score flags at most 5 of 39 metrics. In hand-annotated cases, emergence appears under 4 metrics, and over 92% falls under Multiple Choice Grade or Exact String Match.
- LaMDA's emergent abilities under Multiple Choice Grade vanish under Brier score.
- Thresholded or all-correct metrics alone produce emergence-like curves in autoencoders (CIFAR100), Transformers (Omniglot) and LeNet (MNIST).

**What the advisor should take from it:**

*scoring:*
- Treat task and metric as separate design choices. Report at least one continuous or linear metric (edit distance, Brier score, log-likelihood) alongside exact match or multiple-choice grade.
- Before reading curve shape, check whether the metric is a step function or an all-or-nothing product over tokens or items.
- ROUGE-L-Sum also behaves sharply in the authors' simulation, so "partial-credit" metrics are not automatically linear.

*validity:*
- A sharp jump in a thresholded score does not by itself support a claim that the model changed qualitatively. Re-score the fixed outputs under a different metric as a control.
- Small test sets have resolution of about 1/N. They can make small models look like they have zero ability, so size test sets for the metric you chose.
- With roughly 10^6 task-metric-model triplets in BIG-Bench, some emergence-like curves are expected by chance. The authors flag uncorrected multiple comparisons.

*generalization:*
- Forecasting capabilities of future, larger models is more feasible on continuous metrics, where performance tracks smooth scaling laws.
- Sparse sampling of model sizes, especially at the large end, exaggerates apparent abruptness. Sample scale densely before claiming unpredictability.
- For safety forecasting, the authors frame "sudden dangerous capabilities" as possibly a measurement artifact, while not ruling out real emergence.

**Caveats:**
- The model assumes independent, constant per-token errors and uses rough approximations, which the authors acknowledge.
- GPT analysis covers only 4 models and two arithmetic tasks. The meta-analysis relies on published scores, and only LaMDA was re-scored.
- The authors explicitly do not claim LLMs cannot show emergent abilities. Smooth continuous metrics may also miss real thresholds that matter in deployment (this last point is my inference).

**Category changes:** Added validity, because the paper is largely about whether scores support emergence claims (controls, resolution, multiple comparisons). Dropped constructs, because the definition of emergence is used, not developed.