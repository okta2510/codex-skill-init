# Bounded discovery
1. In Git, start with git status --short and git diff --stat; inspect staged changes separately when relevant. In non-Git projects, use a shallow listing.
2. Use rg --files and rg -n with narrow directories and patterns, or native equivalents. Prefer manifests over dependency trees. Exclude .git, node_modules, vendor, dist, build, .next, coverage, caches and secret files such as .env* or private keys. Do not use broad hidden/ignored search by default.
3. Inspect definitions, call sites and relevant tests. Use line ranges with enough surrounding context to understand scope. If search returns nothing, distinguish ignored files, wrong scope, unavailable tooling and an absent symbol.
4. Limit initial output to roughly 50–100 matches or a few hundred lines; treat these as heuristics, not hard limits. Narrow queries rather than truncating away relevant evidence.
5. Capture noisy commands to a private temporary log. Record the original exit code before extracting output; show error lines plus nearby context, and inspect the full log when needed. Avoid printing environment variables or credentials. Clean up only your temporary files.
6. For unexpected failures, broaden one dimension at a time (caller, configuration, dependency, environment). If evidence conflicts, favor current code and executable results over previous summaries.

Avoid estimating token savings without measured before/after usage. Context compression is not a reason to skip tests, instructions, security analysis or material exceptions.
