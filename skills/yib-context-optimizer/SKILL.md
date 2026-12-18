---
name: yib-context-optimizer
description: Reduce unnecessary context, tool output and repeated discovery when debugging, working in a large repository, or resuming a long session. Use for explicit context optimization or investigation with substantial unknown scope; not for trivial single-file edits.
---
# Context optimizer

- Establish the task, acceptance criteria and current scope. Respect applicable instructions and required evidence; economy never overrides safety or correctness.
- Prefer one bounded discovery pass: working directory, relevant instruction files, changed paths, manifest and symbol/path search. Reuse results already in the conversation.
- Search for filenames and symbols before reading. Read the smallest coherent section plus its callers, contracts and nearby tests. Expand when uncertainty or impact warrants it.
- Exclude dependency trees, binaries, generated artifacts, caches and secret files from routine discovery. Include ignored files only when relevant and authorized. Never print secrets.
- Combine related independent read-only queries when useful; keep output bounded. Do not combine dependent steps if that obscures errors. Capture noisy logs locally, show the relevant failure context and preserve exit status.
- After two similar failed attempts, change the hypothesis or inspect missing evidence before retrying.
- For a long task, keep a brief working summary of known facts, changed paths and open questions. Do not reread unchanged evidence unless its version or relevance changed.
- Report outcomes, evidence, blockers and the next step; omit routine narration and duplicate code.

Read [references/discovery.md](references/discovery.md) only for large scans, noisy logs or context pressure. When diagnosis is the main task, use [yib-debugger](../yib-debugger/SKILL.md); load other skills only when their work is part of the task, not for context reduction alone.
