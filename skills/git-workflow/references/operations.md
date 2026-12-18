# Git operations
- Inspect with git status --short --branch, git diff, git diff --cached, git log -n 5; narrow by path when useful. Use git diff --check for whitespace errors. Untracked files are not in diffs: inspect relevant ones separately.
- Stage only named paths or reviewed hunks; verify unrelated staged changes before committing. If the index already contains changes from the user, ask before modifying or committing them.
- Check the configured upstream and destination before network actions. Avoid printing remote URLs that contain credentials; redact sensitive values.
- On non-fast-forward or divergent history, inspect and report; do not auto-rebase or merge without authorization. On conflict, preserve both sides and clarify ambiguous intent.
- Diagnose CI using the exact commit, workflow/job/step and a bounded log excerpt. Distinguish deterministic failures from infrastructure or flaky checks. Re-run only when justified.
- Never commit credentials, .env files, tokens or private keys. If a secret already entered history, inform the user privately and recommend rotation plus an authorized cleanup plan; deleting it from a working tree is not enough.
- For release, follow project protection rules and required checks. No direct main-branch merge, production migration or deployment solely because a local check passed.
