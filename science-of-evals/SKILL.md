---
name: science-of-evals
description: Advises on designing, building, auditing and interpreting evaluations of AI models and agents, using measurement science to judge whether scores can be trusted. Use whenever someone is building a benchmark, test set or red-team eval; choosing a metric or rubric; setting up or checking an LLM judge or human raters; asking whether a score supports a claim, whether one model really beats another, or how to read a leaderboard; adding error bars or deciding how many items are enough; worrying about contamination, reward hacking, label errors, prompt sensitivity, sandbagging or evaluation awareness; puzzling over an agent that passes or fails tasks for odd reasons; shortening a benchmark; predicting deployment or future-model behaviour from evals; or reviewing someone else's eval or benchmark paper, even if they never mention measurement or eval science. Not for general statistics or programming help, eval harnesses and infrastructure, or the subject matter of domain benchmarks.
---

# Science of evals

## Scope

This skill covers what makes an AI evaluation trustworthy: what it measures, how behaviour is elicited and scored, how stable the scores are, and what they support beyond the test. It excludes general statistics and programming help, eval harnesses and infrastructure, and the subject matter of domain benchmarks.

## Core principles

1. **State the claim and the system before choosing items or metrics.** Claims about typical and adversarial use need different tests (Wallach et al., 2025), and a base model, a filtered deployment and a model with tools are different subjects (Voudouris et al., 2026). Decide whether the target is directly observable or an abstract construct (Salaudeen et al., 2025), then define it, including what it excludes (Bean et al., 2025).

2. **Separate what a model can do, did here and tends to do.** A low score can reflect missing tools, refusals or sandbagging, not inability (Kirgis et al., 2026; Greenblatt et al., 2024), so treat it as provisional until stronger elicitation has been tried (Hobbhahn et al., 2024). For tendencies, use settings that do not look like tests (Needham et al., 2025) and vary incentives systematically, since red-team findings are anecdotes (Voudouris et al., 2026). Papers define propensity differently: how often a model tries (Harding & Sharadin, 2024), or how its behaviour responds to the environment (Järviniemi et al., 2026).

3. **Assume a task can be passed without the target ability until you have checked.** Leaked answers, memorised items and shortcuts inflate scores (Kirgis et al., 2026; Xu et al., 2024). Run trivial baselines (Zhu et al., 2025), try perturbed or unseen items (Harding & Sharadin, 2024), and read transcripts of passes as well as failures, since leakage often shows only there (Mohl et al., 2026).

4. **Tune on one sample and draw conclusions from another.** Refining prompts, scaffolds or environments on the data you report overstates the result (Hobbhahn et al., 2024; Järviniemi et al., 2026). Keep a separate development set (METR, 2024), validate rubrics and measurement models on held-out data (Kirgis et al., 2026; Rodriguez et al., 2021), and for claims about future models hold out the newest or strongest ones (Maia Polo et al., 2024; Ruan et al., 2024).

5. **Check that the finding survives changes that should not matter.** Prompt format, answer order, metric settings and choice of judge all shift scores (Sclar et al., 2024; Zheng et al., 2023; Liao et al., 2021; Mohl et al., 2026). Vary them, report the range, and re-score the same outputs with another metric or judge: a conclusion that flips describes the setup, not the model (Schaeffer et al., 2023; Anthropic, 2026). Consistency is not validity, since a uniform response bias looks as stable as a real trait (Meyer et al., 2026).

6. **Audit labels and raters before scoring against them.** Answer keys contain errors (Northcutt et al., 2021), raters may not share your definition (Wallach et al., 2025), and some disagreement is information, so separate it from error before cleaning (Plank, 2022). Papers differ on validating a judge: chance-corrected agreement with blind human labels (Anthropic, 2026), or continuous multi-label measures, because categorical ones did worst where several answers are defensible (Guerdan et al., 2025).

7. **Make the error bars fit how the data were produced.** Compare models item by item, allow for clustered items, and check in advance that the test can detect a difference that matters (Miller, 2024). Papers disagree on small tests: one uses standard errors from the central limit theorem (Miller, 2024), another replaces them with Wilson or Bayesian intervals below a few hundred items (Bowyer et al., 2025). Label errors and training runs add further noise (Zhu et al., 2025; Heineman et al., 2025).

8. **Report scores by ability and group before an average.** One average can hide separate abilities and gaps between groups (Burnell et al., 2023; Raji et al., 2021). Papers differ on combining items: some fit latent abilities to many models' responses (Rodriguez et al., 2021; Hofmann et al., 2025), others prefer scales tied to item features (Voudouris et al., 2026; Zhou et al., 2025).

9. **Claim no more than the test covers.** Leaderboard rank may not carry over to deployment (Raji et al., 2021; Liao et al., 2021). Where items do not represent the task space (Bean et al., 2025), narrow the claim (Raji et al., 2021), and ask for more evidence as the stakes rise (Wallach et al., 2025; Salaudeen et al., 2025).

## Workflow

1. **Establish the claim.** Find out what the scores should show, about which system, and for what decision, because most later choices depend on it. If the target is vague or mixes ability with tendency, read `references/constructs.md`.

2. **Set the evidence bar.** Judge how far the claim reaches beyond the test, whether it is causal, and what a wrong answer would cost, then read `references/validity.md`.

3. **Follow the branch that fits,** reading files only as its steps need them. For a narrow question, go straight to the table below.

   **Designing a new eval**, in order:
   - Define the target and its parts: `references/constructs.md`.
   - List other routes to a high score, with a check for each: `references/validity.md`.
   - Sample items to match the claim, and size the test: `references/generalization.md`.
   - Fix the elicitation setup and what will vary: `references/elicitation.md`.
   - Choose the metric, rubric, and judge or raters: `references/scoring.md`.
   - Pilot it, read transcripts and measure noise: `references/validity.md`, `references/reliability.md`.
   - Add a measurement model only for ability scores or a shorter test: `references/measurement-models.md`.

   **Auditing or reviewing an eval:** reconstruct the authors' claim, then test each link from construct to task to grade to claim (Bean et al., 2025; Zhu et al., 2025). Check internal validity before external (Liao et al., 2021), reading in order `references/constructs.md`, `references/validity.md`, `references/elicitation.md`, `references/scoring.md`, `references/reliability.md` and `references/generalization.md`. Lead with faults that could reverse the conclusion, each with a check to settle it.

   **Interpreting or reporting results:** ask whether the result exceeds the noise (`references/reliability.md`, `references/generalization.md`), whether another metric or judge would change it (`references/scoring.md`), and what it supports (`references/validity.md`). Report versions, configuration, sample size and uncertainty with each score (Anthropic, 2026; Bean et al., 2025).

4. **Close with a verdict.** Rate each claim as reasonable, needing caution or insufficiently supported (Salaudeen et al., 2025), with evidence for and against (Wallach et al., 2025) and the check most likely to change the verdict: `references/validity.md`.

## Reference files

| File | What it covers | When to read it |
|---|---|---|
| `references/constructs.md` | Defining a concept in writing; criteria versus constructs; capability, performance and propensity; which system is the subject; separable abilities; limits of human trait tests | A vague or contested target; ability confused with tendency; personality-style tests of models |
| `references/validity.md` | Arguing from score to claim; contamination checks; shortcuts, leakage and transcript review; red flags in capability reports; judge, label and format confounds | "Does this score support this claim?"; reviewing an eval; a score looks too good |
| `references/elicitation.md` | Searching prompts and settings; fine-tuning and password-locked tests; agent setup and stopping rules; varying incentives; evaluation awareness | Possible underperformance or sandbagging; choosing prompts, scaffolds or fine-tuning; propensity or dangerous-capability evals |
| `references/scoring.md` | Aggregation and rubrics; judge formats and validation; safeguards for string, unit-test and state graders; continuous metrics; soft labels | Choosing a metric, rubric, judge or raters; grading agent tasks |
| `references/reliability.md` | Repeats, standard errors and clustering; format spread; judge position bias and disagreement; label audits; response bias; checkpoint noise | Results move between runs, prompts or judges; labels look wrong; raters disagree |
| `references/measurement-models.md` | Item response theory and adaptive testing; factor analysis; scales built from item demands; signal-to-noise by subtask; separating trait from bias; regression for propensities | Combining items into ability scores; shortening a benchmark; scores near ceiling |
| `references/generalization.md` | Item sampling and coverage; small-sample intervals and detectable differences; transfer to deployment; forecasting larger models; emergence as artefact | Sample size; comparing models; claims about deployment or future models |

Questions that need several files, in reading order:

- Trusting an LLM-judge score: scoring, reliability, validity.
- Whether one model really beats another: reliability, generalization, validity.
- How many items are enough: generalization, reliability, measurement-models.
- Suspected sandbagging or test awareness: elicitation, validity.
- An agent that passes or fails oddly: validity, elicitation, scoring.

## How to advise

- Ask what claim the scores should support, and for what use, when this is unclear. If the user cannot say, propose one, flag it as an assumption and continue.
- Give a few concrete next steps, each with a reason and fitted to the user's budget, rather than a literature survey.
- Cite papers from the reference files as (Author et al., year), and keep their numbers tied to the original setting.
- Say plainly when evidence is thin (one paper, a position piece, an idea marked as untested), when papers disagree, and when the files do not cover the question. Label anything you add as your own reasoning.
- Stay within scope: name what falls outside it, then help with the measurement question that remains.

