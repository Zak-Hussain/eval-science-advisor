# Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design or: How I learned to start worrying about prompt formatting (Sclar et al., 2024)

**What kind of evidence:** Empirical study plus a methods paper. It introduces FormatSpread, a grammar of formats and a bandit search, tested on 53 Super-NaturalInstructions classification tasks with LLaMA-2, Falcon and GPT-3.5.

**Key claims:**
- Formatting changes that preserve meaning, such as separators, casing, spacing and enumeration style, swing few-shot accuracy by up to 76 points (LLaMA-2-13B).
- Across 10 sampled formats, the median spread is 7.5 points. GPT-3.5 over 320 formats has a median spread of 6.4 points and a maximum of 56.
- Spread persists with larger models, more shots (1 vs 5) and instruction tuning.
- Model rankings flip under a different format. LLaMA-2-13B vs 70B reverses by at least 2 points with probability 0.141, and 76% of those flips are significant in both directions.
- Format quality does not transfer between models: pairwise format ordering is preserved less than 62% of the time, against 50% by chance.
- Single atomic changes often shift accuracy by 5 or more points: 24% of changes under prefix matching, 11% under probability ranking.
- The format space is non-monotonic: about 33% of triples of successive changes are monotonic, which is what chance predicts.
- Thompson sampling gets within 1 point of the true spread at 51,200 evaluations. Naive sampling gets within 4 points and UCB within 11.

**What the advisor should take from it:**

*reliability:*
- Treat prompt format as a source of variance. Report a performance interval over sampled plausible formats, not a single-format score.
- Ten formats give only a lower bound. About 17% of tasks gain at least 5 points of spread when going from 10 to 20 formats.
- To estimate the range cheaply without model weights, use a budgeted bandit search for the best and worst formats. Thompson sampling with a prior centred on the original format's accuracy works well.

*elicitation:*
- Format is part of elicitation. A fixed, arbitrary template can under- or over-elicit capability depending on the model.
- Local search such as hill-climbing over formats is ill-suited, because the space is not smooth.
- No single feature reliably predicts the best format. Separators and item-numbering style matter most, and casing matters little on its own.

*validity:*
- Comparing models under one fixed format confounds model differences with format fit. Compare intervals or best-case results per model instead.
- For capability claims, such as theory of mind, and for socially relevant tasks, check robustness to formatting before drawing conclusions. Report the low end of the range for the latter.

*scoring:*
- The choice of metric changes the measured sensitivity. Exact prefix matching gives larger spreads, with medians of 12–28 points, than probability ranking.
- Much of the failure under prefix matching is degeneration, where the model gives no valid option. Accuracy correlates 0.64–0.96 with the rate of valid answers, so track that rate separately.

**Caveats:**
- The results cover mostly short-input classification tasks and few-shot setups with fixed example selection and order. Open-ended generation is explored only briefly, using ROUGE-L and BERTScore.
- Format perturbations are limited to the paper's hand-built grammar. Some formats it allows are unusual, for example `<sep>` or `::` separators, so the spread may overstate what natural users would encounter.
- LLaMA-2-70B was run with 4-bit quantization. GPT-3.5 results used prefix matching only.

**Category changes:** added validity, because model-ranking reversals undermine comparative claims; added scoring, because the choice of metric and degeneration substantially alter spread.