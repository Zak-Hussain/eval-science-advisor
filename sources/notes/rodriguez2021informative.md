# Evaluation Examples are not Equally Informative: How should that change NLP Leaderboards? (Rodriguez et al., 2021)

**What kind of evidence:** Methods paper with an empirical case study on SQuAD 2.0 leaderboard responses (161 dev subjects, 115 test subjects, 11,873 items).

**Key claims:**
- A Bayesian IRT leaderboard model ("DAD") jointly infers item difficulty, discriminability and feasibility, plus subject skill. It is fit by variational inference, and it predicts held-out responses better than logistic-regression baselines on ROC AUC. The most expressive variants (multidimensional, feasibility) do best.
- On small subsamples, rankings by IRT ability agree better with each other, and with test-set rankings, than rankings by mean exact match. The benefit is largest at small sample sizes.
- With full data, the advantage largely disappears. Dev-to-test Kendall τ is 0.950 for ability versus 0.953 for exact match (Table 3). Bootstrap p-values for the dev-to-dev comparison are often not significant.
- For cold-start annotation, choosing items by Fisher information, discriminability, or discriminability plus difficulty reaches higher rank correlation at small sample sizes than random selection. Choosing by difficulty alone does worse than random.
- Items with negative discriminability, or where the IRT model mispredicts, contain much higher rates of flawed or wrong annotations. This comes from a manual audit of 60 items, with inter-annotator Krippendorff's α = 0.344.
- Partitioning items into difficulty quartiles shows that gains among top systems come mostly from high-difficulty items. One subject the authors call overfit does unusually well on low-discriminability items.

**What the advisor should take from it:**

*measurement-models:*
- Use 2PL-style discriminability to see which items actually separate strong from weak systems. Do not constrain discriminability to be positive, because negative values are diagnostic.
- A feasibility (upper-asymptote) parameter estimates how often an item is unsolvable for everyone. The authors note this model overfit in one analysis, so it is worth comparing against a simpler 2PL.
- For adaptive or budgeted test construction, select items by summed Fisher information at current ability estimates. Information-based selection is unstable before ability estimates settle, so seed with high-discrimination items.
- Validate an IRT model first by checking that it predicts held-out responses.

*reliability:*
- Under small evaluation budgets, IRT ability gives more stable rankings than mean accuracy. On large test sets, expect little gain.
- Use the IRT standard error of estimate, which shrinks as item information accumulates, to judge whether two systems differ. Measurement error depends on the ability level, unlike the uniform error assumed by classical test theory.
- Use item parameters to triage label errors: audit items with negative or near-zero discriminability, near-zero feasibility, and high model residuals first.

**Caveats:**
- The study uses a single benchmark (SQuAD 2.0). The authors acknowledge results may not generalize, and mutually exclusive dev subsamples are not fully independent.
- The method needs item-level responses from every subject, which usually only leaderboard organizers have.
- The annotation-error audit is small (60 items) with modest agreement, so treat it as suggestive.

**Category changes:** none.