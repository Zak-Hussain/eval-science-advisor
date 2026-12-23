# We Need A 'Science of Evals' (Hobbhahn et al., 2024)

**What kind of evidence:** Position paper (Apollo Research blog post). It argues from cited literature and an aviation analogy and reports no new experiments.

**Key claims:**
- Evals now feed high-stakes decisions such as Responsible Scaling Policies and possibly future law, but the field is too immature to withstand that scrutiny. Under current practice, evals are "more an art than a science."
- LM results are highly sensitive to prompt formatting:
  - A cited study found gaps of up to 76 accuracy points from subtle few-shot format changes.
  - Anthropic reports about 5 percentage points from changes like (A)→(1) or adding a space.
- Elicitation keeps improving (chain-of-thought, self-consistency, Medprompt), so negative results about maximal capability are fragile. The Gemini Ultra vs GPT-4 rankings on MMLU flipped depending on the inference technique used.
- A mature eval field should be able to state:
  - what is measured;
  - how much of the input space is covered;
  - robustness out of distribution;
  - replicability;
  - statistical guarantees (e.g. a bad outcome less likely than 1 in 10,000);
  - predictive accuracy for future systems.
- Two core open questions: are we measuring the right quantity, and can we trust the results?

**What the advisor should take from it:**

*elicitation:*
- If an eval claims an upper bound on capability, use strong, current elicitation methods. Treat a negative result as provisional, since it may be invalidated by a better technique.
- Report which elicitation method was used and compare across methods (prompting vs fine-tuning). The paper proposes studying the gaps between methods systematically, "akin to scaling laws."
- Suggested metric: the optimization power needed to elicit a behaviour, e.g. FLOP to first occurrence.

*validity:*
- Get conceptual clarity on the target before building items. Red-team the definition for edge cases so the eval does not overfit to salient proxies (example: violent language vs subtler forms of violence).
- State whether the eval targets worst-case or average-case behaviour.
- Check for bias and leakage. A cited example: choosing few-shot examples using a validation set overestimates ability.

*reliability:*
- Evaluate across diverse paraphrases and formats, never a single prompt.
- Test whether multiple-choice vs generative framing changes the result.
- Aim for consistent results across reruns.
- Apply hypothesis testing and power analysis. The paper suggests borrowing stringent thresholds from other sciences, such as physics' 5 sigma.

*generalization:*
- Quantify coverage at several levels: rewordings of an item, and entirely different questions about the same property.
- Seek statements that carry explicit statistical guarantees under normal use. Also assess how well results on current models predict future systems.

**Caveats:**
- This is an agenda and a call to action, with no new data. The research questions are framed as preliminary, and the authors say their literature list is not exhaustive.
- The aviation maturation timeline is an analogy, not evidence.
- The prompt-sensitivity numbers come from cited work, and some come from older open-source models.

**Category changes:**
- Added reliability: prompt and format sensitivity and replicability are central to the argument.
- Added generalization: coverage, statistical guarantees and prediction of future models are explicit desiderata.