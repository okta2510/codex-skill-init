---
name: yib-project-memory
description: Resume phased development, checkpoint a long session, maintain concise project progress, record durable technical decisions or prepare handoff for another agent. Use when the user asks to resume or document project state, or at a meaningful milestone; not for every minor edit.
---
# Project memory

- Adopt existing project documentation conventions; do not create duplicate trackers. Prefer PROGRESS.md for status, DECISIONS.md for durable decisions and HANDOFF.md for a temporary next-session summary only when needed.
- Resume by reading the relevant latest status and checking Git state and referenced files. Treat notes as fallible; verify branch, diff, commit, pending work and validation evidence before continuing.
- At checkpoints, update the affected status instead of appending repetitive histories. Record scope, current state, concrete changes, validation results, blockers and the next action. Distinguish planned, implemented, tested and released.
- Keep durable decisions separate: context, choice, alternatives, tradeoffs and when to revisit. Do not record transient chatter or guesses as facts.
- Keep handoffs short (aim for one screen), point to files or symbols rather than pasting implementation, preserve unresolved risks and explicit constraints. Never store credentials, private user data or raw logs with sensitive content.
- Preserve user-authored documentation. Do not commit or publish memory files without authorization.

Copy only the needed template from [assets/PROGRESS.md](assets/PROGRESS.md), [assets/DECISIONS.md](assets/DECISIONS.md) or [assets/HANDOFF.md](assets/HANDOFF.md). Read [references/resume.md](references/resume.md) only for stale or conflicting notes.
For a resumed defect, use [yib-debugger](../yib-debugger/SKILL.md) if its cause is unresolved; use [yib-context-optimizer](../yib-context-optimizer/SKILL.md) when repository discovery or session context is substantial.
