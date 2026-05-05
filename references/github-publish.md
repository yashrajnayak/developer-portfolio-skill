# GitHub Publishing Flow

Use this flow only after generating reviewable portfolio and profile README drafts.

## Auth Check

```bash
gh auth status
gh api user --jq .login
```

If auth fails, stop and ask the user to run:

```bash
gh auth login
```

Do not ask the user to paste tokens into chat.

## Portfolio Repo

Default repo: `<github-username>.github.io`.

If the repo does not exist:

```bash
gh repo create <github-username>.github.io \
  --public \
  --template yashrajnayak/developer-portfolio \
  --clone
```

If the repo exists:

```bash
gh repo clone <github-username>/<github-username>.github.io
```

Then copy the generated `config.json` into the repo and run:

```bash
npm run validate
npm run build
git status --short
```

Commit and push:

```bash
git add config.json css/bundle.css js/bundle.js robots.txt sitemap.xml site.webmanifest
git commit -m "Build portfolio from LinkedIn profile"
git push origin main
```

Adjust staged files if the repo differs from the current developer-portfolio template.

## Profile README Repo

Default repo: `<github-username>/<github-username>`.

If the repo does not exist:

```bash
gh repo create <github-username> --public --clone
```

If the repo exists:

```bash
gh repo clone <github-username>/<github-username>
```

Copy the generated profile `README.md`, inspect current repo contents, then:

```bash
git add README.md
git commit -m "Update profile README from LinkedIn profile"
git push origin main
```

## Safety Rules

- Do not force-push.
- Do not delete user files unless explicitly requested.
- Do not overwrite existing README content without summarizing what will change.
- Before pushing portfolio files, check for local machine paths. Use the template's `npm run validate` when available.
- If any repo has uncommitted user changes, pause and ask whether to merge, branch, or stop.
