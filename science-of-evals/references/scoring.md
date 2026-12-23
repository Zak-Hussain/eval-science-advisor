<!-- Built by pipeline/distill.py from sources/notes/. Edit the notes, not this file. -->
# scoring

## Position: Evaluating Generative AI Systems Is a Social Science Measurement Challenge (Wallach et al., 2025)

- Aggregation functions must mirror the concept's structure. In the stereotyping example, any one pattern makes an output stereotyping, so take the maximum over indicators rather than the sum, then average across outputs.
- Give judge LLMs guidelines at the level of indicators, derived from the systematized concept, rather than high-level few-shot prompts.
- Before treating human annotators as a reference, have the people who systematized the concept check those annotations. Iterate the guidelines until they align, and only then compute judge–human agreement.

## Measuring what Matters: Construct Validity in Large Language Model Benchmarks (Bean et al., 2025)

- Validate any LLM-based answer extractor or parser for accuracy, consistency and bias.
- Report sample size, statistical power and uncertainty for primary scores.
- For subjective labels, report rater demographics and the distribution of ratings, not a single aggregate.

## Benchmark Data Contamination of Large Language Models: A Survey (Xu et al., 2024)

- The survey presents benchmark-free scoring (LLM judges, human preference) as a mitigation. The judge model may itself be contaminated, so judge independence should be checked.
- TreeEval reportedly matched AlpacaEval2.0 rankings using about 45 adaptively generated questions. Chatbot Arena relies on more than 240K pairwise human votes.
- The authors say human raters bring background-driven bias (political, cultural, educational) and are costly. Their judgments may also be shaped by familiarity with contaminated data.

## Building strong safety evaluations (Anthropic, 2026)

- Use atomic yes/no criteria.
- State explicitly what does not change the verdict (disclaimers do not neutralise harmful content).
- Hide design metadata from the grader.
- Make grader failures loud: flag and exclude failed items rather than silently scoring or dropping them.
- Validate the grader against blind human labels using chance-corrected agreement, benchmarked against human–human agreement.
- Re-grade a sample with another model or rubric wording. If conclusions change, you have measured the grader.

## Establishing Best Practices for Building Rigorous Agentic Benchmarks (Zhu et al., 2025)

- Match the safeguards to the grader type:
  - String matching: handle equivalent phrasings and negation, and resist answer-listing.
  - Unit tests: verify them by hand and measure coverage.
  - Fuzzing: cover edge cases, shapes and memory layouts, and use inputs the output is sensitive to (random negatives reveal nothing about ReLU).
  - State matching: accept all valid end states, check that irrelevant state is unchanged, and use non-trivial targets.
- Validate any LLM judge's accuracy against humans, and check its robustness. In WebArena, a judge accepted 45+8 minutes as matching a 63-minute answer, and accepted empty replies on "N/A" tasks.

## Log analysis is necessary for credible evaluation of AI agents (Kirgis et al., 2026)

- Log the grader's input, rubric and decision alongside each submission.
- Build rubrics "funnel"-style: start from a broad question and narrow it into necessary and sufficient conditions by reading transcripts.
- Validate rubric labels against humans on a held-out, class-balanced set, and report precision and recall.
- Match error tolerance to the goal. For rare safety incidents, minimise false negatives. For correlational or causal claims, calibrate both error types.

## Automated Transcript Analysis for Detecting Flaws in Agentic Benchmarks (Mohl et al., 2026)

- Use LLM scanners as triage, with humans verifying flags. Scanner false positives were common, often because scanners lacked benchmark-design context; for instance, packages in CORE-Bench are intentionally not pre-installed.
- Use a 0–3 severity rubric and measure agreement with quadratic-weighted kappa. If validation over-samples flagged transcripts, correct the metrics with inverse-probability (Horvitz–Thompson) weighting.
- Answer format ambiguity in exact-match scorers produced spurious failures. Specify units, precision and output schema.

## Machine Psychology (Hagendorff et al., 2024)

- Compare several scoring methods to check that effects do not depend on one of them.
- Direct probability measurement can give more signal than having the model pick a choice.
- For verbose outputs, have the model put its final answer after a delimiter such as "####". Score that answer with an LLM judge, falling back to manual rating.
- Stop sequences and token limits make outputs easier to classify but unduly constrain behaviour.

## Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena (Zheng et al., 2023)

- Choose among three judge formats:
  - pairwise, which is sensitive but scales quadratically with the number of models;
  - single-answer 1–10 grading, which is scalable and tracked pairwise GPT-4 well, but whose absolute scores may drift if the judge model changes;
  - reference-guided grading, for math and reasoning.
- For questions with correct answers, give the judge a reference solution that was generated independently. Asking the judge to work the problem itself first did not stop it copying a candidate's errors.
- For multi-turn grading, put each full conversation in one prompt and tell the judge which turn to score. Splitting turns across prompts made the judge confuse which answer was which.

## Are Emergent Abilities of Large Language Models a Mirage? (Schaeffer et al., 2023)

- Treat task and metric as separate design choices. Report at least one continuous or linear metric (edit distance, Brier score, log-likelihood) alongside exact match or multiple-choice grade.
- Before reading curve shape, check whether the metric is a step function or an all-or-nothing product over tokens or items.
- ROUGE-L-Sum also behaves sharply in the authors' simulation, so "partial-credit" metrics are not automatically linear.

## Validating LLM-as-a-Judge Systems under Rating Indeterminacy (Guerdan et al., 2025)

- Where possible, fully specify the rating task with Maybe/Tie options that have clear definitions.
- Otherwise, elicit "select all that could reasonably apply" ratings from both humans and judges, and score agreement with a continuous multi-label metric such as MSE.
- If only forced-choice labels exist, collect a small paired forced-choice/response-set sample to estimate the translation matrix. Failing that, run a sensitivity analysis over β.
- Categorical metrics (Hit Rate, Cohen's κ, Krippendorff's α) perform worst. Among forced-choice metrics, distributional ones do better.

## The 'Problem' of Human Label Variation: On Ground Truth in Data, Modeling and Evaluation (Plank, 2022)

- When items have genuine disagreement, add soft-label metrics alongside accuracy. These compare model output to the human label distribution:
  - cross-entropy;
  - KL or Jensen–Shannon divergence;
  - entropy correlation, i.e. Pearson correlation between human and model per-item entropy.
- Other options are scoring against individual annotators, or reporting F1 on splits by agreement level, annotator cluster, item difficulty (label entropy) or annotator-uncertainty flags.
- Keep and release annotator-level labels and metadata (annotator IDs, uncertainty flags, rationales, timing), so that alternative scoring is possible later.

## Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design or: How I learned to start worrying about prompt formatting (Sclar et al., 2024)

- The choice of metric changes the measured sensitivity. Exact prefix matching gives larger spreads, with medians of 12–28 points, than probability ranking.
- Much of the failure under prefix matching is degeneration, where the model gives no valid option. Accuracy correlates 0.64–0.96 with the rate of valid answers, so track that rate separately.

## Signal and Noise: A Framework for Reducing Uncertainty in Language Model Evaluation (Heineman et al., 2025)

- For hard tasks where small models sit near chance, use a continuous metric: BPB of the correct answer rather than accuracy or exact match.
- This matters most for generative math and code tasks.

## Are We Learning Yet? A Meta Review of Evaluation Failures Across Machine Learning (Liao et al., 2021)

- Pin down the metric implementation. Unreported BLEU settings such as tokenisation and lowercasing can shift scores by 1.8, while a leaderboard gap was 0.14. Resizing bugs in common libraries change FID scores.
- Check whether the metric rewards what matters. F1, Recall@K and NMI ignore separation between classes, and NMI rises with the number of classes regardless of model quality.
- Proxy metrics can contradict the gold standard: human rankings of translations sometimes reverse the BLEU ordering.
