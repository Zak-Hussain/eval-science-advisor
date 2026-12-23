# Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations (Miller et al., 2024)

**What kind of evidence:** Methods paper. It gives analytic formulas and worked examples, mostly with stylized or fictional numbers; the only real data is one table of standard errors.

**Key claims:**
- Eval questions can be treated as random draws from an unseen super-population. The standard error then follows from the Central Limit Theorem, and bootstrapping is unnecessary unless the sampling scheme or estimator is complicated.
- Clustered questions make naive standard errors too small. Examples are reading passages with several questions, or one question translated into many languages. On real Anthropic-model data, clustered SEs were 3.05× naive SEs on DROP, 1.88× on MGSM and 1.10× on RACE-H.
- Score variance splits into the variance of question-level means plus the mean within-question variance.
  - Resampling each question K times shrinks only the second term. In the uniform-difficulty example, K=2 cuts total variance by 1/3, with a ceiling of 2/3.
  - Using next-token probabilities removes the within-question term entirely.
- Lowering sampling temperature can backfire. In one example, going to T=0 tripled the irreducible variance (1/12 to 1/4); in another it shifted the expected score (2/3 to 3/4).
- Paired, question-level differences between two models cut variance whenever the models agree on which items are hard. With correlation 0.5, variance fell by 1/3.
- In a power analysis, detecting a 3-point difference (80% power, α=0.05, ω²=1/9) needs about 969 questions. The paper suggests new evals contain at least about 1,000 questions.

**What the advisor should take from it:**

*reliability:*
- Report the SE in parentheses under each score, together with the number of questions and the number of clusters.
- For agentic or chain-of-thought evals, resample each question K times until the within-question variance divided by K is small relative to between-question variance. Compute the SE on per-question means, never by pooling all K×n answers.
- Where answers fit in one token, score with next-token probabilities. Don't lower temperature just to reduce noise.
- Use the CLT standard error for non-binary scores such as F1. The Bernoulli formula is conservative there, and the paper says the Llama 3 report misapplies it this way.

*generalization:*
- Treat a headline score as an estimate of a skill over a super-population of possible questions, not a fact about a fixed test set.
- Cluster SEs on the unit actually sampled, such as a passage or a source question. The paper judges Llama 3's reading-comprehension confidence intervals too narrow for this reason.
- When comparing models, report the paired difference, its SE and confidence interval, and the score correlation. In the paper's fictional example, the naive reading of which model was better reversed under paired analysis.
- Before running or building an eval, compute the minimum detectable effect from n and K. If it exceeds the difference you care about, don't treat the eval as informative.

**Caveats:**
- Nearly all the numbers come from stylized assumptions, such as uniform difficulty and binary or continuous scores, or from fictional models. Real-world effect sizes will differ.
- The super-population assumption may fit curated or adversarially built benchmarks poorly (my inference). The framework only addresses sampling noise, not construct validity or contamination.
- The paper does not address multiple comparisons across many evals or models (my inference).

**Category changes:** none