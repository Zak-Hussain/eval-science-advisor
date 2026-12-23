# General Scales Unlock AI Evaluation with Explanatory and Predictive Power (Zhou et al., 2025)

**What kind of evidence:** Methods paper with a large empirical demonstration: 15 LLMs on 16,108 instances drawn from 63 tasks in 20 benchmarks.

**Key claims:**
- The paper gives 18 rubrics (the DeLeAn set) that place each item on demand levels 0–5+, plus an unguessability score. The dimensions cover 11 primordial capabilities, 5 knowledge domains and 2 extraneous factors, atypicality and volume. GPT-4o can apply the rubrics: its agreement with a Delphi human consensus averaged rWG 0.86 (range 0.75–0.94).
- An ability can be estimated from one model's results alone, without other models. It is the demand level at which a logistic fit to success gives 50%, computed as the area under the curve. This makes it non-populational, and the authors argue it is invariant to the benchmark's difficulty mix.
- A random forest using only the demand vector predicts instance-level success well:
  - in-distribution: AUROC about 0.84, ECE 0.01;
  - task held out: AUROC 0.81;
  - benchmark held out: AUROC 0.75, ECE 0.04, against 0.69 for a fine-tuned LLaMA predictor and 0.48 for a GloVe-embedding predictor.
- Many benchmarks lack sensitivity (narrow demand ranges on the dimension they claim to test) or specificity (substantial load on dimensions they do not claim). Examples include the temporal benchmarks and LogiQA.
- The extraneous factors are strongly predictive on their own: atypicality, volume and unguessability alone reach an in-distribution AUROC of 0.74.
- Model size mainly drives the knowledge abilities. Chain-of-thought and reasoning models raise quantitative and logical reasoning, identifying relevant information (MCr) and mind modelling. The two largest models in each family show diminishing ability gains.

**What the advisor should take from it:**

*constructs:*
- Define capabilities as general, conceptually distinct dimensions with rubric-anchored levels. Low or moderate correlations between dimensions are the paper's evidence that they are separable.
- Keep knowledge, primordial capabilities and item-design artefacts as separate constructs.

*validity:*
- Profile a benchmark's demands before using it. Check that it covers a wide range of levels on the target construct and has near-zero load elsewhere.
- Treat atypicality as a contamination proxy, volume as amalgamation and multiple-choice format as funnelling. Each of these can distort ability estimates in either direction.

*measurement-models:*
- The paper's "dominant slice" method avoids needing pure items. For each level, it keeps only items on which no other dimension exceeds that level.
- Prefer estimates on ratio-like, non-saturating scales over aggregate accuracy, and over IRT or factor-analysis results that shift whenever new models are added.
- A reduced battery (ADeLe-Light, 6,179 items) gives nearly the same ability profiles at roughly a third of the cost.

*generalization:*
- Interpretable demand features transfer better out of distribution than text-based predictors, which collapse when a whole benchmark is held out.
- Average accuracy gives no instance-level discrimination (AUROC 0.5) and is calibrated only in-distribution.
- Coverage of the multidimensional demand space limits out-of-distribution prediction.

**Caveats:**
- The battery has few items at level 5+ and few for mind modelling (about 300) and spatial reasoning. The out-of-distribution drop is largest for reasoning models.
- Dominant slicing depends on the correlations between dimensions in the chosen battery. The logistic anchor at level 20 is an assumption.
- Demand annotations and correctness grading both come from LLMs. The human validation used five author-annotators. The paper reports the GPT-4o agreement as both Spearman and rWG, and the caption of Table 18 appears mislabelled.

**Category changes:** Added validity: the benchmark sensitivity/specificity and contamination/funnelling analysis is central to the paper.