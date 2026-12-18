# Implementation checklist
- Frontend: check state ownership, loading/empty/error states, accessibility and responsive behavior for affected flows. Reuse existing component contracts. Avoid bundling secrets in client code.
- API: trace request validation, authentication, resource-level authorization, response contracts and failure handling. Test negative cases.
- Database: check existing migrations and constraints, indexes, transactions, tenant boundaries and rollback or forward-fix strategy. Use disposable databases for tests; do not execute destructive migrations on live data.
- Dependencies: prefer installed libraries. For new dependencies, evaluate compatibility, maintenance, license, security and lockfile impact. Ask if required by project policy.
- Performance: profile or benchmark the relevant path where practical. Do not claim speedups without comparable measurements.
- Scope creep: report unrelated defects separately. Ask before changes with irreversible, externally visible or ambiguous impact.
- Handoff: identify files changed, behavior, tests and known risks. Follow an existing project progress file if the task requires it.
