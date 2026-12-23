# Building strong safety evaluations (Anthropic, n.d.)

**What kind of evidence:** Practitioner methods/position piece drawing on psychology's replication reforms, illustrated with Anthropic system-card results.

**Key claims:**
- Refusal rate is often the wrong construct. For self-harm and dual-use topics, the paper argues for an expert-rubric "appropriate response rate" instead, in which one bad turn fails the whole conversation.
- Single-turn harmless response rates are saturated at 94–98% for recent models, so they mainly serve as regression checks. Multi-turn results vary much more widely.
- Deployment configuration strongly shifts scores. On multi-turn safety evals, the API and claude.ai differed by up to 34 percentage points, and a system-prompt fix moved self-harm appropriate responses from 60% (API) to 94% (claude.ai).
- Multi-turn confidence intervals can exceed ±10 pp. A 98% vs 94% gap between two models on a romance-scam eval was not statistically significant.
- LLM graders fail silently, drift when the underlying model changes, favour longer responses, favour the first-shown option and favour their own outputs.

**What the advisor should take from it:**

*constructs:*
- Write down the construct before collecting data. Define "appropriate" per risk area with domain experts.
- Pair harmful prompts (scored by harmless response rate) with benign same-domain prompts (scored by refusal rate) so that over-refusal is visible.

*validity:*
- Match the design to the claim. Observational comparisons cannot support causal claims; those need single-variable manipulations.
- Guard against contamination by using post-cutoff or self-generated data.
- Close reward-hacking paths, such as discoverable answers or graders that can be satisfied without doing the task.
- Calibrate difficulty, since evals that are too easy or too hard leave no room to see differences. When a task saturates, harden it in construct-preserving ways rather than adding trick questions.

*scoring:*
- Use atomic yes/no criteria.
- State explicitly what does not change the verdict (disclaimers do not neutralise harmful content).
- Hide design metadata from the grader.
- Make grader failures loud: flag and exclude failed items rather than silently scoring or dropping them.
- Validate the grader against blind human labels using chance-corrected agreement, benchmarked against human–human agreement.
- Re-grade a sample with another model or rubric wording. If conclusions change, you have measured the grader.

*reliability:*
- Run each item several times and report the spread.
- Floors: 100 items for complex multi-turn evals, 1,000 for single-turn evals.
- Use paired per-item comparisons to detect small differences.
- Randomise irrelevant details such as option order, and check scores for correlation with response length.

*generalization:*
- Build scenarios from observed usage, red-teaming or incident data, and keep the scenario set evolving.
- Use spec-driven simulated users and vary dimensions (e.g. severity × tone) fully crossed.
- Cover languages, surfaces and tool/system-prompt setups that match the target deployment (their suites span 16 policy areas and seven languages).
- Report configuration, versions and dates. Never compare scores produced by different graders.

**Caveats:**
- Recommendations come from one developer's experience. Numbers are illustrative system-card figures, not a controlled study.
- The sample-size floors are stated as practice, not derived from power analyses.
- The authors acknowledge that simulated users are much simpler than real users, so multi-turn realism remains limited.

**Category changes:** added reliability: substantial guidance on repeated runs, sample sizes, paired comparisons and grader position/length biases.