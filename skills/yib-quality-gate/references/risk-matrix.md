# Gate selection
Mandatory repository/CI gates always take precedence. Select additional checks from observed impact.

| Change | Minimum evidence | Expand when |
|---|---|---|
| Docs only | Diff, links/examples as applicable | Executable examples or config |
| Isolated logic | Targeted regression/unit test, relevant lint/typecheck | Shared callers or contracts |
| UI | Relevant component tests/build and affected interaction | Routing, state, accessibility, responsive flows |
| API/auth | Contract, negative cases, authorization and integration tests | Shared middleware, permissions or tenant isolation |
| DB/schema | Migration on disposable data, constraints and integration tests | Compatibility/rollback, backfill, production readiness |
| Dependencies/build/CI | Relevant install/build/test pipeline using lockfile | Runtime, security or platform impact |
| Release | Required full gates on intended revision, review and migration checks | Deployment policy, observability, rollback |

Use existing tools (for example package scripts, pytest, go test, cargo test) only after checking repo conventions. Report command, exit code or CI identity and revision. For security, look for cross-tenant access, injection, unsafe rendering, secret exposure and unsafe network/file use where applicable. Never infer no vulnerabilities simply because a scanner passes. For performance, record baseline, environment, workload, measurement and uncertainty.
