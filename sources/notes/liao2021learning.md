# Are We Learning Yet? A Meta Review of Evaluation Failures Across Machine Learning (Liao et al., 2021)

**What kind of evidence:** Meta-review of 107 critique papers organised into a taxonomy, plus a small annotation study of 103 randomly sampled benchmarking papers.

**Key claims:**
- The same evaluation failures recur across vision, NLP, recommender systems, RL, graph learning and metric learning. These include untuned baselines, implementation variation, test set flaws and benchmark–task mismatch.
- Many claimed gains disappear under controlled comparison.
  - A well-tuned matrix factorisation baseline beat newer recommender methods.
  - In deep metric learning, most apparent gains came from better backbones and larger tuning budgets.
  - PPO without its code-level tricks performed worse than TRPO with them.
- Contamination inflates scores. 10% of CIFAR-100 test images have training duplicates, and deduplication cut performance by up to 14% (relative).
- Decade-long test set reuse produced little or no adaptive overfitting on MNIST, CIFAR-10, ImageNet, SQuAD and more than 100 Kaggle competitions. This evidence is mostly from classification.
- Models exploit dataset shortcuts.
  - Chest-drain cues inflated pneumothorax accuracy, and removing them dropped performance by over 20% on clinically relevant subsets.
  - Answering "yes" to VQA questions beginning "Do you see a…" scored 87%.
- Over 65% of sampled papers used 3 or fewer datasets, and over 65% used 2 or fewer metrics.

**What the advisor should take from it:**

*validity:*
- The paper's frame separates two kinds of validity:
  - Internal validity: is the measurement sound within one dataset+metric?
  - External validity: does it represent the broader task?
- Audit internal validity first: contamination, label leakage, temporal leakage, and whether the test set is large enough to separate models.
- Give baselines equal tuning budgets and backbones, and include simple baselines (linear models, random search). Otherwise gains get misattributed.
- Treat human baselines cautiously. Five ImageNet labellers ranged from 8.1% to 2.7% error, and SQuAD's single-annotator human baseline likely underestimates human ability.

*scoring:*
- Pin down the metric implementation. Unreported BLEU settings such as tokenisation and lowercasing can shift scores by 1.8, while a leaderboard gap was 0.14. Resizing bugs in common libraries change FID scores.
- Check whether the metric rewards what matters. F1, Recall@K and NMI ignore separation between classes, and NMI rises with the number of classes regardless of model quality.
- Proxy metrics can contradict the gold standard: human rankings of translations sometimes reverse the BLEU ordering.

*generalization:*
- Distinguish two kinds of transfer:
  - Algorithm transfer: does a method's advantage over baselines persist on another problem?
  - Learning-problem transfer: do performance trends across all models correlate between problems? This correlation can be strong, can plateau, or can be absent.
- Higher ImageNet accuracy did not predict higher CheXpert performance, although ImageNet pretraining helped. Do not assume upstream leaderboard rank carries over to deployment.
- Superhuman performance on one benchmark does not imply human-like ability. Context stripped out during task instantiation, such as sentence-level rather than document-level MT evaluation, hides errors.
- Evaluate on multiple datasets and metrics per task, including natural-shift and OOD sets.

**Caveats:**
- The taxonomy is a qualitative synthesis. The paper does not quantify how prevalent each failure mode is.
- The authors decline to recommend a "correct" number of datasets or metrics.
- The no-overfitting finding comes from classification. The authors note that regression benchmarks may be more affected by test set reuse.

**Category changes:** added scoring: metric implementation variance and metric misalignment are substantial themes.