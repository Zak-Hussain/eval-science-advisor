# Signal and Noise: A Framework for Reducing Uncertainty in Language Model Evaluation (Heineman et al., 2025)

**What kind of evidence:** Empirical methods paper. It covers 30 benchmarks and several hundred models from 60M to 32B parameters, including DataDecide models trained on 25 corpora, scaling-law ladders, and OLMo 2 checkpoints.

**Key claims:**
- Signal is defined as relative dispersion: the maximum score gap across models of similar compute, divided by the mean. Noise is the relative standard deviation over a model's final n training checkpoints.
- SNR predicts small-to-large decision accuracy well (R²=0.626). Signal alone (R²=0.35) and noise alone (R²=0.004) do not.
- Noise of the 13B target correlates with scaling-law prediction error (R²=0.426).
- Checkpoint-to-checkpoint noise tracks costlier noise sources:
  - seed noise, R²=0.82
  - data-order noise, R²=0.86
  - total variation across the run, R²=0.95
- Interventions that raise SNR also improve predictions:
  - Keeping only high-SNR subtasks (16 MMLU subtasks, 6 AutoBencher subtasks) raises decision accuracy by 2.6 and 5 points.
  - Averaging final checkpoints raises 30-task decision accuracy from 68.9% to 71.3%.
  - Switching to bits-per-byte (BPB) raises SNR, for example GSM8K 1.2→7.0 and MBPP 2.0→41.8. It improves decision accuracy on 90% of benchmarks and scaling error on 73%.

**What the advisor should take from it:**

*reliability:*
- Estimate training-run noise cheaply by evaluating the last several checkpoints. About 20 checkpoints give a tight estimate; 5 give a rough one.
- Report noise alongside any score difference. A scaling-law error smaller than the target's own checkpoint noise may be luck.
- Average the last k checkpoints, or use an exponential moving average (EMA) during training, to reduce ranking flips.

*scoring:*
- For hard tasks where small models sit near chance, use a continuous metric: BPB of the correct answer rather than accuracy or exact match.
- This matters most for generative math and code tasks.

*measurement-models:*
- More items is not automatically better. A 1,000-item ARC-Easy subset beat full MMLU on decision accuracy. AutoBencher (about 33K synthetic items) plateaued near 2K items because of high checkpoint noise.
- Rank subtasks by SNR and drop low-SNR ones.
- Low SNR partly flags bad items: 10 of the 20 MMLU subtasks with high label error (per MMLU Redux) were among the 20 lowest-SNR subtasks.

*generalization:*
- Before trusting small-scale experiments to transfer, check benchmark SNR at the relevant compute scale.
- SNR changes with scale. Saturating tasks lose signal (SocialIQA 8.73→1.95 from 1.5B to 32B), while tasks such as MATH 500 only become informative later.
- A single high-SNR task can beat a multi-task average. HellaSwag beat the OLMES Core 9 average at all sizes.

**Caveats:**
- Decision accuracy rests on one setup: 25 DataDecide corpora with a 1B target. The relative-dispersion signal was chosen post hoc as the best of more than 20 candidate spread measures.
- Noise covers only training-checkpoint variation. Prompt or format variation and item sampling are not measured.
- Large-scale signal uses heterogeneous open models (8 or more per compute bin), not controlled data ablations. Reported model counts are also inconsistent (375 vs. 465).

**Category changes:** added scoring: the paper shows metric choice (BPB vs. accuracy) drives SNR. Kept reliability, measurement-models (subset and item selection) and generalization.