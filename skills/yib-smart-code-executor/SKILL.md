---
name: yib-smart-code-executor
description: Implement scoped code changes, bug fixes or features using existing repository conventions, focused discovery and minimal coherent patches. Use for implementation; not for read-only review, release actions or standalone planning.
---
# Smart code executor

1. Read applicable repository instructions. Inspect current worktree and preserve user changes. Define the intended behavior and boundaries; clarify only consequential ambiguity.
2. Locate the entry point, relevant implementation, contracts, callers and tests. Prefer existing abstractions and dependencies. For a bug, reproduce or identify evidence of the root cause before changing code.
3. For multi-file or high-risk work, outline a short ordered plan and acceptance criteria. For simple fixes, proceed directly.
4. Implement the smallest complete solution, including required error paths and tests. Keep public interfaces compatible unless the requested change requires otherwise. Do not add dependencies, refactor unrelated modules or rewrite whole files without a demonstrated need.
5. Treat incoming data as untrusted; enforce authorization server-side, validate at boundaries, handle errors and avoid logging secrets. Do not mask failures with blanket catches, unsafe casts, or disabled checks.
6. Review the actual diff, including new files, against the scope. Run relevant validation; expand it when shared behavior or risk changes. Report actual results. Do not silently commit, deploy or modify production systems.

Use [yib-debugger](../yib-debugger/SKILL.md) first when the defect or its root cause is unclear. Use [yib-quality-gate](../yib-quality-gate/SKILL.md) when independent or broader verification is needed.

Read [references/implementation.md](references/implementation.md) only for cross-layer changes, unfamiliar architecture or risky implementation.
