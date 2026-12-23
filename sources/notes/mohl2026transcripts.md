# Automated Transcript Analysis for Detecting Flaws in Agentic Benchmarks (Mohl et al., 2026)

**What kind of evidence:** Methods paper with an empirical validation. LLM "scanners" (Inspect Scout) are compared against human labels on a held-out set of Inspect Evals transcripts.

**Key claims:**
- Of the 30 Task and Outcome Validity criteria in the Agentic Benchmark Checklist, the authors judge 11 particularly suitable for transcript analysis and exclude 8. They build scanners for four:
  - ground truth access
  - tool failure
  - guessing vulnerability
  - answer format ambiguity
- Scanner–human agreement varies widely. F1 ranged from 0.74 (GPT-5.4 guessing scanner) down to 0.14 (Sonnet 4.6 tool-failure scanner, which showed roughly no discrimination).
- Scanner models trade off differently. For ground truth access, GPT-5.4 had sensitivity 0.70 and specificity 0.84; Sonnet 4.6 had 0.42 and 0.95. Taking the max of both scanners raised sensitivity, and requiring agreement raised specificity.
- Scanners surfaced verified flaws that random inspection would likely miss:
  - CORE-Bench answers were readable directly in plotting code.
  - CORE-Bench answer spaces were small and guessable.
  - CORE-Bench formats were unspecified, e.g. significant digits, or "blue" vs "light blue".
  - SWE-Bench-Verified agents read upstream git history containing the gold patch.
- Sample-size guidance (normal approximation, iid, no false positives after adjudication):
  - To rule out a ≥5% violation rate when zero violations are found, review about 75 human-graded or 120 scanner-graded transcripts.
  - A usable sensitivity estimate needs about 100 verified positives.

**What the advisor should take from it:**

*validity:*
- Read transcripts, not just code. Leakage through prompts, repo history, environment files or memorised secrets often appears only in agent behaviour.
- Expect tasks to be passable without the target capability. Check for:
  - prompts that describe the gold solution
  - small answer spaces
  - environment-setup failures that dominate the failure reasons (CORE-Bench medium)
- Treat apparent training-data recall as a contamination signal needing human judgement. One example: an agent used a publicly known hardcoded key in CVE-Bench.

*scoring:*
- Use LLM scanners as triage, with humans verifying flags. Scanner false positives were common, often because scanners lacked benchmark-design context; for instance, packages in CORE-Bench are intentionally not pre-installed.
- Use a 0–3 severity rubric and measure agreement with quadratic-weighted kappa. If validation over-samples flagged transcripts, correct the metrics with inverse-probability (Horvitz–Thompson) weighting.
- Answer format ambiguity in exact-match scorers produced spurious failures. Specify units, precision and output schema.

*reliability:*
- Judges with identical prompts can disagree sharply across models (tool-failure cross-model QWK 0.18). Repeated runs of one model agreed more (QWK 0.74), but not perfectly.
- On the development set, cases where both scanners agreed matched humans better than either scanner alone. Combining judges is a cheap robustness check.
- Human graders also disagreed reasonably often. Treat human labels as an imperfect reference.

**Caveats:**
- Few verified positives were found, so the sensitivity confidence intervals are wide. Scanners received only manual prompt iteration, so the authors present the results as a lower bound.
- Scanners generalised poorly to unseen formats. GPT-5.4 misread Tau2's multi-turn user role as leakage, and scanner prompt text was confused with question text on HLE.
- Scanners cannot detect flaws that never appear in transcripts, such as problems in the scoring function or the external state.

**Category changes:** added reliability: the paper reports judge disagreement across models and runs, and human grader inconsistency; kept validity and scoring.