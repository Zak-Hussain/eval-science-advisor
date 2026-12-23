# AI and the Everything in the Whole Wide World Benchmark (Raji et al., 2021)

**What kind of evidence:** Position paper. It is a critical, historical argument using ImageNet and GLUE/SuperGLUE as case studies and cites others' empirical findings.

**Key claims:**
- Benchmarks framed as measuring "general" capabilities, such as visual understanding or language understanding, have a construct validity problem. A finite, specific dataset cannot represent such open-ended constructs.
- Task selection is ad hoc rather than theory-driven.
  - GLUE's tasks came from about 30 proposals gathered by informal survey. They were filtered by practical criteria such as licensing and headroom.
  - GLUE's tasks are 2 single-sentence, 2 similarity/paraphrase and 4 inference tasks. They omit pragmatics and negation handling.
  - ImageNet's classes were adopted largely wholesale from the WordNet hierarchy.
- GLUE conflates linguistic competence with open-ended world knowledge. As text-only, it cannot test grounding or modelling of the interlocutor.
- "General" benchmarks are culturally narrow. Shankar et al. found about 45% of ImageNet images came from the US and over 60% from a few Western countries. Only 1% came from China and 1.2% from India.
- Aggregate scores across tasks or groups can hide failures. Metrics with the same range need not mean the same thing across domains, and averaging can mask poor performance on subgroups.
- The Common Task Framework was designed for tightly scoped practical tasks such as speech recognition and machine translation. Stretching it to abstract "general" tasks invites hype, for example vendor claims that SuperGLUE results mark progress toward general AI.

**What the advisor should take from it:**

*constructs:*
- Define the construct for a concrete, scoped and contextualised task. Avoid vague capability labels; "general language understanding" is not a measurable target as stated.
- Choose subtasks systematically, from a theory of the capability or a map of the problem space, rather than by convenience.
- Keep distinct abilities separate rather than bundling them under one score, such as linguistic competence versus world knowledge.

*validity:*
- Check whether the claims made from a score exceed what the dataset's design supports. Claims often grow through community use and marketing beyond what the creators intended.
- Document the dataset's perspective, its sources and the labelling choices. Treat undisclosed subjectivity as a threat to validity.
- To probe the claims, add designed test suites, adversarial minimal pairs, ablations and error analysis.

*generalization:*
- Leaderboard success does not predict deployment performance. Interrogate whether the test domain, population and culture match the deployment context.
- Report disaggregated results on socially salient slices alongside aggregates.
- Recognise that "fixing" coverage by adding more categories is not a solution. The authors note annotation quality limits scale, so the scope claim itself must narrow.

**Caveats:**
- The paper is argumentative rather than empirical. Its quantitative evidence is drawn from cited studies, and the case studies are limited to ImageNet and GLUE/SuperGLUE.
- It offers no formal validity framework or test for when a benchmark is valid. The proposed alternatives are sketched only briefly, in an appendix.

**Category changes:** Added generalization: the paper substantially addresses coverage, cultural scope and the gap between benchmark scores and deployment claims.