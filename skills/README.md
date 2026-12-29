# Workflow skills

Run these recipes from Workflow. Replace TARGET with an existing project directory. Supply the same optional names on each run.

```sh
just setup TARGET
just install-skills TARGET rex tangled
just update-skills TARGET rex tangled
just doctor TARGET rex tangled
```

Setup also creates AGENTS.md from the template if missing. Install copies missing directories, including supporting files, into the target's `.agents/skills/`. Update also replaces unchanged Workflow-managed copies when their source changes. Doctor is read-only. Review skills before using them.

| Selection | Skills |
| --- | --- |
| Always | clean-code, commit |
| Angular | angular-file-structure |
| Angular, Electron, React, Next, Vue or Svelte | frontend-design |
| Electron | electron-apps |
| Playwright | playwright-best-practices |
| Axum | axum-development |
| docmd | docmd-skills, docmd-writer |
| Storybook with a JetBrains .idea directory | author-storybook-jetbrains, discover-storybook-jetbrains |
| Explicit opt-in | rex, tangled, open-requirements |

Detection checks root package.json dependencies and devDependencies and direct axum declarations in Cargo.toml. For workspaces, aliases or new projects, pass missing skill names explicitly. Selection never removes previously installed skills.

The installer compares same-named folders in project and home `.agents/skills` and `.codex/skills` directories, respecting CODEX_HOME. Identical copies are reused. Duplicate directories, differing unmanaged copies and local edits require review and cause a nonzero exit. Keep the preferred copy and reconcile differences manually. Only project copies with a matching `.workflow-sha256` stamp are eligible for automatic updates. Restart the agent if needed.

Install [Feder skills separately](../docs/feder.md). Codex maintains its own system skills.

## Sources

[clean-code, commit and axum-development](https://github.com/sickn33/agentic-awesome-skills/tree/59dcd9ffad12a0b5e52a708f90e5a9de94aa04a8/skills) are unchanged copies from agentic-awesome-skills. See each directory for attribution and license terms. Axum Development by ShianMike uses [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The commit skill covers Sentry conventions where requested. Follow the target project's commit rules.
