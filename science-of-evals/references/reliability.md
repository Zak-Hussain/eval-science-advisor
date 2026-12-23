<!-- Built by pipeline/distill.py from sources/notes/. Edit the notes, not this file. -->
# reliability

## Building strong safety evaluations (Anthropic, 2026)

- Run each item several times and report the spread.
- Floors: 100 items for complex multi-turn evals, 1,000 for single-turn evals.
- Use paired per-item comparisons to detect small differences.
- Randomise irrelevant details such as option order, and check scores for correlation with response length.

## Establishing Best Practices for Building Rigorous Agentic Benchmarks (Zhu et al., 2025)

- Remove non-determinism (flaky tests, hard-coded timeouts) from end-to-end graders.
- Quantify ground-truth noise and report confidence intervals. In a worked BIRD example, an 11.65% gold-label error rate was propagated into intervals, which widened rank ranges substantially (e.g., rank 1 becomes possible ranks 1–13).

## Log analysis is necessary for credible evaluation of AI agents (Kirgis et al., 2026)

- Audit tasks for answer-key and environment errors. A task that every agent fails, especially one stronger agents fail more often, is a signal to check it.
- Expect even careful validators to disagree. Pairwise agreement on task flaws ranged from 70% to 82%.

## Automated Transcript Analysis for Detecting Flaws in Agentic Benchmarks (Mohl et al., 2026)

- Judges with identical prompts can disagree sharply across models (tool-failure cross-model QWK 0.18). Repeated runs of one model agreed more (QWK 0.74), but not perfectly.
- On the development set, cases where both scanners agreed matched humans better than either scanner alone. Combining judges is a cheap robustness check.
- Human graders also disagreed reasonably often. Treat human labels as an imperfect reference.

## We Need A 'Science of Evals' (Hobbhahn et al., 2024)

- Evaluate across diverse paraphrases and formats, never a single prompt.
- Test whether multiple-choice vs generative framing changes the result.
- Aim for consistent results across reruns.
- Apply hypothesis testing and power analysis. The paper suggests borrowing stringent thresholds from other sciences, such as physics' 5 sigma.

## Machine Psychology (Hagendorff et al., 2024)

- Use batteries of varied prompts, not single items, to show that a behaviour recurs systematically.
- Control recency, common-token and majority-label biases. Shuffle answer orders across runs to cover all orderings.
- For exact reproducibility use temperature 0 or a fixed seed, but beware bias in seed choice. Report averages or best-of-K.

## Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena (Zheng et al., 2023)

- Run each pairwise comparison in both orders. Count a win only if the verdict holds in both orders; otherwise call it a tie.
- Position bias is worst on open-ended categories such as writing and humanities, where consistency was 36–44%. It is also worst for closely matched models, and almost vanishes when the gap is large (98.8% consistency).
- Few-shot judge examples raised GPT-4's consistency from 65% to 77.5%. However, they cost about four times as much and can shift the bias rather than remove it, as with GPT-3.5.
- Before using a judge, check it against known attacks: identical answers, padded or repeated lists, and self-generated answers.

## Validating LLM-as-a-Judge Systems under Rating Indeterminacy (Guerdan et al., 2025)

- Rater disagreement is not all noise. Intra-rater indeterminacy differs from error, and majority-vote or soft labels both hide it.
- In synthetic tests, ranking judges with MSE or JSD stayed stable under simulated rater error, while Hit Rate did not. Forced-choice selection effects mattered more than rater error.
- Fully specified tasks needed fewer ratings per item. In synthetic tests, 1 rating per item matched 3 ratings on an underspecified task.

## The 'Problem' of Human Label Variation: On Ground Truth in Data, Modeling and Evaluation (Plank, 2022)

- Low inter-annotator agreement does not by itself mean bad data. Classic reliability definitions assume a single standard, and for many language tasks that assumption is questionable.
- Separate error from signal before cleaning labels. Use annotation-error-detection methods, but do not treat every disagreement as a label error.
- Multi-label and distributional annotation calls for revisited agreement measures; the paper cites newer multi-label measures.

## Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design or: How I learned to start worrying about prompt formatting (Sclar et al., 2024)

- Treat prompt format as a source of variance. Report a performance interval over sampled plausible formats, not a single-format score.
- Ten formats give only a lower bound. About 17% of tasks gain at least 5 points of spread when going from 10 to 20 formats.
- To estimate the range cheaply without model weights, use a budgeted bandit search for the best and worst formats. Thompson sampling with a prior centred on the original format's accuracy works well.

## Signal and Noise: A Framework for Reducing Uncertainty in Language Model Evaluation (Heineman et al., 2025)

- Estimate training-run noise cheaply by evaluating the last several checkpoints. About 20 checkpoints give a tight estimate; 5 give a rough one.
- Report noise alongside any score difference. A scaling-law error smaller than the target's own checkpoint noise may be luck.
- Average the last k checkpoints, or use an exponential moving average (EMA) during training, to reduce ranking flips.

## Pervasive Label Errors in Test Sets Destabilize Machine Learning Benchmarks (Northcutt et al., 2021)

- Do not treat benchmark gold labels as error-free. Audit test labels before trusting fine-grained score differences.
- A cost-effective audit uses an algorithmic flagger to prioritise items, then several independent raters with an agreement threshold (here 3 of 5). Sort outcomes into four groups: correctable, multi-label, neither label fits, and no agreement.
- Crowdworkers broadly agreed with experts. However, they tended to accept the suggested correction where experts judged that neither label fit. Offering only two candidate labels can bias raters toward the alternative.

## Apparent Psychological Profiles of Large Language Models are Largely a Measurement Artifact (Meyer et al., 2026)

- High Cronbach's α or inter-item correlation on an LLM is not evidence of a trait if items are all keyed one way. A consistent bias produces the same coherence.
- Check "response orthogonality": the share of items where trait and bias push responses in opposite directions.
  - For behavioral tasks, counterbalance option labels and positions, such as which option is the risky A or B.
- Uniformly flipping the scale does not fix the problem. The authors suggest, without testing it, reversing the scale on half of the items.

## Evaluation Examples are not Equally Informative: How should that change NLP Leaderboards? (Rodriguez et al., 2021)

- Under small evaluation budgets, IRT ability gives more stable rankings than mean accuracy. On large test sets, expect little gain.
- Use the IRT standard error of estimate, which shrinks as item information accumulates, to judge whether two systems differ. Measurement error depends on the ability level, unlike the uniform error assumed by classical test theory.
- Use item parameters to triage label errors: audit items with negative or near-zero discriminability, near-zero feasibility, and high model residuals first.

## tinyBenchmarks: evaluating LLMs with fewer examples (Maia Polo et al., 2024)

- Small random item subsets carry substantial sampling error. Some random seeds underperform noticeably.
- Report the estimation error against full-benchmark scores, not just point estimates.
- Rank correlation with full-benchmark rankings is also reported to be high at small sample sizes.

## Fluid Language Model Benchmarking (Hofmann et al., 2025)

- For tracking checkpoints, ability estimates from informative items gave far smoother curves than accuracy, even full-benchmark accuracy.
- Low-discrimination items often signal label errors. Down-weighting or avoiding them reduces noise.

## Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations (Miller, 2024)

- Report the SE in parentheses under each score, together with the number of questions and the number of clusters.
- For agentic or chain-of-thought evals, resample each question K times until the within-question variance divided by K is small relative to between-question variance. Compute the SE on per-question means, never by pooling all K×n answers.
- Where answers fit in one token, score with next-token probabilities. Don't lower temperature just to reduce noise.
- Use the CLT standard error for non-binary scores such as F1. The Bernoulli formula is conservative there, and the paper says the Llama 3 report misapplies it this way.

## Position: Don't Use the CLT in LLM Evals With Fewer Than a Few Hundred Datapoints (Bowyer et al., 2025)

- Items are often correlated, for example several questions on one passage. Ignoring that clustering overstates precision, and the post-hoc clustered-SE fix is not enough at small N. Model the cluster structure explicitly.
- For paired evaluations (same items, two models), use a method that accounts for correlation between the models' outcomes. The paired Bayesian approach gave narrower, well-calibrated intervals. Unpaired Bayes is an acceptable, simpler fallback.
