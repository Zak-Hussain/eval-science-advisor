# Measuring what Matters: Construct Validity in Large Language Model Benchmarks (Bean et al., 2025)

**What kind of evidence:** Systematic review of 445 LLM benchmark papers (ICML/ICLR/NeurIPS 2018–2024, ACL/NAACL/EMNLP 2020–2024), coded by 29 experts, plus an eight-part best-practice checklist.

**Key claims:**
- 78.2% of benchmarks define their phenomenon. Of those definitions, 47.8% concern contested concepts with many possible definitions or none. 61.2% treat the phenomenon as a composite of sub-abilities.
- Convenience sampling is common: 12.3% of benchmarks use only readily available datasets and 27.0% use them in part. Only 17.1% use any random sampling, and fewer than 10% use complete real-world tasks.
- Exact match dominates scoring: 81.3% use it at least partly and 40.7% use nothing else. LLM-as-judge appears in 17.1% and human ratings in 13.0%.
- Only 16.0% of benchmarks report uncertainty estimates or statistical tests when comparing models.
- Only 53.4% present any evidence for their benchmark's construct validity. Nearly all papers are weak in at least one area.

**What the advisor should take from it:**

*constructs:*
- Write a precise, operational definition and state its scope, including what is excluded.
- For contested concepts, a negative definition can set boundaries. The paper's example is that repeating memorised answers is not reasoning.
- If the construct has sub-components, measure and report them separately.

*validity:*
- Lay out the full chain of reasoning: phenomenon → task → item selection → implementation → claim. Justify each link.
- Control for confounding abilities such as output-format compliance, complex instructions and background world knowledge. Possible methods include baselines on the confounding subtask alone, or allowing retries.
- Treat contamination as a validity threat. Check items at creation, keep a held-out set and consider canary strings. Reused datasets raise contamination risk; when you reuse one, document the changes and compare results with the original.
- Use error analysis as validity evidence. Failures should reflect the target construct, not confounders.

*scoring:*
- Validate any LLM-based answer extractor or parser for accuracy, consistency and bias.
- Report sample size, statistical power and uncertainty for primary scores.
- For subjective labels, report rater demographics and the distribution of ratings, not a single aggregate.

*generalization:*
- Sample items so they represent the task space, using random or stratified sampling rather than convenience. Example: calculator-free exams such as AIME use easy numbers, so they will not predict performance on large-number arithmetic.
- Test known sensitivities, such as rephrasings and input permutations.
- Compare results against more realistic settings and against benchmarks of similar constructs, to establish convergent and discriminant validity.

**Caveats:**
- Inter-rater agreement was only moderate: mean Brennan–Prediger kappa 0.524 across 30 categorical items on 46 double-coded papers. It was lowest for sampling method and ecological validity, so those percentages are the least certain.
- Initial screening used GPT-4o mini (F1 84% on 50 papers), so some relevant papers may have been missed. Industry-released and domain-venue benchmarks are not covered.
- The recommendations come from expert synthesis rather than tested interventions. Some reported percentages are inconsistent with each other (for example, the share using random sampling).

**Category changes:** added generalization: the review substantially addresses representative sampling, ecological realism and comparison with real-world settings.