# Machine Psychology (Hagendorff et al., 2024)

**What kind of evidence:** Position paper and narrative review with methodological recommendations; no new experiments.

**Key claims:**
- Behavioural, psychology-style experiments on LLM inputs and outputs complement mechanistic interpretability. They scale with model size and work on closed models.
- The most transferable tradition is hypothesis-driven experimentation, not self-report. Stimuli are designed so that construct X predicts behaviour Y and its absence predicts behaviour Z, with controls ruling out other explanations for Y.
- Self-report measures (personality, morality, clinical traits) are highly sensitive to prompting. Their results describe a specific prompt-plus-model setup, not the LLM in general.
- Human-like heuristics and biases seen in earlier models have largely vanished in newer ones. This may reflect stronger reasoning or leakage of classic stimuli into training data.
- Many existing studies reuse published psychology prompts verbatim, use small convenience samples of prompts, or both.

**What the advisor should take from it:**

*constructs:*
- Frame each item as a test of a named construct (e.g. theory of mind, compositionality), not as an accuracy target.
- Apply the performance–competence distinction: failure on a task does not prove the construct is absent.
- Treat persona or self-report results as measures of steerability under a given prompt, not as fixed traits.

*validity:*
- Ask whether behaviour Y really implies construct X. Design controls so that shortcuts cannot produce Y.
- Avoid contamination: keep the task structure but change the wording, agents, orders and actions. Procedurally generated tasks are less exposed to contamination.

*elicitation:*
- Leaving out elicitation aids (chain-of-thought, self-consistency, least-to-most, few-shot, self-reflection, code use) can underestimate capability.
- Multiple-choice formats can suppress reasoning by inviting brief answers.
- Test across model sizes, since inverse scaling occurs.

*reliability:*
- Use batteries of varied prompts, not single items, to show that a behaviour recurs systematically.
- Control recency, common-token and majority-label biases. Shuffle answer orders across runs to cover all orderings.
- For exact reproducibility use temperature 0 or a fixed seed, but beware bias in seed choice. Report averages or best-of-K.

*scoring:*
- Compare several scoring methods to check that effects do not depend on one of them.
- Direct probability measurement can give more signal than having the model pick a choice.
- For verbose outputs, have the model put its final answer after a delimiter such as "####". Score that answer with an LLM judge, falling back to manual rating.
- Stop sequences and token limits make outputs easier to classify but unduly constrain behaviour.

**Caveats:**
- The recommendations are drawn from the literature and the authors' judgement. They are not validated empirically in this paper.
- The scope is limited to language-based tests in four areas: heuristics and biases, social interaction, psycholinguistics and learning.
- The "thick description" argument for applying psychological terms to LLMs is philosophical. The authors themselves note the risks of anthropomorphism.

**Category changes:** Added reliability (prompt-variation batteries, response biases, seeds and temperature) and scoring (multiple scoring methods, LLM judges, answer delimiters); kept elicitation, constructs and validity.