# Workflow

A reusable starting point for new projects with an AI coding agent. Prefer Blood for implementation, Feder for project knowledge and planning, Raven for interface design, and `just` as the build and task runner.

## Quick start

Open your new repository in Codex or another coding agent and paste:

```text
Bootstrap this project using https://github.com/Askath/Workflow.
Read its README and follow the complete setup instructions.
Use its AGENTS.md template to configure this repository.
Prefer Blood where practical, connect Feder MCP and install its
agent skills, use a justfile for build and development commands,
and use Raven for UI design if this project has a UI.
Ask for missing information, preserve existing configuration, and
verify the setup. Create all implementation plans in Feder and
wait for my explicit approval before implementing anything.
```

## Tooling

| Tool | Purpose | Documentation |
| --- | --- | --- |
| [Blood](https://github.com/anomalyco/blood) | Preferred implementation language | [Website](https://blood-lang.org) · [Getting started](https://github.com/anomalyco/blood#get-started) · [Language guide](https://github.com/anomalyco/blood/blob/dev/docs/guide/README.md) · [Agent skill](https://github.com/anomalyco/blood/blob/dev/skills/blood/SKILL.md) · [Examples](https://github.com/anomalyco/blood/blob/dev/examples/README.md) |
| [Feder MCP](https://github.com/Askath/Feder-MCP) | Project notes, requirements, plans and templates | [Setup and compatibility](https://github.com/Askath/Feder-MCP#compatibility-and-upgrades) · [Agent skills](https://github.com/Askath/Feder-MCP#feder-agent-skills) · [Planning walkthrough](https://github.com/Askath/Feder-MCP/blob/main/.agents/skills/fill-out-template/walkthrough.md) |
| [Raven](https://github.com/Askath/raven) | Shared design system and reusable UI components | [Installation](https://github.com/Askath/raven#install-in-an-angular-app) · [Component catalog](https://raven-angular-docs.electdell33.chatgpt.site/) · [Storybook](https://raven-angular-docs.electdell33.chatgpt.site/storybook/index.html) · [Figma](https://www.figma.com/design/2K4DloDzXiWtLCpFI7aKT6) | 
| [just](https://github.com/casey/just) | Unified build and development task runner | [Manual](https://just.systems/man/en/) · [Installation](https://github.com/casey/just#installation) |

Raven's hosted previews are private. If they are unavailable, use the repository's [local build instructions](https://github.com/Askath/raven#build-locally).

## Setup instructions for coding agents

Follow these steps in the **target project**, not in this Workflow repository. Inspect the existing files, dependencies and agent configuration first. Ask for the project requirements and target platforms if they are unknown. Use upstream documentation for version-specific setup and do not install redundant tooling.

### Agent guidelines

Use [AGENTS.template.md](AGENTS.template.md) as the baseline for the target repository's `AGENTS.md` (or equivalent agent instructions). If the target already has instructions, merge the baseline while retaining project-specific guidance; ask about conflicts. Fill in the verified Feder project ID, chosen technology stack and actual verification commands as they become available. Do not invent missing values.

All implementation tasks require a saved Feder **Implementation plan**, created with the [fill-out-template skill](https://github.com/Askath/Feder-MCP/blob/main/.agents/skills/fill-out-template/SKILL.md), and explicit user approval of that plan. No implementation may begin without confirmation. If Feder is unavailable, stop before implementation and explain the blocker.

### 1. Blood — implementation

```text
Set up Blood from https://github.com/anomalyco/blood and read its skill.
```

- Prefer Blood for new implementation where the requirements and target platform are supported. Reuse an existing stack where migration would be unjustified.
- Verify that the compiler works, and pin the project's compiler version using the documented project configuration.
- Explain any limitations before choosing a fallback language or framework. Blood is pre-alpha and its cryptography and TLS are unaudited; do not use those implementations in production.

### 2. Feder — project knowledge and planning

Run the agent on the machine that holds the Feder library. A remote agent without access to the local library must report the setup as pending, not create a replacement database.

```text
Set up the Feder MCP server and all Feder agent skills for this repository.

1. Ask for the path to the Feder-MCP source folder and my preferred
   Feder project if you don't have them.
   If I need the source, download the matching source archive from
   https://github.com/Askath/Feder-MCP and extract it outside this repository.
2. Check for Node.js 24.12+ or 26, Git, pnpm and mcp/server.mts. Confirm Feder has run once.
   Run pnpm install --frozen-lockfile and pnpm run install:service in Feder-MCP. Never create
   a new database or copy my notes into the working repository.
3. Inspect this agent's existing MCP settings. Register a local stdio
   server named feder with the absolute Node executable and the absolute
   path to mcp/server.mts as its only argument. In Codex use
   codex mcp add feder -- "<absolute node path>" "<absolute server path>".
   For another harness use its native MCP settings. Let the server discover
   the database automatically. Preserve an existing library override.
   Only if discovery fails or I use a custom profile, ask for the folder
   shown by Feder's File → Open Database Folder and append that directory
   as a separate argument after the server path.
   Keep personal paths out of version control. Reuse matching settings.
4. Install the feder-* and fill-out-template directories from Feder-MCP's
   .agents/skills into this repository's .agents/skills for Codex or the
   equivalent skills directory for this harness. Include supporting files.
   Preserve unrelated settings and ask before replacing customized files.
5. Check the server registration and all ten SKILL.md files. If a restart
   is needed, tell me how to continue in a new session. Once connected,
   call list_projects, match my chosen project and record its short ID
   in AGENTS.md or the harness equivalent, preserving existing guidance.
   Offer to restrict the connection to that project with FEDER_ALLOWED_PROJECTS
   and use FEDER_READ_ONLY=1 for research-only use. Explain that global templates
   in other projects require explicit access to their owning project.
   Report what changed and any checks still pending. Do not edit notes.
```

Follow the [upstream compatibility instructions](https://github.com/Askath/Feder-MCP#compatibility-and-upgrades) for matching versions and upgrades. Feder MCP targets local SQLite, not the cloud library.

### 3. Raven — interface design

```text
Read the Raven design system and installation instructions at
https://github.com/Askath/raven. Use Raven as the visual baseline
for any user interface in this project. Reuse its components and
theme where compatible. For unsupported stacks, implement the
same design tokens and styling principles in the chosen toolkit
instead of adding an incompatible dependency.
```

- For compatible Angular apps, install the matching Raven package using its documented method, including the required theme, Tailwind configuration and fonts. Keep the versioned package and lockfile reproducible.
- For Blood or other non-Angular apps, reference Raven's design tokens, typography, spacing, surfaces and light/dark appearance. Raven currently provides Angular components and Tailwind styles, not native Blood components.
- Keep the interface consistent across modes; verify readability, contrast, keyboard interaction and reduced-transparency behavior where applicable.
- Skip UI dependencies for projects without a user interface.

### 4. just — build and task runner

- Install [just](https://github.com/casey/just) if missing and verify it with `just --version`.
- Create or extend a root-level `justfile` as the standard entry point for project commands. Wrap the actual compiler, package manager or build tools rather than replacing them.
- Provide consistent recipes such as `just build`, `just test`, `just check`, `just lint`, `just fmt` and `just run` where applicable. Add setup or development recipes when useful; do not invent commands or add empty recipes.
- Preserve existing recipes. Use `just --list` to validate and discover them, and verify applicable recipes against the project's real tooling. Record them in the agent instructions and use them in CI where practical.

### 5. Verify the baseline

Before implementing features:

- [ ] Blood is installed, its skill has been read, and a minimal check or test passes where Blood is used.
- [ ] Feder MCP is registered and its ten skills are available; the correct project's short ID is recorded in the agent instructions.
- [ ] Raven is installed or its design guidance is recorded for the chosen UI stack, when applicable.
- [ ] A root `justfile` exposes the project's applicable build and verification tasks.
- [ ] The `AGENTS.md` baseline is installed or merged, with the verified project ID, chosen stack, verification commands and mandatory Feder planning/approval rules.
- [ ] Personal paths, credentials, databases and note contents remain outside version control.
- [ ] The agent reports what changed, what was verified and any outstanding setup steps.

Do not start implementation or modify Feder notes during bootstrap. Once the baseline is ready, create a Feder Implementation plan for the requested work and wait for the user's explicit approval.
