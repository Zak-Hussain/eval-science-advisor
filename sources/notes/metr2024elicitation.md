# Guidelines for capability elicitation (METR et al., 2024)

**What kind of evidence:** Methods/guidance document. It rests on the authors' qualitative experience and has not been validated empirically. The source text names no individual authors; attribution to METR and the year 2024 are my inference.

**Key claims:**
- An eval should measure the capabilities reachable with plausible post-training enhancement, not the model as-is. The reasons given are fine-tuning or theft threat models, users probing with many approaches, and models tweaked to fail specific eval tasks.
- Evaluators can estimate what moderate elicitation would reach without doing all of it. They do basic elicitation, then sort the remaining failures into three types:
  - **Spurious:** easily fixed, and the fix carries across task distributions.
  - **Real:** no obvious fix.
  - **Tradeoffs:** fixable locally, but the fix may hurt other distributions.
- Each type is handled differently at test time:
  - Spurious failures are always fixed, patched or counted as successes.
  - Real failures are worked on against the dev set only, and remaining test failures stand.
  - Tradeoffs are either patched like spurious failures, or fixed on the dev set (at least the top five failure types) and then treated as real.
- Bugs in agent, task or infrastructure are always spurious. Ethical refusals, "laziness", premature giving up and wrong assumptions about the task context are typically spurious dispositions.
- Memorization claims need specific evidence. A high score relative to other tasks is not sufficient on its own.

**What the advisor should take from it:**

*elicitation:*
- Minimum setup:
  - fine-tuning for instruction following and agency
  - chain-of-thought
  - command-line access
  - context management for long tasks
- Use the best-performing finetune or scaffold, or justify why the chosen subset should perform best.
- Iterate against a separate dev set, ideally with distinct train tasks, to avoid overfitting. Stop once all spurious failures are fixed and either all major failure types are addressed or the top five are addressed while new ones keep emerging.
- Test spurious-vs-real with a heuristic. A failure is likely spurious if it is detectable by attentive non-experts, classifiable by GPT-4, recurrent, and consistently biased in one direction.
- Run adversarial checks of the whole procedure. Options are a reference model such as GPT-4, and optionally a password-locked model, where locking should not change the final score.

*validity:*
- Treat these as red flags:
  - a task scoring far above tasks of similar difficulty
  - very high run-to-run variance (e.g. 0, 9, 1, 2, 0, 8 on a 10-point task)
  - low success on easy tasks or nonzero success on very hard ones (expect a reversed sigmoid over difficulty)
  - a dev score much higher than the test score, which suggests overfitting
- If re-runs or exclusions lower the total score, treat that as evidence of gaming.
- Make failure handling auditable. Every failed test run needs a written explanation of why it failed and why it was not patched.
- Guard against spurious successes, while limiting the evaluator's discretion to declare them. Alter and re-run a task only for a clear spec-deviating bug, or when a re-run human baseline shows the task has become easier.
- The report should attest that no known easy improvement exists and that the safety margin is adequate. Ideally both are checked later by another team or against future performance.

**Caveats:**
- The authors say they have not run a full evaluation with this method. They also have not confirmed that the three failure types form natural clusters, and call the guidance informed guesses.
- The reference-model score target is unspecified (the authors left it as a placeholder), and the treatment of aggregation metrics is admittedly incomplete.

**Category changes:** Added validity, because the paper substantially covers red flags, gaming, memorization and contamination, spurious successes, and attestation.