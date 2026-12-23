# Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena (Zheng et al., 2023)

**What kind of evidence:** Empirical study and benchmark/dataset paper. It introduces MT-bench (80 two-turn questions) and Chatbot Arena (about 30K crowdsourced pairwise votes), and measures how well LLM judges agree with roughly 3K expert and 3K crowd votes.

**Key claims:**
- GPT-4 as a pairwise judge agrees with expert humans 85% of the time on non-tie votes. Humans agree with each other 81% of the time. On Arena data, GPT-4–human agreement is 87%.
- Judges show strong position bias when two answers are similar. Swap-consistency is 65% for GPT-4, 46% for GPT-3.5 and 24% for Claude-v1, and most judges favour the first slot.
- In a "repetitive list" verbosity attack, Claude-v1 and GPT-3.5 were fooled 91.3% of the time; GPT-4 was fooled 8.7% of the time.
- Without help, GPT-4 misgrades math it can solve on its own: 14/20 failures with the default prompt. Chain-of-thought brings this to 6/20, and a reference answer to 3/20.
- Judge–human agreement rises from about 70% to nearly 100% as the quality gap between the two models grows.
- MMLU does not separate aligned chat models from their base models. MT-bench does.

**What the advisor should take from it:**

*scoring:*
- Choose among three judge formats:
  - pairwise, which is sensitive but scales quadratically with the number of models;
  - single-answer 1–10 grading, which is scalable and tracked pairwise GPT-4 well, but whose absolute scores may drift if the judge model changes;
  - reference-guided grading, for math and reasoning.
- For questions with correct answers, give the judge a reference solution that was generated independently. Asking the judge to work the problem itself first did not stop it copying a candidate's errors.
- For multi-turn grading, put each full conversation in one prompt and tell the judge which turn to score. Splitting turns across prompts made the judge confuse which answer was which.

*reliability:*
- Run each pairwise comparison in both orders. Count a win only if the verdict holds in both orders; otherwise call it a tie.
- Position bias is worst on open-ended categories such as writing and humanities, where consistency was 36–44%. It is also worst for closely matched models, and almost vanishes when the gap is large (98.8% consistency).
- Few-shot judge examples raised GPT-4's consistency from 65% to 77.5%. However, they cost about four times as much and can shift the bias rather than remove it, as with GPT-3.5.
- Before using a judge, check it against known attacks: identical answers, padded or repeated lists, and self-generated answers.

*validity:*
- Report judge–human agreement next to the human–human baseline, and separately with and without ties. In the paper, agreement including ties is only 60–70%.
- Agreement is weakest exactly where it matters most: close comparisons. Headline agreement figures therefore overstate how well the judge resolves fine-grained rankings (inference).
- Use preference benchmarks alongside capability benchmarks. Table 8 shows they can diverge, for example a small style-focused fine-tune raised MT-bench score but not MMLU.

**Caveats:**
- The agreement metric compares one judge against individual humans. Tie handling (the S1 versus S2 setups) strongly changes the numbers.
- Some human labelers were shown GPT-4's rationale when they disagreed with it, and changed their vote in 34% of those cases. This may contaminate the human reference standard.
- Self-enhancement bias was inconclusive, with small samples (GPT-4 +10%, Claude +25% win rate for their own answers).
- Results come from specific model snapshots (gpt-4-0314) and only 80 questions.
- Safety and honesty were excluded, and helpfulness was collapsed into a single score.

**Category changes:** Added reliability, because the paper systematically measures judge position, verbosity and order-consistency biases. Added validity, because its central evidence is judge–human agreement benchmarked against human–human agreement.