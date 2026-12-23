![Eval Science Advisor banner](assets/banner.png)

# Eval Science Advisor

**An open-source agent skill for applying measurement science to AI evaluation.**

Eval Science Advisor is an agent skill. It is meant to help you design, audit and interpret AI evaluations, using the research on measurement in AI evaluation. Its advice is intended to cover seven areas: constructs, validity, elicitation, scoring, reliability, measurement models and generalisation. The skill instructs the agent to cite the papers each piece of advice draws on.

It follows the open [Agent Skills](https://agentskills.io/home) standard, so it should work with any compatible agent, whichever model provider you use.

**Status:** early development (yet to be evaluated!). 

> **AI use statement:** Most of the code in this repo was written with Claude Code (Claude Opus 5.5). A human domain expert led and directed the work. LLMs also produce parts of the skill's content: they expanded the source list, wrote the per-paper notes and drafted `SKILL.md`. 

---

## What it is meant to help with

The skill is designed to apply measurement-science reasoning to questions like these:

- "I'm building a benchmark for agentic coding. What exactly should it measure?"
- "I'm measuring refusal rate on self-harm prompts. Is that the right metric?"
- "I changed the system prompt and the safety score went up. Can I say the change caused it?"
- "How do I check my LLM judge against human raters before I trust its scores?"
- "Model A scores 2 points higher than model B, but they were run with different system prompts. Is that a real difference?"
- "How many items do I need, and how should I report error bars?"
- "Could contamination, saturation or prompt sensitivity explain these results?"
- "My model is 97% safe on single-turn prompts. Does that tell me how it behaves in long conversations or in production?"
- "Review this eval paper. Do the scores support its claims?"

It is not meant to help with general statistics, eval harnesses and infrastructure, or the subject-matter content of domain benchmarks.

## Install

The skill is the [`science-of-evals/`](science-of-evals/) folder.

- **Claude Code:** copy it to `~/.claude/skills/` (for all your projects) or `.claude/skills/` (for one project).
- **Claude.ai / Claude Desktop:** zip the folder and upload it under *Settings → Capabilities → Skills*.
- **Other agents:** put the folder wherever your agent loads Agent Skills from.

## How it's built

The skill is distilled from a curated set of papers:

1. **Registry.** [`sources/registry.yaml`](sources/registry.yaml) lists the sources and tags each one with preliminary categories. It contains a mixture of hand-picked articles and additional articles found with the help of Claude Opus 5.5 using the `/deep-research` skill. It now holds 38 sources. 
2. **Fetching.** [`pipeline/fetch_papers.py`](pipeline/fetch_papers.py) downloads the sources and records what it fetched in [`sources/manifest.yaml`](sources/manifest.yaml). Only sources marked `allow_fetch: true` in the registry are fetched; the flag records a check of the source's licence and terms. 34 of the 38 sources are fetched (29 from arXiv, 2 journal or proceedings PDFs, 3 blog posts). The downloads stay out of the repo.
3. **Notes.** [`pipeline/distill.py`](pipeline/distill.py) uses an LLM to write one note per source ([`sources/notes/`](sources/notes/)). The notes are written by Claude Opus 5.5 on medium reasoning effort, through OpenRouter.
4. **References.** The notes are grouped into one reference file per category ([`science-of-evals/references/`](science-of-evals/references/)). The grouping is currently hard-coded. An LLM could do this step instead and add more context.
5. **Skill.** [`SKILL.md`](science-of-evals/SKILL.md) is generated from the reference files by Claude Opus 5.6 on max reasoning effort using the `/skill-creator` skill. 

The prompts for the LLM steps are in [`pipeline/prompts/`](pipeline/prompts/).

## Next steps

1. Fix forced "et al." citation issue from paper_note.md. For now, the five citations it got wrong (Miller, 2024; Plank, 2022; Harding & Sharadin, 2024; METR, 2024; Anthropic, 2026) have been corrected by hand in [`science-of-evals/`](science-of-evals/) (the reference files and `SKILL.md`). The notes in [`sources/notes/`](sources/notes/) still have the uncorrected versions, so rebuilding the reference files from them undoes the fix.
2. Consider whether/how to create notes for paywalled articles and other `allow_fetch: false` cases.
3. Expand [`sources/registry.yaml`](sources/registry.yaml), make the search more systematic.
4. Evaluate!

## License

[Apache 2.0](LICENSE)
