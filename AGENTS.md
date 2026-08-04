# AGENTS.md

Guidance for AI coding agents (Claude Code, Codex, Warp, etc.) working in this repository.

## What this repo is

A portable agent skill implemented entirely as Markdown, organized for progressive disclosure. The entry point is `SKILL.md` (a lean always-loaded router); the detail lives in `references/*.md`, which the agent reads on demand. There is no build step, and the repo should avoid wording that limits support to one or two harnesses. Ship the whole skill directory together — `SKILL.md` alone is not enough.

## Key files

- `SKILL.md` — the router. Portable YAML frontmatter (`name`, `description`, `license`, `metadata.version`) followed by the task, content-type routing, invocation modes, the process loop, and a reference map. Keep it lean (200-line budget).
- `references/patterns.md` — the canonical, numbered catalog of 33 patterns with before/after examples and the marketing carve-outs. **This is the source of truth for the patterns.**
- `references/seo-preservation.md` — SEO/structure constraints for marketing mode.
- `references/voice.md` — voice calibration and the personality guidance.
- `references/detection.md` — false positives to avoid flagging and signs of human writing to preserve.
- `references/examples.md` — standalone worked before/after examples of real rewrites (original → preferred revision), carrying brand-specific positioning.
- `README.md` — for humans: installation, usage, a summary table of the patterns, and a version history.
- `.claude-plugin/plugin.json` — optional Claude Code plugin manifest.
- `.claude-plugin/marketplace.json` — optional single-repo marketplace entry so `/plugin marketplace add blader/humanizer` works.
- `scripts/validate-package.py` — dependency-free package and synchronization checks used locally and in CI.

## The maintenance contract

`SKILL.md`, `references/*.md`, and `README.md` must stay in sync. When you change behavior or content:

- **Patterns:** the catalog in `references/patterns.md` currently defines **33 numbered patterns**. If you add, remove, or renumber any, update the README pattern table, its "N Patterns Detected" heading, and every `§N`/`#N` cross-reference across `SKILL.md` and the other reference files in the same change. Keep numbering stable unless you are deliberately renumbering.
- **Reference map:** every file under `references/` must be listed in `SKILL.md`'s "Reference Files" section and registered in `validate-package.py` (`REFERENCES` and `LINE_BUDGETS`). If you add or rename one, update all three together.
- **Version:** `SKILL.md` frontmatter stores the version under `metadata.version`, `README.md` has a "Version History" section, and `.claude-plugin/plugin.json` has a `version` field. Bump them together so package metadata matches the skill. Keep the skill version under `metadata`; a top-level `version` key is not portable across Agent Skills hosts. (`marketplace.json` intentionally omits a version so `plugin.json` stays the package source of truth.)
- **Compatibility:** keep install and usage language harness-neutral. The skill should work in any agent harness that can load Markdown skill instructions; Claude Code, OpenCode, Codex, and other harnesses are examples, not limits.
- **Validation:** run `python3 scripts/validate-package.py`, `npx skills add . --list`, and `claude plugin validate .` before publishing.
- **Non-obvious fixes:** if you change the prompt to handle a tricky failure mode (a repeated mis-edit, an unexpected tone shift), add a short note to the README version history explaining what was fixed and why.

## Editing SKILL.md

- Preserve valid YAML frontmatter (formatting and indentation).
- The prompt below the frontmatter is the product. Edit it like a careful instruction document, not code.
