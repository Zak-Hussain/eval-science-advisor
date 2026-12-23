# Observational Scaling Laws and the Predictability of Language Model Performance (Ruan et al., 2024)

**What kind of evidence:** Empirical methods paper. It fits scaling laws to about 77 public base models from 21 families, uses holdout extrapolation, and preregistered predictions on later models.

**Key claims:**
- Scores on eight standard benchmarks for these models are low-rank. The top 3 principal components explain about 97% of variance, and PC-1 alone explains nearly 80%. The authors read the PCs as general, reasoning and programming capability.
- Within each model family, PC-1 is roughly linear in log training FLOPs (R² > 0.9). Families differ mainly in how efficiently they turn compute into these capabilities.
- A sigmoid of a linear combination of PCs extrapolates from weaker to stronger models better than FLOPs or model size. On four BigBench tasks once labelled "emergent", it gave smooth sigmoids and lower test MSE (e.g. Word Unscramble 4.0e-3 vs 1.3e-2 for FLOPs).
- Agent benchmark scores (AgentBench, AgentBoard) for GPT-4 and Claude-2 were predicted from models below GPT-3.5. The fitted weights put heavy emphasis on HumanEval.
- The method predicted gains from chain-of-thought and self-consistency on GSM8K when fit only on models at or below Llama-2-7B compute. Preregistered fits held up reasonably on 20 newer models, including Llama-3.1-405B.
- Choosing a model subset by a V-optimality design criterion beats random selection. Twelve of 47 models roughly reproduced the full-set post-training analysis.

**What the advisor should take from it:**

*measurement-models:*
- A small factor model over existing leaderboard scores can serve as a cross-family "scale" axis. Use it in place of compute, which is not comparable across families and is unknown for closed models.
- Treat the number of components as a tunable choice to validate on held-out data. K=3 was most robust here, while 1 or 4 PCs sometimes extrapolated badly.
- For low-cost efficient testing, use the paper's V-optimal model lists (8–20 models).
- PC-1 has wider dynamic range than any single benchmark, which tends to saturate or sit at chance at one end of the scale.

*generalization:*
- Forecast how an eval or intervention will behave on future, stronger models with weak-to-strong holdouts. Fit preprocessing such as PCA and imputation on the training split only.
- Preregister fitted functional forms so that later models give a genuine test of out-of-sample prediction.
- Apparent "emergence" may be an artefact of having few data points. Denser sampling across families can reveal a predictable sigmoid.
- Fitted weights mapped back to benchmarks show which base skills drive a target score. This is useful when judging what a new eval actually tracks (a hypothesis only, not causal evidence).

**Caveats:**
- Holdout choices were adjusted per task. Arithmetic tasks used a quarter of the default cutoff with GSM8K removed, and the agent test sets contained only a few models. Small test sets, plus these researcher degrees of freedom, weaken the precision claims.
- The authors acknowledge three limits:
  - The method does not model benchmark contamination or compute-efficiency differences between models within a family.
  - It covers few-shot prompting only, not fine-tuning or heavy inference-time compute.
  - It does not replace compute scaling laws for pretraining decisions.
- Fits do not always match. IPA Transliterate deviated from the observed trend, and PC models did worse than size or FLOPs on Persian QA under one cutoff sweep.

**Category changes:** none.