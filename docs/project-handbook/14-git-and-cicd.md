# Git, GitHub and CI/CD

The public repository received sanitized project history after a prepublication screen. The old private files stayed in the original work area. Preserve public commit ancestry and avoid rewriting the published RC1 tag. A docs-only change can be checked by comparing names and contents with the deployed commit.

```powershell
git status --short
git log --oneline -10
git diff --name-only 7115d7d 11032f9
gh run list --limit 5
gh release view v1.0.0-rc.1
```

[Guest P0 checks](../../.github/workflows/guest-p0.yml) runs on push or PR. It cancels older runs for the same ref and uses read-only content permission. The verify job runs Python correctness lint, Pytest, lockfile installation, Vitest, TypeScript/Vite, and Chromium with a local Uvicorn process. Package-and-audit checks Python runtime advisories, npm advisories and portable Compose. The [deployed revision](https://github.com/Hemanth9336/RetirementIQ/actions/runs/46916150662) and [hosted evidence revision](https://github.com/Hemanth9336/RetirementIQ/actions/runs/46922597419) both passed.

A tag identifies the selected source and a GitHub release attaches the reproducible source archive and SHA256 manifest. Check the public release status independently from a local tag. CI validates changes. Render deployment remains an explicit manual operation. Disabled automatic deployment keeps documentation pushes from rebuilding or changing active service settings.
