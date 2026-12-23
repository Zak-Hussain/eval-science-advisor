# Pervasive Label Errors in Test Sets Destabilize Machine Learning Benchmarks (Northcutt et al., 2021)

**What kind of evidence:** Empirical study. Confident-learning flags candidate errors in the test sets of 10 benchmarks, MTurk crowdworkers validate them, experts audit an ImageNet sample, and the authors simulate how model rankings change as noise rises.

**Key claims:**
- Test-set label errors are widespread, averaging at least 3.3% across 10 image, text and audio benchmarks. Examples:
  - MNIST 0.15%.
  - ImageNet validation 5.83%, which is 2,916 errors.
  - QuickDraw about 10%.
- On average, 51% of algorithmically flagged candidates were confirmed as errors by humans.
- Removing the errors leaves overall ImageNet rankings largely unchanged.
- On the "correctable" subset (originally mislabeled items with corrected labels), rankings reverse. NASNet falls from 1st to 29th of 34 models, and ResNet-18 rises from 34th to 1st. CIFAR-10 shows the same pattern (VGG-11 beats VGG-19).
- Small increases in noise prevalence flip model choice:
  - On ImageNet, ResNet-18 overtakes ResNet-50 at about 9% noise prevalence, up from 2.9%.
  - On CIFAR-10, VGG-11 overtakes VGG-19 after about a 5% increase.
- In expert review, CL-flagged ImageNet images were 2.6x as likely to be mislabeled as unflagged ones. Yet 16% of unflagged images were also wrong, so the authors estimate the true ImageNet validation error rate is closer to 20%.

**What the advisor should take from it:**

*reliability:*
- Do not treat benchmark gold labels as error-free. Audit test labels before trusting fine-grained score differences.
- A cost-effective audit uses an algorithmic flagger to prioritise items, then several independent raters with an agreement threshold (here 3 of 5). Sort outcomes into four groups: correctable, multi-label, neither label fits, and no agreement.
- Crowdworkers broadly agreed with experts. However, they tended to accept the suggested correction where experts judged that neither label fit. Offering only two candidate labels can bias raters toward the alternative.

*validity:*
- Accuracy against the original labels can partly reward a model for reproducing the annotators' systematic mistakes. Higher-capacity models appear to do this more.
- Report accuracy on corrected labels alongside original accuracy. Inspect the mislabeled subset separately, because aggregate rankings can hide the reversal.
- The authors suggest a held-out set of corrected former errors could help detect overfitting to the benchmark.

*generalization:*
- Benchmark rankings may not transfer to deployment data that is noisier than curated benchmarks. Model choice under realistic noise can favour smaller models.
- Concentrate annotation budget on test-label quality, even if training labels stay noisy.

**Caveats:**
- Higher noise prevalence was simulated by interpolating accuracy while removing correctly labeled test items. It was not observed on genuinely noisier datasets.
- The correctable sets are partly small (CIFAR-10 n=18), and corrected labels are themselves imperfect. The reversal also disappears when using ImageNet top-5 accuracy.
- The authors do not separate the possible causes: fitting training-label noise, tuning on a noisy validation set, or train/test label shift.

**Category changes:** Added generalization, because the paper's central practical claim is that benchmark scores mispredict which model is best for deployment on noisier data.