---
name: playwright-best-practices
description: Create, review, or refactor Playwright end-to-end tests and their supporting fixtures, page objects, and utilities.
---

# Playwright best practices

Inspect the existing suite, configuration, and project instructions before changing structure. Preserve existing behavior and coverage during refactors; run affected tests before changes and relevant checks afterward when practical.

- Group tests by feature or behavior and name scenarios clearly. Follow existing project naming conventions rather than imposing a new layout.
- Keep assertions and scenario intent visible in tests. Extract repeated locators and meaningful interactions into focused page objects when reuse makes them useful; prefer accessible role and label locators.
- Use fixtures for shared setup and teardown. Keep tests isolated, clean up resources even after failures, and use worker-scoped resources only when safe to share.
- Extract genuinely shared utilities and test data when they reduce duplication. Avoid speculative abstractions and empty framework folders.
- Reuse authenticated storage state only when appropriate. Keep state files out of version control and prevent shared accounts or mutable state from coupling tests.
- Use groups, tags, and parallel workers when they serve a real execution need. Verify shared data and external resources remain safe under parallel execution.
- Prefer Playwright's auto-waiting assertions and observable conditions over fixed sleeps. Keep accessibility checks and other existing coverage intact.

For Electron, preserve isolated application data and application teardown. Respect project-specific accessibility setup and runtime constraints.

Source: [Playwright Test Framework Structure: Best Practices for Scalability](https://medium.com/@divyakandpal93/playwright-test-framework-structure-best-practices-for-scalability-eddf6232593d).
