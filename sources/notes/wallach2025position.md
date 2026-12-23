# Position: Evaluating Generative AI Systems Is a Social Science Measurement Challenge (Wallach et al., 2025)

**What kind of evidence:** Position paper. It proposes a framework adapted from social science measurement theory and illustrates it with hypothetical and literature-based examples. It reports no new empirical data.

**Key claims:**
- ML evals usually jump straight from a vague background concept to an instrument. Adapting Adcock & Collier, the paper argues for four levels kept distinct: background concept, systematized concept, instruments, measurements. These are linked by systematization, operationalization, application and interrogation.
- Without an explicit systematized concept, it is unclear what is being measured, and the lenses of validity are not well defined. StereoSet and CrowS-Pairs are cited as examples. Their crowdworkers had to rely on their own, possibly conflicting readings of "stereotype".
- Following Messick, validity is a single, context-dependent judgement about whether evidence supports particular interpretations and uses. It must therefore be re-examined whenever an instrument moves to a new context.
- The paper recommends seven lenses: face, content (substantive and structural), convergent, discriminant, predictive, hypothesis and consequential validity.
- Reporting human–LLM agreement as judge "accuracy" treats human labels as ground truth. That is unjustified unless the humans' labels have been shown to align with the systematized concept.
- Memorization case study: interrogation of face validity led the field to judge 10-token matches too short to rule out chance, and 50 tokens became the norm. Comparing extraction rates against unseen test data serves as a discriminant check.

**What the advisor should take from it:**

*constructs:*
- Write down the systematized concept before building items. It should state the constituent concepts, the observable phenomena, and how they relate to the concept, including whether those relations are definitional or causal.
- Involve affected stakeholders in systematization, and publish the systematized concept alongside the results so that apples-to-oranges comparisons are visible.
- Choose the operational target to fit the claim. In the memorization example, regurgitation suits claims about typical use and extraction suits claims about adversarial use.

*validity:*
- Use face, content and consequential validity to probe the concept itself. Use all seven lenses for instruments and measurements.
- Report evidence both for and against validity. Raise the bar of evidence for high-stakes uses.
- A failed predictive or hypothesis check can stem from systematization issues, operationalization issues, or both. Check against an alternative instrument for the same concept to tell these apart.

*scoring:*
- Aggregation functions must mirror the concept's structure. In the stereotyping example, any one pattern makes an output stereotyping, so take the maximum over indicators rather than the sum, then average across outputs.
- Give judge LLMs guidelines at the level of indicators, derived from the systematized concept, rather than high-level few-shot prompts.
- Before treating human annotators as a reference, have the people who systematized the concept check those annotations. Iterate the guidelines until they align, and only then compute judge–human agreement.

**Caveats:**
- The examples are mostly hypothetical, and the paper does not show empirically that adopting the framework improves evals.
- There is an internal inconsistency on which three lenses best inform conceptual debates. The main text names consequential validity, while Appendix B names convergent validity.
- The authors acknowledge the framework is an ideal and resource-intensive, and endorse partial adoption scaled to the stakes.

**Category changes:** added scoring: the paper gives substantive guidance on LLM judges, human annotation and aggregation functions.