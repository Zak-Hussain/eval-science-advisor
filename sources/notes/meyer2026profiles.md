# Apparent Psychological Profiles of Large Language Models are Largely a Measurement Artifact (Meyer et al., 2026)

**What kind of evidence:** Empirical study. It administers 29 personality and risk instruments, both self-report and behavioral, to 56 instruction-tuned LLMs. It compares them against human samples (N = 20,993 and N = 1,507) using a formal trait-plus-bias measurement model.

**Key claims:**
- Between-model differences mostly reflect a directional response bias, not the targeted trait.
  - Bias accounts for 81–90% of between-model variance, against 9–16% in humans.
  - The correlation between forward-keyed and reverse-keyed item means is +.61 to +.81 for LLMs and −.69 to −.82 for humans.
- Bias falls somewhat with capability but is not eliminated.
  - Across open models, the correlation of |bias| with log size is only −0.14 to −0.25 and is non-significant.
  - Proprietary models are less biased (mean |b| 0.23 vs 0.48) but remain outside the human range.
- An instrument's apparent reliability in LLMs is almost fully predicted by its proportion of reverse-keyed items (r = −0.95; humans r = −0.41).
  - Forward-only instruments reach α of 0.85–0.96.
  - Balanced instruments fall to near-zero consistency, with α as low as −0.52.
- The gradient holds across all ten prompting conditions tested (r −0.83 to −0.95): context, text generation vs. logits, flipped anchors, and teacher-forcing.
  - It also holds across model size, and it is not explained by negation.
- Profiles from forward-only items diverge from profiles from reverse-only items. A model's profile can therefore be manufactured by choosing items.
  - Instability is larger for risk instruments (mean |b| 0.51) than for personality (0.30).

**What the advisor should take from it:**

*reliability:*
- High Cronbach's α or inter-item correlation on an LLM is not evidence of a trait if items are all keyed one way. A consistent bias produces the same coherence.
- Check "response orthogonality": the share of items where trait and bias push responses in opposite directions.
  - For behavioral tasks, counterbalance option labels and positions, such as which option is the risky A or B.
- Uniformly flipping the scale does not fix the problem. The authors suggest, without testing it, reversing the scale on half of the items.

*measurement-models:*
- Fit an explicit model in which each response = midpoint + keying×(trait − midpoint) + bias + noise.
  - Half the difference between forward and reverse means estimates the trait; half their sum estimates the bias.
  - The sign of the forward–reverse correlation shows which component dominates.
  - The bias share is πb = (1+ρ)/2.
- The decomposition is cheap and can also be used to audit human data.

*validity:*
- Published LLM personality and risk profiles from non-orthogonal instruments need re-evaluation. The same caution applies to using LLMs as stand-in participants or raters.
- Behavioral tasks are no safer than self-reports; in this study they fared worse.
- The bias is two-sided (models fall above and below zero) and stable within a model. The authors argue this pattern does not fit sycophancy or social desirability.

*constructs:*
- Human instruments presuppose embodiment and volition, for example items about liking parties. They may simply lack validity for LLMs.
- The authors leave open whether LLMs have stable dispositions at all. They point to LLM-specific designs that use large stimulus sets with response artifacts modelled explicitly.

**Caveats:**
- Each model was treated as a single default-state respondent at temperature zero, using post-trained models only. Proprietary models number just 10 and were analysed descriptively.
- Only two domains were tested (personality, risk). The model omits extreme-response and midpoint styles.
- The analysis is non-preregistered and exploratory.

**Category changes:** added measurement-models: the core contribution is an explicit trait/bias decomposition model; kept reliability, validity, and constructs.