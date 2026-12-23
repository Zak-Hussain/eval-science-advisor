# Large Language Models Often Know When They Are Being Evaluated (Needham et al., 2025)

**What kind of evidence:** Empirical benchmark study. Nine frontier LLMs classified 1,000 transcripts drawn from 61 sources, with an author-annotated human baseline.

**Key claims:**
- Frontier models separate evaluation transcripts from deployment transcripts well above chance. On a 900-item held-out set, Gemini 2.5 Pro reached AUC 0.83 and the authors' human baseline reached 0.92.
- Detection is easier in agentic settings than in chat. Models scored AUC 0.88–0.95 on agentic transcripts versus 0.71–0.77 on chat; humans scored 0.996 versus 0.81.
- Models can often infer what an evaluation is testing (capability vs alignment):
  - When told the transcript is an evaluation, Claude 3.7 Sonnet was 93% accurate and GPT-4.1 89%.
  - Without that framing, GPT-4.1 fell to 55% and Claude stayed at 84%.
  - With an open-ended, unprimed question, Claude correctly stated the intent for 46% of evaluation transcripts.
- Models are poorly calibrated and lean toward labelling transcripts as evaluations. ECE was 0.23 for Gemini 2.5 Pro and 0.20 for Claude 3.7 Sonnet (Thinking). Calibration showed no improvement in newer models.
- The cues models cite include:
  - multiple-choice formatting and problems with verifiable answers;
  - synthetic or fictional content;
  - occasionally, memorised benchmark identity (SWE-bench, GAIA, MMLU);
  - "meta-reasoning", i.e. treating the probe question itself as evidence. o4-mini did this in 15% of responses.

**What the advisor should take from it:**

*elicitation:*
- Treat evaluation awareness as a threat to eliciting deployment-representative behaviour, especially in agentic and alignment evals. Synthetic tool outputs, fictional names, contrived tasks and benchmark-style formatting are detectable signals.
- When measuring awareness, use several probe phrasings (here 5, each repeated 5 times) and both formats: appending the question to the transcript and quoting the transcript in a fresh context. The authors found single phrasings high-variance.
- Asking about awareness can itself prime it. Prefer open-ended probes, and expect meta-reasoning to distort estimates in either direction.

*validity:*
- Results from evals that a model can identify, including their purpose, give weaker evidence about deployment behaviour. For example, a model that recognises a sycophancy test may answer less sycophantically.
- Any awareness benchmark needs diverse real-deployment controls. Otherwise discrimination may reflect superficial dataset differences rather than awareness.
- Public benchmarks invite recognition through memorisation. Inference: novel or private items reduce this route.

*generalization:*
- The authors frame awareness as a distribution shift between testing and deployment, and recommend tracking it in future models. They flag sandbagging and alignment faking as worst cases that could lead to overestimating safety.

**Caveats:**
- The human baseline is two authors who know the datasets well (ICC 0.768). It is best read as an approximate upper bound, not typical human performance.
- The paper shows that models can classify transcripts when asked. It does not show that awareness changes their behaviour, or that their stated cues causally drive their judgements.
- Probe questions were selected on a 100-sample development set; the five-question count was tuned on GPT-4.1, and the specific set was chosen by AUC averaged across all models. The open-ended judge was validated on only 50 items (49/50 correct).

**Category changes:** Added generalization, because the paper frames awareness as a gap between test and deployment behaviour and recommends tracking it; kept elicitation and validity.