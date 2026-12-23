# The 'Problem' of Human Label Variation: On Ground Truth in Data, Modeling and Evaluation (Plank et al., 2022)

**What kind of evidence:** Position paper with a literature synthesis and a curated repository of about 30 public datasets with un-aggregated labels across NLP and CV.

**Key claims:**
- Much annotator disagreement is not noise. It is plausible "human label variation" (HLV), arising from ambiguity, subjectivity, annotator uncertainty or multiple correct answers. Prior work found plausible variation in at least 20% of an NLI dataset (Pavlick & Kwiatkowski).
- HLV is distinct from annotation error (e.g. attention slips). Telling the two apart is a largely neglected open problem.
- Aggregating labels (majority vote, Dawid–Skene-style models) or filtering out low-agreement items discards information. Training only on high-agreement items can lower performance (Jamison & Gurevych).
- Most papers proposing methods to learn from disagreement still evaluate against single hard gold labels. This hides how reasonable or well-calibrated a model is.
- Measuring calibration against the human majority is problematic when humans genuinely disagree (Baan et al., companion work), which motivates instance-level calibration measures against the human label distribution.

**What the advisor should take from it:**

*scoring:*
- When items have genuine disagreement, add soft-label metrics alongside accuracy. These compare model output to the human label distribution:
  - cross-entropy;
  - KL or Jensen–Shannon divergence;
  - entropy correlation, i.e. Pearson correlation between human and model per-item entropy.
- Other options are scoring against individual annotators, or reporting F1 on splits by agreement level, annotator cluster, item difficulty (label entropy) or annotator-uncertainty flags.
- Keep and release annotator-level labels and metadata (annotator IDs, uncertainty flags, rationales, timing), so that alternative scoring is possible later.

*reliability:*
- Low inter-annotator agreement does not by itself mean bad data. Classic reliability definitions assume a single standard, and for many language tasks that assumption is questionable.
- Separate error from signal before cleaning labels. Use annotation-error-detection methods, but do not treat every disagreement as a label error.
- Multi-label and distributional annotation calls for revisited agreement measures; the paper cites newer multi-label measures.

*validity:*
- Accuracy against a single gold label can misrepresent model quality. The paper cites HCI audits in which benchmark metrics diverged from real-world performance, a sign of an in-vitro/in-vivo gap.
- Whether a task suits hard or soft evaluation probably depends on the sources of disagreement (task complexity, annotator background, uncertainty). The paper points to a disagreement taxonomy for NLI, but which property calls for which evaluation remains an open question.

**Caveats:**
- This is a position paper. It offers no new empirical comparison of metrics, and the author acknowledges that both it and the repository are incomplete.
- Evidence that learning from un-aggregated labels helps is stronger in CV than in NLP, and NLP evidence is scarce.
- Modelling annotator variation interacts with annotator demographics and social bias, and the paper notes dual-use risk.

**Category changes:** Added validity, because the paper argues that single-gold accuracy fails to support claims about real-world model quality. Kept scoring and reliability.