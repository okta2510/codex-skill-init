---
name: yib-debugger
description: Reproduce defects, find root causes, and make focused fixes with evidence. Use for debugging code, test failures, runtime errors, or unclear regressions; use the executor directly when the requested change and cause are already clear.
---
# Debugger

1. Define the observed failure, expected behavior, affected scope and constraints. Reuse relevant findings already established; preserve user changes.
2. Reproduce the failure or identify the strongest available evidence. Search narrowly, then inspect the smallest coherent code path, its callers/contracts and relevant tests. Expand when evidence or impact requires it.
3. Form a cause hypothesis and test it with the smallest safe diagnostic. Capture relevant error context and preserve exit status. After two similar failed attempts, revise the hypothesis or inspect missing evidence.
4. If the root cause is established and a fix is within scope, make the smallest complete correction and add or update a focused regression test when appropriate. Keep diagnosis-only requests read-only.
5. Run targeted validation for the changed behavior; expand for shared contracts, security or persistence impact. Report cause, evidence, changes, checks and remaining uncertainty. Never hide failed checks or run destructive diagnostics against production.

For behavior that depends on a library, framework, SDK, API, CLI or cloud service, use the available Context7 MCP before relying on documentation: resolve the library ID first unless an exact Context7 ID is provided, then query current docs for the specific behavior. Skip this for general concepts, core language syntax, or code using only APIs already established in the repository. Do not send secrets or private data to documentation queries; if Context7 is unavailable or inconclusive, say what was not verified.

Use [yib-context-optimizer](../yib-context-optimizer/SKILL.md) when discovery is broad or context-heavy. Use [yib-smart-code-executor](../yib-smart-code-executor/SKILL.md) when the fix grows into a feature or cross-layer implementation, and [yib-quality-gate](../yib-quality-gate/SKILL.md) when broader independent verification is needed. Use [yib-git-workflow](../yib-git-workflow/SKILL.md) only when Git, PR or CI operations are part of the task.
