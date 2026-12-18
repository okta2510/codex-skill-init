---
name: yib-quality-gate
description: Verify code changes, review regressions, investigate failing checks or evaluate merge and release readiness using risk-based tests, security checks and reproducible evidence. Use for validation and code review; not for purely conceptual questions.
---
# Quality gate

1. Identify the change set, acceptance criteria, repo-defined checks and relevant CI workflows. Reuse results for the same unchanged revision and environment if sufficient.
2. Inspect the diff for correctness, compatibility, edge cases, security, and unintended changes. For a defect, seek a regression test.
3. Start with targeted checks on affected modules: lint, typecheck, tests or build as appropriate. Use project scripts and the existing package manager; do not invent commands, alter lockfiles or install dependencies silently.
4. Expand to impacted integration tests for shared contracts, auth, persistence, configuration or cross-module code. For merge/release readiness, run required full gates or verify their CI results on the exact revision; never substitute a narrow check for a mandatory gate.
5. Preserve command exit codes and evidence. A skipped, unavailable or flaky check is not a pass. Diagnose failure without weakening assertions, disabling checks or hiding output.
6. Check security-sensitive changes for authorization, input handling, secrets and dependency risks. Use non-production fixtures and do not run destructive tests on live systems.
7. Report findings by severity and file/line when known, checks with PASS/FAIL/BLOCKED/NOT RUN, and remaining risk. Claim readiness only if required evidence supports it.

Use [yib-debugger](../yib-debugger/SKILL.md) when a failure needs root-cause diagnosis or reproduction before gate selection. Use [yib-smart-code-executor](../yib-smart-code-executor/SKILL.md) if an authorized fix is part of the task.

Read [references/risk-matrix.md](references/risk-matrix.md) for risk-based gate selection or release review.
