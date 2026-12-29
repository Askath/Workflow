# Agent Guidelines

## Project

- **Feder project ID:** `<FEDER_PROJECT_ID>`
- **Technology stack:** <STACK>
- **Verification commands:** <JUST_RECIPES>

## Planning and approval

- Use the configured Feder project as the source for requirements, decisions and plans. Read relevant notes before proposing changes.
- Every implementation task, including fixes, refactors and tests, must have an **Implementation plan** in Feder. Use the `fill-out-template` skill and the existing Implementation plan template.
- Inspect the repository, resolve questions, and document scope, affected files, phases, acceptance criteria and verification commands. Save the draft in Feder and share its reference with the user for review.
- **Never implement anything without explicit user confirmation of the plan.** A task request, draft, existing approval tag or answered planning question does not by itself authorize implementation.
- Before approval, only perform read-only investigation and prepare the Feder plan. Do not modify project files, scaffold features, run migrations or make implementation commits. Explicitly requested baseline tooling setup is separate from product implementation.
- If Feder, its template or the configured project is unavailable, report the blocker and stop before implementation. Do not substitute a local Markdown plan.
- On approval, record the approved revision and scope. On resume, reread the plan and verify the current user request authorizes continuation. Obtain renewed confirmation for scope changes.

## Implementation

- Work only within the approved plan. Update phase progress and check results in the same Feder note using the skill's revision-safe workflow.
- Prefer Blood where practical; follow its agent skill. Explain limitations before proposing a different stack.
- Use Raven as the visual baseline for UI work. Reuse its compatible components and tokens.
- Use a root-level `justfile` as the standard build and task runner. Run applicable build, test, check, lint, formatting and development tasks through `just` recipes; maintain those recipes as tooling changes.
- Preserve existing project conventions and unrelated changes. Keep personal paths, credentials and Feder library data out of version control.
- Run the agreed verification commands; report failures and deviations honestly. Mark the Feder plan complete only when all approved phases and checks are finished.

## Engineering practice

- Reuse existing code and platform features. Keep changes focused on the approved task. Avoid speculative abstractions.
- For behavior changes, write a focused failing test first. Verify the fix with affected tests and run the agreed lint, formatting and build checks. Report anything skipped.
- For UI changes, verify keyboard access, focus, contrast and WCAG AA with automated accessibility checks and visual inspection. Capture screenshots when practical.
- Use CodeGraph for callers and dependencies when available. Use context-mode to summarize large logs and multi-file investigations.
- Keep requirements, decisions and plans in Feder. Use Projectmem for technical failures, attempts, proven fixes and recurring pitfalls when available. Keep secrets and note contents out of logs.
- When asked to commit, review the diff and use Conventional Commits unless the repository specifies another convention. Respect branch protections and never push without authorization.
