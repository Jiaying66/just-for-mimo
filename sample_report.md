# Sample Output

## Plan
1. Read changed files and dependency graph.
2. Run tests and collect failing stack traces.
3. Ask Reviewer Agent to classify issues by severity.
4. Ask Fixer Agent to generate a minimal patch.
5. Ask Reporter Agent to summarize the PR impact.

## Review
- Missing edge-case handling in parser when input is empty.
- Test coverage does not include malformed payloads.
- README command examples are outdated.

## Suggested Patch
A unified diff patch is generated in `mimo_agent.patch`.
