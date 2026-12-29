# Just

Use [just](https://just.systems/man/en/) for project commands.

- Install [just](https://github.com/casey/just) if missing and verify it with `just --version`.
- Create or extend a root-level `justfile` as the standard entry point for project commands. Wrap the actual compiler, package manager or build tools rather than replacing them.
- Provide consistent recipes such as `just build`, `just test`, `just check`, `just lint`, `just fmt` and `just run` where applicable. Add setup or development recipes when useful. Do not invent commands or add empty recipes.
- Preserve existing recipes. Use `just --list` to validate and discover them, and verify applicable recipes against the project's real tooling. Record them in the agent instructions and use them in CI where practical.
