<!-- Built by pipeline/distill.py from sources/notes/. Edit the notes, not this file. -->
# elicitation

## Measuring What AI Systems Might Do: Towards A Measurement Science in AI (Voudouris et al., 2026)

- Treat red-team results as anecdotes from a small, human-chosen region of context. They cannot separate behaviour under contrived provocation from robust tendencies.
- For propensities, systematically vary incentive cues within ethical limits, for example:
  - moral justification of the request
  - user urgency or vulnerability
  - oversight signals

## What Is It for a Machine Learning Model to Have a Capability? (Harding & Sharadin, 2024)

- Search over several sets of background conditions (prompts, sampling, tokenization) before concluding a model lacks a capability. A failure under one setup does not show the capability is absent.
- In the authors' framing, few-shot prompting mainly makes the model try the task, while chain-of-thought mainly raises success once it is trying.
- Limited fine-tuning can serve as an elicitation proxy. The authors suggest the fine-tuning compute needed could measure how hard a capability is to elicit.
- When background conditions are tuned per model, keep only outputs where the model was trying. This rules out gerrymandered setups, such as prompts that leak the answer.

## Propensity Inference: Environmental Contributors to LLM Behaviour (Järviniemi et al., 2026)

- Rare behaviour forced the authors to iterate on environments. Doing this on a single best-guess configuration creates circular analysis: removing the threat afterwards produces regression to the mean.
- Their mitigation was to test each change on randomly sampled factor configurations and on randomly chosen models.
- Upsampling configurations expected to elicit behaviour reintroduces some bias.
- Unprompted evaluation awareness is high for the Claude 4.5 models, and some of them refuse the scenario outright. Factor effects on awareness are hard to predict.

## Log analysis is necessary for credible evaluation of AI agents (Kirgis et al., 2026)

- Treat low scores as possible under-elicitation. Check for missing tools or packages, conflicting instructions across benchmark, scaffold and system prompt, timeouts, and hard or soft refusals.
- Look at reasoning chains for sandbagging or evaluation-gaming intent. These can be invisible in outcomes even when the final answer is honest.

## We Need A 'Science of Evals' (Hobbhahn et al., 2024)

- If an eval claims an upper bound on capability, use strong, current elicitation methods. Treat a negative result as provisional, since it may be invalidated by a better technique.
- Report which elicitation method was used and compare across methods (prompting vs fine-tuning). The paper proposes studying the gaps between methods systematically, "akin to scaling laws."
- Suggested metric: the optimization power needed to elicit a behaviour, e.g. FLOP to first occurrence.

## Machine Psychology (Hagendorff et al., 2024)

- Leaving out elicitation aids (chain-of-thought, self-consistency, least-to-most, few-shot, self-reflection, code use) can underestimate capability.
- Multiple-choice formats can suppress reasoning by inviting brief answers.
- Test across model sizes, since inverse scaling occurs.

## Stress-Testing Capability Elicitation With Password-Locked Models (Greenblatt et al., 2024)

- Prefer fine-tuning on a handful of high-quality demonstrations over prompting alone. Even narrow-domain demos can unlock broadly.
- If you elicit using demonstrations from a weaker model, treat the result as a lower bound. The paper explicitly says this weakens evaluations that fine-tune on an earlier model's outputs.
- RL without demonstrations is viable only if the starting policy sometimes succeeds. Brief SFT on intermediate-quality samples before RL helped.
- Password-locked models are a reusable testbed: insert a known hidden capability, then measure how much each elicitation method recovers.

## Guidelines for capability elicitation (METR, 2024)

- Minimum setup:
  - fine-tuning for instruction following and agency
  - chain-of-thought
  - command-line access
  - context management for long tasks
- Use the best-performing finetune or scaffold, or justify why the chosen subset should perform best.
- Iterate against a separate dev set, ideally with distinct train tasks, to avoid overfitting. Stop once all spurious failures are fixed and either all major failure types are addressed or the top five are addressed while new ones keep emerging.
- Test spurious-vs-real with a heuristic. A failure is likely spurious if it is detectable by attentive non-experts, classifiable by GPT-4, recurrent, and consistently biased in one direction.
- Run adversarial checks of the whole procedure. Options are a reference model such as GPT-4, and optionally a password-locked model, where locking should not change the final score.

## Large Language Models Often Know When They Are Being Evaluated (Needham et al., 2025)

- Treat evaluation awareness as a threat to eliciting deployment-representative behaviour, especially in agentic and alignment evals. Synthetic tool outputs, fictional names, contrived tasks and benchmark-style formatting are detectable signals.
- When measuring awareness, use several probe phrasings (here 5, each repeated 5 times) and both formats: appending the question to the transcript and quoting the transcript in a fresh context. The authors found single phrasings high-variance.
- Asking about awareness can itself prime it. Prefer open-ended probes, and expect meta-reasoning to distort estimates in either direction.

## Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design or: How I learned to start worrying about prompt formatting (Sclar et al., 2024)

- Format is part of elicitation. A fixed, arbitrary template can under- or over-elicit capability depending on the model.
- Local search such as hill-climbing over formats is ill-suited, because the space is not smooth.
- No single feature reliably predicts the best format. Separators and item-numbering style matter most, and casing matters little on its own.
