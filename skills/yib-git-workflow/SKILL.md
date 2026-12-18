---
name: yib-git-workflow
description: Inspect Git changes, prepare scoped commits, manage explicitly authorized branch or remote operations, review PRs and diagnose CI failures. Use for Git, pull request and CI tasks; not for routine edits that do not request Git operations.
---
# Git workflow

- Start with read-only state: current branch, status, staged/unstaged diffs and relevant history. Check the intended target and distinguish user changes from your own.
- Keep work on the requested branch. Do not create/switch branches, commit, push, merge, open PRs, deploy or change access settings unless authorized by the user or established project policy.
- Stage explicit paths or hunks only; inspect staged diff and new files for unrelated work, secrets, generated files and large artifacts. Avoid blanket staging.
- Before a requested commit, verify scope and required checks. Use a meaningful, atomic message consistent with repository conventions. If checks cannot run, report that limitation and follow project policy.
- Before a requested push, verify destination and branch. Never force-push, bypass hooks, rewrite shared history or reset/clean/discard user work without specific informed authorization.
- For PR review, inspect base-to-head diff, required CI checks and unresolved findings. For CI debugging, identify the failing job, exact revision, relevant log excerpt and reproduction; fix the cause, not the gate.
- Report branch, commit or PR only if observed; distinguish local success from remote CI and deployment status. Do not claim a push, merge or release succeeded without confirmation.

Read [references/operations.md](references/operations.md) for conflicts, CI or remote actions.
For a CI failure whose root cause is unclear, use [yib-debugger](../yib-debugger/SKILL.md); use [yib-quality-gate](../yib-quality-gate/SKILL.md) when verifying a fix or release readiness.
