# Measurement to Meaning: A Validity-Centered Framework for AI Evaluation (Salaudeen et al., 2025)

**What kind of evidence:** Position and framework paper. It adapts psychometric validity theory, especially Lissitz and Samuelsen's view, and illustrates it with qualitative case studies of GPQA and ImageNet.

**Key claims:**
- Validity belongs to a claim, not to a test. One benchmark can support narrow claims validly and broad claims invalidly. Low validity for a broad construct does not make the measurement useless.
- The evidence required grows with the gap between what is measured and what the claim is about.
- The framework foregrounds five forms of validity: content, criterion (predictive and concurrent), construct (structural, convergent and discriminant), external, and consequential. Each form comes with typical risks, investigation tools and evidence exemplars.
- Which validity forms need real work depends on the claim:
  - If the claim's object is the measured criterion itself, construct and criterion validity are trivially satisfied, and content and external validity matter most.
  - If a different criterion is measured, criterion validity becomes central.
  - If the claim's object is a construct, or criterion validity cannot be shown, construct validity is required, along with a nomological network.
- Explicit nomological networks for AI constructs are largely missing, and this limits construct-level claims.
- GPQA has 448 questions. PhD-level experts score 65% (74% after removing clear mistakes), skilled non-experts with web access score 34%, and a GPT-4-based system scores 39%. The authors judge it adequate for claims about multiple-choice accuracy in its three domains, but weak evidence for general reasoning.

**What the advisor should take from it:**

*validity:*
- Write the intended claim first. Then classify its object as a criterion or a construct, and check whether the measurement *is* that object.
- Use the paper's per-claim "report card" (claims × five validity forms, rated reasonable / caution / insufficient) to audit benchmark use.
- Consequential validity is part of the argument. Examples include overgeneralising from high scores and teaching to the test. Benchmarks used as EU AI Act risk thresholds also raise stakes.
- Scale the evidence bar to how severe the potential harm is. Document go/no-go decisions and the remaining validity gaps.

*constructs:*
- Separate criteria (directly observable, such as accuracy on textbook linear algebra) from constructs (such as reasoning).
- Construct claims need three kinds of support:
  - structural evidence, for example factor analysis;
  - convergence with other measures of the same construct;
  - discrimination from distinct constructs, such as memorisation versus reasoning.
- When the measurement and the target sit under different constructs, for example GPQA's scientific reasoning versus medical diagnosis, the links between those constructs must themselves be justified.

*generalization:*
- External validity needs evidence across formats, contexts and populations, for example through stress tests, transfer tests and stratified evaluations. Matching the test's own conditions is not enough.
- Claims about downstream criteria need predictive evidence. For example, the paper notes GPQA has not been checked against later graduate-exam performance.
- For the claim that a model can *learn* a task, ImageNet's external validity means retraining and evaluating in new settings, not just transferring already-trained models.

**Caveats:**
- The framework is conceptual and has not been empirically validated. The report-card ratings are explicitly subjective.
- The GPQA analysis draws only on evidence in the original GPQA paper.
- How to build nomological networks is declared out of scope. Treating some validity forms as "trivially satisfied" is a pragmatic stance, and the paper acknowledges that others dispute it, for example Borsboom.

**Category changes:** Added generalization, because external and predictive validity and scoping claims beyond the test are central to the paper. Did not add measurement-models, because factor analysis and IRT are only suggested in passing.