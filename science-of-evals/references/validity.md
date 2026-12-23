<!-- Built by pipeline/distill.py from sources/notes/. Edit the notes, not this file. -->
# validity

## Position: Evaluating Generative AI Systems Is a Social Science Measurement Challenge (Wallach et al., 2025)

- Use face, content and consequential validity to probe the concept itself. Use all seven lenses for instruments and measurements.
- Report evidence both for and against validity. Raise the bar of evidence for high-stakes uses.
- A failed predictive or hypothesis check can stem from systematization issues, operationalization issues, or both. Check against an alternative instrument for the same concept to tell these apart.

## Measuring What AI Systems Might Do: Towards A Measurement Science in AI (Voudouris et al., 2026)

- An eval needs a defensible link between the items and the disposition. Flag confounds that move scores without reflecting the target: prompt phrasing, response format, instruction-following, output parsing and contamination.

## What Is It for a Machine Learning Model to Have a Capability? (Harding & Sharadin, 2024)

- Use rejection sampling with a pre-registered test: discard outputs not explained as attempts at φ, then judge reliability on what remains. If few outputs remain, the evidence is weak.
- Probe for coincidence with perturbations that separate φ from rival explanations, such as unseen items to test for contamination or heuristic-breaking items in the style of McCoy et al.
- Check ecological validity. Query distributions and perturbations should match the deployment setting.

## AI and the Everything in the Whole Wide World Benchmark (Raji et al., 2021)

- Check whether the claims made from a score exceed what the dataset's design supports. Claims often grow through community use and marketing beyond what the creators intended.
- Document the dataset's perspective, its sources and the labelling choices. Treat undisclosed subjectivity as a threat to validity.
- To probe the claims, add designed test suites, adversarial minimal pairs, ablations and error analysis.

## Propensity Inference: Environmental Contributors to LLM Behaviour (Järviniemi et al., 2026)

- The authors argue their safeguards address construct validity but not ecological validity.
- Audit how ambiguous each environment's target behaviour is. Confusion, clarification-seeking or failure to read the inputs can be scored as unsanctioned behaviour, and this can drive headline results.
- Check the evaluation's internal mechanics, such as whether the model actually believes the efficacy manipulation and how well an LLM judge agrees with humans.

## Measurement to Meaning: A Validity-Centered Framework for AI Evaluation (Salaudeen et al., 2025)

- Write the intended claim first. Then classify its object as a criterion or a construct, and check whether the measurement *is* that object.
- Use the paper's per-claim "report card" (claims × five validity forms, rated reasonable / caution / insufficient) to audit benchmark use.
- Consequential validity is part of the argument. Examples include overgeneralising from high scores and teaching to the test. Benchmarks used as EU AI Act risk thresholds also raise stakes.
- Scale the evidence bar to how severe the potential harm is. Document go/no-go decisions and the remaining validity gaps.

## Measuring what Matters: Construct Validity in Large Language Model Benchmarks (Bean et al., 2025)

- Lay out the full chain of reasoning: phenomenon → task → item selection → implementation → claim. Justify each link.
- Control for confounding abilities such as output-format compliance, complex instructions and background world knowledge. Possible methods include baselines on the confounding subtask alone, or allowing retries.
- Treat contamination as a validity threat. Check items at creation, keep a held-out set and consider canary strings. Reused datasets raise contamination risk; when you reuse one, document the changes and compare results with the original.
- Use error analysis as validity evidence. Failures should reflect the target construct, not confounders.

## Benchmark Data Contamination of Large Language Models: A Survey (Xu et al., 2024)

- Treat contamination as a graded threat, not a yes/no. Ask which level could plausibly have leaked. Label-level checks say nothing about semantic or information-level exposure.
- A clean n-gram result is weak evidence. Combine detection families:
  - matching-based: corpus inspection, membership inference such as masked-option guessing or quizzes with perturbed variants;
  - comparison-based: perplexity, output distribution, canonical-vs-shuffled ordering tests, performance before vs after the training cutoff.
- Score drops on regenerated or post-cutoff items are useful evidence for a validity argument. Chronological analysis needs items with reliable release dates.
- Mitigation options each have trade-offs:
  - Private or encrypted benchmarks require trusting the custodians.
  - Dynamic benchmarks stay fresh only until they are scraped, and lose comparability across rounds.
  - No mitigation removes semantic-level or secondary contamination via AI-generated content.

## Building strong safety evaluations (Anthropic, 2026)

- Match the design to the claim. Observational comparisons cannot support causal claims; those need single-variable manipulations.
- Guard against contamination by using post-cutoff or self-generated data.
- Close reward-hacking paths, such as discoverable answers or graders that can be satisfied without doing the task.
- Calibrate difficulty, since evals that are too easy or too hard leave no room to see differences. When a task saturates, harden it in construct-preserving ways rather than adding trick questions.

## Establishing Best Practices for Building Rigorous Agentic Benchmarks (Zhu et al., 2025)

- Audit both links separately: capability→task success, and task success→grade.
- Run trivial baselines (do-nothing, answer-spamming) and an oracle solver. Treat a high trivial score, or an "always passes" target, as evidence of a shortcut or bug.
- Isolate the agent from ground truth and tests, and clear state between tasks. KernelBench leaked reference results through GPU memory.
- Freeze environments rather than depending on live websites, and report the intended construct and the evaluation subject (model or agent framework).

## Log analysis is necessary for credible evaluation of AI agents (Kirgis et al., 2026)

- Read samples of logs before trusting a score. Look for shortcuts and answer leakage, which inflate scores, and for environment or grader artifacts, which deflate them.
- Compute how often a behaviour occurs separately for passed and failed tasks. Reward hacking found only in failed runs does not inflate the score.
- If a failure-mode rubric fires more often on successes, suspect the rubric or a hidden validity problem.

## Automated Transcript Analysis for Detecting Flaws in Agentic Benchmarks (Mohl et al., 2026)

- Read transcripts, not just code. Leakage through prompts, repo history, environment files or memorised secrets often appears only in agent behaviour.
- Expect tasks to be passable without the target capability. Check for:
  - prompts that describe the gold solution
  - small answer spaces
  - environment-setup failures that dominate the failure reasons (CORE-Bench medium)
- Treat apparent training-data recall as a contamination signal needing human judgement. One example: an agent used a publicly known hardcoded key in CVE-Bench.

## We Need A 'Science of Evals' (Hobbhahn et al., 2024)

- Get conceptual clarity on the target before building items. Red-team the definition for edge cases so the eval does not overfit to salient proxies (example: violent language vs subtler forms of violence).
- State whether the eval targets worst-case or average-case behaviour.
- Check for bias and leakage. A cited example: choosing few-shot examples using a validation set overestimates ability.

## Machine Psychology (Hagendorff et al., 2024)

- Ask whether behaviour Y really implies construct X. Design controls so that shortcuts cannot produce Y.
- Avoid contamination: keep the task structure but change the wording, agents, orders and actions. Procedurally generated tasks are less exposed to contamination.

## Stress-Testing Capability Elicitation With Password-Locked Models (Greenblatt et al., 2024)

- A low score under prompting does not show a capability is absent. Sandbagging or locking can hide it, so dangerous-capability claims need elicitation stress-tests as evidence.
- Elicitation can fail to reach the ceiling when the model cannot imitate the demos well (code critiques). An observed plateau may therefore reflect the demonstrations rather than the model.

## Guidelines for capability elicitation (METR, 2024)

- Treat these as red flags:
  - a task scoring far above tasks of similar difficulty
  - very high run-to-run variance (e.g. 0, 9, 1, 2, 0, 8 on a 10-point task)
  - low success on easy tasks or nonzero success on very hard ones (expect a reversed sigmoid over difficulty)
  - a dev score much higher than the test score, which suggests overfitting
- If re-runs or exclusions lower the total score, treat that as evidence of gaming.
- Make failure handling auditable. Every failed test run needs a written explanation of why it failed and why it was not patched.
- Guard against spurious successes, while limiting the evaluator's discretion to declare them. Alter and re-run a task only for a clear spec-deviating bug, or when a re-run human baseline shows the task has become easier.
- The report should attest that no known easy improvement exists and that the safety margin is adequate. Ideally both are checked later by another team or against future performance.

## Large Language Models Often Know When They Are Being Evaluated (Needham et al., 2025)

- Results from evals that a model can identify, including their purpose, give weaker evidence about deployment behaviour. For example, a model that recognises a sycophancy test may answer less sycophantically.
- Any awareness benchmark needs diverse real-deployment controls. Otherwise discrimination may reflect superficial dataset differences rather than awareness.
- Public benchmarks invite recognition through memorisation. Inference: novel or private items reduce this route.

## Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena (Zheng et al., 2023)

- Report judge–human agreement next to the human–human baseline, and separately with and without ties. In the paper, agreement including ties is only 60–70%.
- Agreement is weakest exactly where it matters most: close comparisons. Headline agreement figures therefore overstate how well the judge resolves fine-grained rankings (inference).
- Use preference benchmarks alongside capability benchmarks. Table 8 shows they can diverge, for example a small style-focused fine-tune raised MT-bench score but not MMLU.

## Are Emergent Abilities of Large Language Models a Mirage? (Schaeffer et al., 2023)

- A sharp jump in a thresholded score does not by itself support a claim that the model changed qualitatively. Re-score the fixed outputs under a different metric as a control.
- Small test sets have resolution of about 1/N. They can make small models look like they have zero ability, so size test sets for the metric you chose.
- With roughly 10^6 task-metric-model triplets in BIG-Bench, some emergence-like curves are expected by chance. The authors flag uncorrected multiple comparisons.

## Validating LLM-as-a-Judge Systems under Rating Indeterminacy (Guerdan et al., 2025)

- High judge–human agreement on forced-choice gold labels does not show that a judge will match human decisions downstream when items are indeterminate. Validate against the downstream use, such as filtering decisions or prevalence/attack-success estimates.
- Leave it to the downstream user to decide how indeterminate items are resolved (via a threshold τ). Sweep τ, because the choice is a policy decision.

## The 'Problem' of Human Label Variation: On Ground Truth in Data, Modeling and Evaluation (Plank, 2022)

- Accuracy against a single gold label can misrepresent model quality. The paper cites HCI audits in which benchmark metrics diverged from real-world performance, a sign of an in-vitro/in-vivo gap.
- Whether a task suits hard or soft evaluation probably depends on the sources of disagreement (task complexity, annotator background, uncertainty). The paper points to a disagreement taxonomy for NLI, but which property calls for which evaluation remains an open question.

## Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design or: How I learned to start worrying about prompt formatting (Sclar et al., 2024)

- Comparing models under one fixed format confounds model differences with format fit. Compare intervals or best-case results per model instead.
- For capability claims, such as theory of mind, and for socially relevant tasks, check robustness to formatting before drawing conclusions. Report the low end of the range for the latter.

## Pervasive Label Errors in Test Sets Destabilize Machine Learning Benchmarks (Northcutt et al., 2021)

- Accuracy against the original labels can partly reward a model for reproducing the annotators' systematic mistakes. Higher-capacity models appear to do this more.
- Report accuracy on corrected labels alongside original accuracy. Inspect the mislabeled subset separately, because aggregate rankings can hide the reversal.
- The authors suggest a held-out set of corrected former errors could help detect overfitting to the benchmark.

## Apparent Psychological Profiles of Large Language Models are Largely a Measurement Artifact (Meyer et al., 2026)

- Published LLM personality and risk profiles from non-orthogonal instruments need re-evaluation. The same caution applies to using LLMs as stand-in participants or raters.
- Behavioral tasks are no safer than self-reports; in this study they fared worse.
- The bias is two-sided (models fall above and below zero) and stable within a model. The authors argue this pattern does not fit sycophancy or social desirability.

## General Scales Unlock AI Evaluation with Explanatory and Predictive Power (Zhou et al., 2025)

- Profile a benchmark's demands before using it. Check that it covers a wide range of levels on the target construct and has near-zero load elsewhere.
- Treat atypicality as a contamination proxy, volume as amalgamation and multiple-choice format as funnelling. Each of these can distort ability estimates in either direction.

## Fluid Language Model Benchmarking (Hofmann et al., 2025)

- IRT scoring improved cross-benchmark rank agreement, which is the paper's proxy for external validity.
- Accuracy can look saturated while ability still separates late checkpoints (OLMo2 on HellaSwag). Check for this before declaring a benchmark exhausted.

## Are We Learning Yet? A Meta Review of Evaluation Failures Across Machine Learning (Liao et al., 2021)

- The paper's frame separates two kinds of validity:
  - Internal validity: is the measurement sound within one dataset+metric?
  - External validity: does it represent the broader task?
- Audit internal validity first: contamination, label leakage, temporal leakage, and whether the test set is large enough to separate models.
- Give baselines equal tuning budgets and backbones, and include simple baselines (linear models, random search). Otherwise gains get misattributed.
- Treat human baselines cautiously. Five ImageNet labellers ranged from 8.1% to 2.7% error, and SQuAD's single-annotator human baseline likely underestimates human ability.
