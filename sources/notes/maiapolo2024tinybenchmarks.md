# tinyBenchmarks: evaluating LLMs with fewer examples (Maia Polo et al., 2024)

**What kind of evidence:** Methods paper with empirical evaluation on four benchmarks: Open LLM Leaderboard, MMLU, HELM Lite and AlpacaEval 2.0. Historical item-level results from previously evaluated LLMs serve as training data.

**Key claims:**
- About 100 curated items per scenario estimate full-benchmark scores to within roughly 2% average error.
  - MMLU: 100 of about 14K items.
  - Open LLM Leaderboard: about 30 items per scenario suffice, a 160× reduction.
- The best method is IRT-based anchor selection plus the gp-IRT correction ("IRT++"). On MMLU its worst-case error was ≤4% for all but one very low-scoring model.
- Stratified random sampling needs far more items to match IRT++ at 100 per scenario:
  - about 400 per task on the Open LLM Leaderboard;
  - more than 400 on MMLU;
  - about 200 on AlpacaEval.
- Clustering items by raw correctness patterns degrades on 40 specialized (domain fine-tuned) models. IRT-embedding anchors are only slightly affected.
- gp-IRT always matched or improved its vanilla counterpart and adds only seconds of CPU time.
- Adaptive IRT testing gave further gains in preliminary results but took over 5 minutes to run.

**What the advisor should take from it:**

*measurement-models:*
- A multidimensional 2-parameter IRT model is fitted to past models' item responses, with dimension chosen from {2, 5, 10, 15} by validation.
  - Its item parameters (discrimination vector plus difficulty) make low-dimensional item embeddings for choosing representative anchor items.
  - The fitted model also predicts responses on unseen items.
- gp-IRT combines two estimates: a weighted anchor average (low bias, high variance) and an IRT-predicted full score (low variance, possible misspecification bias).
  - The weight between them comes from an estimated IRT bias and the item-level variance.
  - This is a reusable template for small-sample estimation.
- Continuous scores can be binarized at a scenario-specific threshold chosen to preserve the mean, which makes them usable in binary IRT.

*reliability:*
- Small random item subsets carry substantial sampling error. Some random seeds underperform noticeably.
- Report the estimation error against full-benchmark scores, not just point estimates.
- Rank correlation with full-benchmark rankings is also reported to be high at small sample sizes.

*generalization:*
- Validate efficient-eval methods on shifted test sets, as the paper does:
  - time-based splits (newest models held out);
  - organization-held-out splits (HELM);
  - specialized models.
- A random model split overstates robustness.
- Correctness-pattern methods can fail when new models have unusual strength profiles. Prefer representations that encode latent abilities.
- The same machinery predicted performance across prompt templates and model sizes on ANLI. This suggests it can make multi-prompt evaluation cheaper.

**Caveats:**
- All estimates depend on a pool of previously evaluated models. HELM had only 30 models and AlpacaEval 100.
- The authors expect larger errors under severe shift, for example models that fail easy items but solve hard ones, or rapid capability jumps.
  - They recommend periodically refitting anchors and IRT parameters.
- The longer-horizon test (75% of models held out by date) showed little degradation. Robustness to future model generations remains untested beyond about 3–6 months.

**Category changes:** Added generalization: the paper substantively tests prediction for newer and specialized models under distribution shift.