<!-- Built by pipeline/distill.py from sources/notes/. Edit the notes, not this file. -->
# measurement-models

## Measuring What AI Systems Might Do: Towards A Measurement Science in AI (Voudouris et al., 2026)

- Operationalise contextual features a priori and independently of system performance. Place items on these scales before testing. Then fit response functions, from binomial regression to Bayesian hierarchical models.
- Report the response curve or surface, or an indicator derived from it (e.g. the maximum step count with high success), rather than mean accuracy.
- Prefer models whose difficulty is tied to item features over purely data-driven IRT.

## Propensity Inference: Environmental Contributors to LLM Behaviour (Järviniemi et al., 2026)

- Fit Bayesian logistic GLMs and report odds ratios with 95% intervals, using per-(model, environment) intercepts and factor effects shared across them.
- Re-weight so each model counts equally, and down-weight sibling environments by 1/√n.
- The RQ1 metric is a Shapley-style share of explained log-likelihood, compared against an intercept-only Bayesian baseline.
- The authors concede two gaps: they applied no parameter-count correction such as WAIC, and the 12-factor GLM captures only a fraction of the explainable entropy.

## Signal and Noise: A Framework for Reducing Uncertainty in Language Model Evaluation (Heineman et al., 2025)

- More items is not automatically better. A 1,000-item ARC-Easy subset beat full MMLU on decision accuracy. AutoBencher (about 33K synthetic items) plateaued near 2K items because of high checkpoint noise.
- Rank subtasks by SNR and drop low-SNR ones.
- Low SNR partly flags bad items: 10 of the 20 MMLU subtasks with high label error (per MMLU Redux) were among the 20 lowest-SNR subtasks.

## Apparent Psychological Profiles of Large Language Models are Largely a Measurement Artifact (Meyer et al., 2026)

- Fit an explicit model in which each response = midpoint + keying×(trait − midpoint) + bias + noise.
  - Half the difference between forward and reverse means estimates the trait; half their sum estimates the bias.
  - The sign of the forward–reverse correlation shows which component dominates.
  - The bias share is πb = (1+ρ)/2.
- The decomposition is cheap and can also be used to audit human data.

## Evaluation Examples are not Equally Informative: How should that change NLP Leaderboards? (Rodriguez et al., 2021)

- Use 2PL-style discriminability to see which items actually separate strong from weak systems. Do not constrain discriminability to be positive, because negative values are diagnostic.
- A feasibility (upper-asymptote) parameter estimates how often an item is unsolvable for everyone. The authors note this model overfit in one analysis, so it is worth comparing against a simpler 2PL.
- For adaptive or budgeted test construction, select items by summed Fisher information at current ability estimates. Information-based selection is unstable before ability estimates settle, so seed with high-discrimination items.
- Validate an IRT model first by checking that it predicts held-out responses.

## tinyBenchmarks: evaluating LLMs with fewer examples (Maia Polo et al., 2024)

- A multidimensional 2-parameter IRT model is fitted to past models' item responses, with dimension chosen from {2, 5, 10, 15} by validation.
  - Its item parameters (discrimination vector plus difficulty) make low-dimensional item embeddings for choosing representative anchor items.
  - The fitted model also predicts responses on unseen items.
- gp-IRT combines two estimates: a weighted anchor average (low bias, high variance) and an IRT-predicted full score (low variance, possible misspecification bias).
  - The weight between them comes from an estimated IRT bias and the item-level variance.
  - This is a reusable template for small-sample estimation.
- Continuous scores can be binarized at a scenario-specific threshold chosen to preserve the mean, which makes them usable in binary IRT.

## Revealing the structure of language model capabilities (Burnell et al., 2023)

- Factor analysis across a population of models can recover a few latent abilities from benchmark matrices. Use an oblique rotation, since the abilities correlate (oblimin was used; varimax gave similar results).
- With small model samples, use several factor-number criteria (Hull, scree, Bayesian posterior) and a Bayesian EFA as a robustness check. Frequentist fit was poor here (CFI 0.70, TLI 0.61, RMSEA 0.26).
- The authors propose shrinking benchmarks to a few tasks per factor, chosen for the unique variance they explain.

## General Scales Unlock AI Evaluation with Explanatory and Predictive Power (Zhou et al., 2025)

- The paper's "dominant slice" method avoids needing pure items. For each level, it keeps only items on which no other dimension exceeds that level.
- Prefer estimates on ratio-like, non-saturating scales over aggregate accuracy, and over IRT or factor-analysis results that shift whenever new models are added.
- A reduced battery (ADeLe-Light, 6,179 items) gives nearly the same ability profiles at roughly a third of the cost.

## Fluid Language Model Benchmarking (Hofmann et al., 2025)

- Fit per-benchmark models; pooling everything into one latent trait can erase real divergences.
- Adaptive item selection is where most of the precision gain comes from. A random or static IRT subset leaves most of it unrealised.
- Use a standard-error stopping rule rather than a fixed item count. Items needed ranged from about 20 to over 80 across one training run.

## Observational Scaling Laws and the Predictability of Language Model Performance (Ruan et al., 2024)

- A small factor model over existing leaderboard scores can serve as a cross-family "scale" axis. Use it in place of compute, which is not comparable across families and is unknown for closed models.
- Treat the number of components as a tunable choice to validate on held-out data. K=3 was most robust here, while 1 or 4 PCs sometimes extrapolated badly.
- For low-cost efficient testing, use the paper's V-optimal model lists (8–20 models).
- PC-1 has wider dynamic range than any single benchmark, which tends to saturate or sit at chance at one end of the scale.
