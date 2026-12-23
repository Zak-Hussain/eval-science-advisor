# Stress-Testing Capability Elicitation With Password-Locked Models (Greenblatt et al., 2024)

**What kind of evidence:** Empirical methods paper. It builds model organisms with known hidden capabilities and uses them to test fine-tuning-based elicitation.

**Key claims:**
- The authors train password-locked models to imitate a weaker model unless a password is present. Supervised fine-tuning (SFT) on high-quality demonstrations then recovers near-ceiling performance with very few examples: often a single demonstration for long-generation tasks (code, MATH). MMLU without chain-of-thought needs a few hundred.
- SFT on demonstrations from an intermediate model (Llama7B) beats that model's own score but stays well below the locked model's true ceiling.
- Unlocking generalizes across domains. Demonstrations from one MATH category, one difficulty level, one MMLU group, or code alone raise performance on other domains, even when each domain has its own password. MMLU generalization varies by domain.
- RL-style elicitation (expert iteration, iterated DPO) using only correctness rewards recovers most performance on code and critiques. It fails when the weak policy rarely produces correct answers (e.g., Pythia-1B on MATH, or a fixed random policy).
- In a toy function-composition task, models locked from scratch need 2–4x more demonstrations to unlock than models locked via fine-tuning, but they still unlock with small data.
- As a sanity check, fine-tuning on the weak model's own samples slightly raised correctness on 2 of 4 tasks. This spurious unlocking effect is small relative to the main effects.

**What the advisor should take from it:**

*elicitation:*
- Prefer fine-tuning on a handful of high-quality demonstrations over prompting alone. Even narrow-domain demos can unlock broadly.
- If you elicit using demonstrations from a weaker model, treat the result as a lower bound. The paper explicitly says this weakens evaluations that fine-tune on an earlier model's outputs.
- RL without demonstrations is viable only if the starting policy sometimes succeeds. Brief SFT on intermediate-quality samples before RL helped.
- Password-locked models are a reusable testbed: insert a known hidden capability, then measure how much each elicitation method recovers.

*validity:*
- A low score under prompting does not show a capability is absent. Sandbagging or locking can hide it, so dangerous-capability claims need elicitation stress-tests as evidence.
- Elicitation can fail to reach the ceiling when the model cannot imitate the demos well (code critiques). An observed plateau may therefore reflect the demonstrations rather than the model.

*constructs:*
- The paper distinguishes a model *exhibiting* a capability from *possessing* it. A model possesses a capability if some "reasonable" prompt elicits it, meaning one that does not itself supply the capability. A capability is *hidden* when the evaluating party does not know such a prompt.

**Caveats:**
- The authors list several disanalogies. Locking is a simple conditional policy. The strong behaviour may be unusually salient. The weak policy was trained to imitate the strong one, which gives RL a signal natural settings may lack. The authors warn the results may be overoptimistic about elicitation.
- The setup does not model deliberate adversarial hiding, such as anti-fine-tuning defences. Most experiments use only 7B-scale pretrained models, and from-scratch locking was tested only on a toy task.
- The method covers capabilities reachable by prompting, not gains from tools, scaffolds, or large fine-tuning runs.

**Category changes:** Added validity (sandbagging as a threat to capability claims) and constructs (the possess/exhibit/hidden definitions).