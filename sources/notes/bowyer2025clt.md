# Position: Don't Use the CLT in LLM Evals With Fewer Than a Few Hundred Datapoints (Bowyer et al., 2025)

**What kind of evidence:** Position paper backed by simulation studies of interval coverage, with illustrative error bars on real benchmarks (LangChain tool-use, N=20; AIME 2025 II, N=15).

**Key claims:**
- With small N, CLT-based ("mean ± 1.96·SE") intervals under-cover. Even at N=100, nominal 95% CLT intervals covered only about 92.5% in the IID Bernoulli simulation.
- When accuracy is 0 or 1, the CLT interval collapses to zero width. Near the extremes it extends outside [0,1]. Both happened on real small benchmarks.
- The bootstrap (K=10,000) also under-covers at small N, for accuracy, for differences between models and for F1.
- The Wilson score interval and the Beta-Bernoulli Bayesian interval achieve near-nominal coverage. Clopper-Pearson and Fisher's exact test are overly conservative. Fisher-based odds-ratio intervals were infinite in 43.5% of N=3 datasets.
- In the clustered setting (several questions per passage or task), neither naive nor clustered-SE CLT reaches nominal coverage at small N. Only a hierarchical Beta-Binomial Bayesian model does.
- For non-average metrics such as F1 and the odds ratio, Bayesian posterior sampling gave well-calibrated intervals. The delta method and the bootstrap did not.

**What the advisor should take from it:**

*generalization:*
- Report error bars on eval scores. For benchmarks with tens to low hundreds of items, use Wilson or Beta-posterior intervals for single-model accuracy, not the CLT.
- Compare models with Bayesian intervals on the difference or odds ratio. The Bayesian approach also gives P(model A > model B) directly.
- Large benchmarks split into small subtasks should be analysed per subtask. Pooling across subtasks to justify the CLT is invalid because subtasks are not IID.
- The authors give no hard threshold for when N is "large enough". The safer default is a method that is fine for large N and better for small N.

*reliability:*
- Items are often correlated, for example several questions on one passage. Ignoring that clustering overstates precision, and the post-hoc clustered-SE fix is not enough at small N. Model the cluster structure explicitly.
- For paired evaluations (same items, two models), use a method that accounts for correlation between the models' outcomes. The paired Bayesian approach gave narrower, well-calibrated intervals. Unpaired Bayes is an acceptable, simpler fallback.

**Caveats:**
- The evidence is almost entirely simulated binary outcomes. The data are generated from the same model families the Bayesian methods assume, and coverage is mostly averaged over the inference prior, which favours Bayes by construction. Prior-mismatch and fixed-θ ablations show Bayesian intervals become too wide under mismatch, though generally no worse than the CLT.
- Sample sizes tested stop at 100 (300 in the clustered setting). The "few hundred" cutoff in the title is not directly established.
- The clustered simulation uses only 5 items per cluster. Real clustering patterns, item difficulty heterogeneity and non-binary scores are not tested.

**Category changes:** none