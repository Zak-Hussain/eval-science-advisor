# What Is It for a Machine Learning Model to Have a Capability? (Harding et al., 2024)

**What kind of evidence:** Conceptual and philosophical analysis (theory), illustrated with LLM examples and existing empirical ML studies; no new experiments.

**Key claims:**
- A model has a capability to φ (under a fixed operationalisation) if some set of background conditions exists in which this holds reliably across queries: when the output is best explained as directed at φ (the model is "trying"), the model succeeds. The authors call this CAMA, the conditional analysis of model abilities.
- The default view among practitioners is that the model reliably succeeds under some conditions. This fails because success can be coincidental, for example through memorisation, surface heuristics, or instructions that happen to produce the right answer.
- "Trying" can be tested by behaviour. The output should change under perturbations relevant to the task and stay the same under irrelevant ones, such as rewording.
- Tokenizers, sampling, prompts, filters and other scaffolding are background conditions, not part of the model. A scaffold held fixed across all evaluations can be treated as part of the model.
- RLHF mostly lowers how often a model tries harmful behaviours. It leaves the conditional capability intact, which is why jailbreaks and fine-tuning recover the behaviour.
- Fair comparison between models may need different background conditions for each model, including prompts specific to that model.

**What the advisor should take from it:**

*constructs:*
- Keep three things apart: competence (whether the model has the capability), performance (whether it shows it under particular conditions), and propensity (how often it tries). Report propensity separately when deployment behaviour matters.
- Separate generic abilities from deployment-specific ones. A perfect content filter masks the ability without removing it, and a contaminated model may have the ability only in deployments where every query is already seen.
- Define what a query is separately from what a prompt is. A prompting strategy maps queries to model inputs.

*elicitation:*
- Search over several sets of background conditions (prompts, sampling, tokenization) before concluding a model lacks a capability. A failure under one setup does not show the capability is absent.
- In the authors' framing, few-shot prompting mainly makes the model try the task, while chain-of-thought mainly raises success once it is trying.
- Limited fine-tuning can serve as an elicitation proxy. The authors suggest the fine-tuning compute needed could measure how hard a capability is to elicit.
- When background conditions are tuned per model, keep only outputs where the model was trying. This rules out gerrymandered setups, such as prompts that leak the answer.

*validity:*
- Use rejection sampling with a pre-registered test: discard outputs not explained as attempts at φ, then judge reliability on what remains. If few outputs remain, the evidence is weak.
- Probe for coincidence with perturbations that separate φ from rival explanations, such as unseen items to test for contamination or heuristic-breaking items in the style of McCoy et al.
- Check ecological validity. Query distributions and perturbations should match the deployment setting.

**Caveats:**
- The behavioural test cannot separate capabilities that act the same under all conditions. For some tasks, every perturbation is relevant to the task. The authors suggest interpretability may be needed in these cases.
- The paper gives no empirical validation of the protocol, and thresholds for "reliable" are left to depend on the capability.
- A perfectly RLHF-suppressed model is an acknowledged counterexample. The authors offer a patch from the philosophy literature but do not develop it.

**Category changes:** Added validity, because coincidence, contamination, construct validity and ecological validity are central to the paper.