# Benchmark Data Contamination of Large Language Models: A Survey (Xu et al., 2024)

**What kind of evidence:** Narrative literature survey with no new experiments; it organises detection and mitigation work into a taxonomy.

**Key claims:**
- Contamination comes in four levels: semantic, information (metadata, label distributions), data (inputs without labels) and label (full items with answers). Severity rises toward label level, but detection gets harder toward semantic level.
- String-overlap decontamination is easy to evade.
  - GPT-3 used 13-gram overlap and GPT-4 used 50-character overlap.
  - Paraphrased test data let a 13B model reach GPT-4-comparable scores (Yang et al.).
  - Rephrasing benchmark items during fine-tuning gave up to 15% gains while evading existing detectors (Dekoninck et al.).
- An open-source audit of 15+ LLMs on six multiple-choice QA benchmarks found 1–45% contamination. Contamination did not always raise scores, and larger models appeared to benefit more.
- Chronological evidence suggests inflation:
  - GPT-4 performed markedly worse on Codeforces problems released after September 2021.
  - On classification tasks without task contamination, LLMs showed no significant gain over majority baselines (Li & Flanigan).
- Regenerating items lowers scores. EvoEval variants cut HumanEval performance by 39.4% on average across 51 LLMs.

**What the advisor should take from it:**

*validity:*
- Treat contamination as a graded threat, not a yes/no. Ask which level could plausibly have leaked. Label-level checks say nothing about semantic or information-level exposure.
- A clean n-gram result is weak evidence. Combine detection families:
  - matching-based: corpus inspection, membership inference such as masked-option guessing or quizzes with perturbed variants;
  - comparison-based: perplexity, output distribution, canonical-vs-shuffled ordering tests, performance before vs after the training cutoff.
- Score drops on regenerated or post-cutoff items are useful evidence for a validity argument. Chronological analysis needs items with reliable release dates.
- Mitigation options each have trade-offs:
  - Private or encrypted benchmarks require trusting the custodians.
  - Dynamic benchmarks stay fresh only until they are scraped, and lose comparability across rounds.
  - No mitigation removes semantic-level or secondary contamination via AI-generated content.

*scoring:*
- The survey presents benchmark-free scoring (LLM judges, human preference) as a mitigation. The judge model may itself be contaminated, so judge independence should be checked.
- TreeEval reportedly matched AlpacaEval2.0 rankings using about 45 adaptively generated questions. Chatbot Arena relies on more than 240K pairwise human votes.
- The authors say human raters bring background-driven bias (political, cultural, educational) and are costly. Their judgments may also be shaped by familiarity with contaminated data.

**Caveats:**
- The survey is narrative and non-systematic. Reported numbers are relayed from heterogeneous primary studies with different models and benchmarks, and the survey does not reconcile them.
- Its assessments of mitigation effectiveness are mostly qualitative. Some cited work, such as the ordering-test study, found minimal evidence of widespread contamination, which tempers the alarm.
- The proposed future directions (benchmark content tags, adversarial generation of evaluation data) are proposals without supporting evidence.

**Category changes:** added scoring: a full section examines LLM-as-judge and human evaluation as contamination-resistant scoring and their failure modes.