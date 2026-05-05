# Developer Portfolio Skill

A Codex Skill that turns a user-uploaded LinkedIn profile PDF/export into a GitHub Pages portfolio powered by [`yashrajnayak/developer-portfolio`](https://github.com/yashrajnayak/developer-portfolio), plus a polished GitHub profile README.

![Developer Portfolio Skill workflow showing LinkedIn export data becoming profile JSON, a portfolio site, a profile README, and gh CLI publishing](assets/readme/developer-portfolio-skill-flow.png)

## What It Does

- Extracts text from a LinkedIn PDF/export or pasted profile text.
- Guides Codex to normalize the source into `normalized-profile.json`.
- Generates `config.json` for the developer portfolio template.
- Generates a GitHub profile `README.md`.
- Publishes the portfolio repo and profile README repo when `gh` is authenticated and the user asks to push.

The skill does not scrape LinkedIn or bypass LinkedIn authentication. The uploaded export is the source of truth.

## Architecture

```mermaid
flowchart LR
  A["LinkedIn PDF/export"] --> B["extract_linkedin_pdf.py"]
  B --> C["normalized-profile.json"]
  C --> D["write_portfolio_config.py"]
  C --> E["write_profile_readme.py"]
  D --> F["developer-portfolio config.json"]
  F --> G["Portfolio repo: username.github.io"]
  E --> H["Profile README repo: username/username"]
  I["gh auth status"] --> G
  I --> H
```

## Install

Clone this repository into your Codex skills folder:

```bash
git clone https://github.com/yashrajnayak/developer-portfolio-skill ~/.codex/skills/developer-portfolio-skill
```

Then invoke it in Codex:

```text
Use $developer-portfolio-skill to build my portfolio from this LinkedIn PDF export.
```

## Skill Contents

- `SKILL.md` - Codex-facing workflow and guardrails.
- `agents/openai.yaml` - UI metadata for the skill.
- `scripts/extract_linkedin_pdf.py` - Extracts text from PDF, TXT, or Markdown exports.
- `scripts/write_portfolio_config.py` - Writes the developer portfolio template config.
- `scripts/write_profile_readme.py` - Writes the GitHub profile README.
- `references/profile-schema.md` - Normalized profile schema and mapping rules.
- `references/github-publish.md` - Safe GitHub CLI publishing flow.

## Publishing Flow

The skill checks GitHub CLI authentication before any write:

```bash
gh auth status
gh api user --jq .login
```

If authenticated, it can help create or update:

- `<username>.github.io` from [`yashrajnayak/developer-portfolio`](https://github.com/yashrajnayak/developer-portfolio)
- `<username>/<username>` for the GitHub profile README

Before pushing generated files, the skill instructs Codex to inspect diffs, run available validation, and scan for local machine paths.

## Companion Project

This skill is designed as the automation companion to [`developer-portfolio`](https://github.com/yashrajnayak/developer-portfolio). The template provides the static site. This skill turns a LinkedIn export into the site configuration and GitHub profile README needed to launch it.
