# Feder

Use the [Feder-MCP compatibility and installation guide](https://github.com/Askath/Feder-MCP#compatibility-and-upgrades) for the version matching the desktop app. Keep the source checkout outside the target.

1. Check for an existing `feder` connection and reuse it when compatible. Run on the machine with the existing local SQLite library. If only a cloud library or remote machine is available, mark setup pending. Never create a replacement database or copy notes into the project.
2. Follow upstream prerequisites and service installation. For Codex, register a missing local stdio server with `codex mcp add feder -- "<absolute node path>" "<absolute path to mcp/server.mts>"`. Use the harness equivalent elsewhere. Preserve existing library overrides. Prefer automatic discovery. If necessary, append the directory from File > Open Database Folder as a separate argument. Keep personal paths out of Git.
3. Install missing [Feder skills](https://github.com/Askath/Feder-MCP#feder-agent-skills) from the matching distribution, including supporting files. Check global and project locations first. Keep customized versions and report conflicts. Verify all ten skills, including `fill-out-template`. Restart the agent if needed.
4. Call `list_projects`, confirm the intended project and record its short ID in AGENTS.md. Offer `FEDER_ALLOWED_PROJECTS` to restrict access. Templates in other projects require access to their owning project. Use `FEDER_READ_ONLY=1` for research, then arrange write access before planning.
5. Verify the Implementation plan template is accessible without editing notes. Follow the [planning walkthrough](https://github.com/Askath/Feder-MCP/blob/main/.agents/skills/fill-out-template/walkthrough.md) after bootstrap.
