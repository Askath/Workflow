# Workflow

Prepare a repository for agent-assisted development. Use Feder for planning, just for project commands, Blood where practical, and Raven for interfaces.

## Quick start

Open the target repository in your coding agent and paste this prompt.

```text
Bootstrap this project using https://github.com/Askath/Workflow.
Follow its README, preserve existing configuration, install applicable
skills and verify setup. Report outstanding issues and stop before
product implementation.
```

## Setup for agents

1. **Discover.** Inspect the target's instructions, manifests, build commands, platforms and installed skills. Ask only for missing requirements. Keep an existing stack unless a change is justified.
2. **Bootstrap.** Clone Workflow outside the target or reuse a trusted checkout. Install [just](docs/just.md) and Python 3.9+ if needed. Run the commands below from Workflow with the target's absolute path. Review the [skill selection rules](skills/README.md) for optional skills.
3. **Configure.** Connect [Feder MCP](docs/feder.md). Merge [AGENTS.template.md](AGENTS.template.md) into existing instructions, preserving local guidance and resolving conflicts with the user. Fill in the verified project ID, stack and real commands. Create or extend the target [justfile](docs/just.md). Follow [Blood](docs/blood.md) only where applicable and [Raven](docs/raven.md) for UI projects.
4. **Verify.** Run the checks and [report results](docs/verification.md). Bootstrap covers tooling and configuration only. Leave product code and Feder notes untouched.
5. **Plan and approve.** When implementation is requested, save an Implementation plan in Feder using `fill-out-template`. Share the draft and wait for explicit approval. If Feder or the template is unavailable, report the blocker.
6. **Implement.** Work within the approved scope, record progress in the plan and run the agreed checks.

```sh
# From the Workflow checkout
just setup /absolute/path/to/project
# After completing the configuration in step 3
just doctor /absolute/path/to/project
```

Setup installs missing skills and creates an absent AGENTS.md. It leaves existing instructions, MCP registration and project recipes to the agent. Review reported conflicts before continuing.

[Tool references](docs/tools.md) · [Skill maintenance](skills/README.md) · [Verification checklist](docs/verification.md)
