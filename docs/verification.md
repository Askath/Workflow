# Verify the baseline

- Run `just doctor TARGET` from Workflow with the same optional skills as setup. It checks selected skill files, known template placeholders and the presence of a justfile. It cannot verify live services or agent discovery.
- Confirm the agent sees each applicable skill once. Check Feder registration, project ID, ten skills and template access. Confirm the merged instructions preserve the approval requirement.
- Run `just --list` in the target and exercise applicable build and test recipes. Check the Blood compiler and skill where used. Verify Raven integration or record the UI guidance for other stacks.
- Review the diff for unexpected changes, credentials, personal paths, database files and note contents.
- Report actual results. Mark unverified items pending. Stop before implementation.

```text
Stack and platforms
Feder connection, project and template
Skills installed, reused, updated or conflicting
AGENTS.md and just recipes
Blood and Raven applicability
Checks run and outcomes
Pending items and next action
```

For changes to Workflow itself, run `just test` from its root. The test uses temporary projects and a temporary home directory.
