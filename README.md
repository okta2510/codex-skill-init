# Codex Context Toolkit v1.0.0
Six lightweight, instruction-only engineering skills for personal Codex use. Designed for multi-repository work, phased delivery, security and maintainability. No API keys, external services, network downloads, or package installation required at runtime.

## Install globally
Extract the ZIP (or clone this repository) into a normal folder. Requires **Python 3.8+** (standard library only).

By default:
- **Skills** install to `~/.agents/skills` (including on Windows).
- **Global instructions (`AGENTS.md`)** are optional (`--with-agents`) and install to `CODEX_HOME` (default `~/.codex`).

Do not install duplicate copies into multiple skill discovery locations.

### macOS / Linux
From the project folder, preview first with `--dry-run`, then install:
```bash
# Preview (skills + global AGENTS.md)
bash install.sh --dry-run --with-agents

# Install skills + global AGENTS.md
bash install.sh --with-agents
```
To install **skills only** (skip `AGENTS.md`):
```bash
bash install.sh --dry-run
bash install.sh
```

### Windows (PowerShell)
From the project folder:
```powershell
# Preview (skills + global AGENTS.md)
.\install.ps1 --dry-run --with-agents

# Install skills + global AGENTS.md
.\install.ps1 --with-agents
```
If script execution policy prevents the wrapper, run the Python installer directly (do not weaken security settings):
```powershell
py -3 install.py --dry-run --with-agents
py -3 install.py --with-agents
```
Use `python` instead of `py -3` if that is how Python is installed. Omit `--with-agents` for skills only.

### Existing config or custom paths
The installer refuses differing existing skill folders or `AGENTS.md` and never overwrites them. It checks all requested targets before writing. Identical installs are skipped. If `AGENTS.override.md` exists, optional `AGENTS.md` installation stops rather than changing instruction precedence. Manually review and merge existing instructions; don't blindly append a duplicate block.

```bash
python3 install.py --skills-dir /path/to/skills --codex-home /path/to/codex --dry-run
```

For errors during copying, earlier completed installs can remain; fix the reported cause and rerun. Do not run concurrent installers or edit target directories while installing. No administrator rights required.

- **Update:** back up the affected skill directory outside any Codex discovery folder, then install the new copy.
- **Uninstall:** move the six named directories you installed outside the discovery path; leave your other skills and `AGENTS.md` alone. Manually remove only the supplied global rules if desired.

## Use
Open the Codex Skills selector or type a skill name prefixed with a dollar sign:
| Task | Example |
|---|---|
| Large repo / noisy failure | Use $yib-context-optimizer to locate the auth regression with minimal discovery. |
| Debug and focused fix | Use $yib-debugger to reproduce the auth regression, find its cause and make a focused fix. |
| Feature or fix | Use $yib-smart-code-executor to fix tenant filtering, preserve existing APIs and add a regression test. |
| Resume milestone | Use $yib-project-memory to resume M03 from PROGRESS.md; verify current branch and pending work. |
| Validate | Use $yib-quality-gate to verify the changed API and report required CI checks. |
| Git / CI | Use $yib-git-workflow to inspect staged changes and diagnose failing CI. Do not commit or push. |

Use multiple skills only when each has a distinct role in the task. For example, use $yib-debugger to establish the cause, then $yib-quality-gate to verify a security-sensitive fix; use $yib-context-optimizer only if discovery is broad or noisy. For library or platform behavior during debugging, use the already configured Context7 MCP to resolve the library and fetch current docs. Do not load unrelated skills just to optimize context. The skills are guidance, not hard runtime controls or token budgets. They cannot override required instructions or guarantee usage reductions.

## Progressive disclosure
- Metadata: short targeted triggers, visible during skill discovery.
- SKILL.md: concise action workflow loaded when selected.
- references/: situational detail read only when needed.
- assets/: optional document templates for yib-project-memory.
- AGENTS.md: minimal baseline; optionally install once globally.

Use existing project conventions. Copy templates only as needed, not into every repository. Keep PROGRESS.md current, DECISIONS.md durable and HANDOFF.md short. Never store secrets in notes.

## Validation and measurement
Run the offline installer tests:
```bash
python3 -m unittest discover -s tests -v
```
On Windows use py -3 or python in place of python3. Test in a temporary directory first:
```bash
python3 install.py --skills-dir ./test-skills --dry-run
```
For actual efficiency, compare like-for-like tasks on the same model, reasoning setting, repo revision and available tools. Record input/output tokens (when exposed), tool calls, elapsed time, required gate results, regressions and retries. No benchmark savings are claimed. Windows PowerShell wrapper has not been executed on Windows; the shared Python implementation is tested on Linux.

## Official format references
- https://learn.chatgpt.com/docs/build-skills
- https://learn.chatgpt.com/docs/agent-configuration/agents-md
