# WebEngine AI Toolkit v0.1.0 — additive preview

This ZIP is an **additive overlay**, not a replacement for your OpenCode setup. It contains three commands and one skill. It does not modify `opencode.json`, `AGENTS.md`, model providers, MCP services, or your existing agents.

## Install
1. Back up your OpenCode configuration.
2. Copy the `commands/` and `skills/` contents from this archive into your OpenCode configuration directory (typically `~/.config/opencode/`), preserving folder structure.
3. Ensure your existing `webengine-architect`, `webengine-developer`, and `webengine-reviewer` agents and `webengine-compliance` skill are installed.
4. Restart OpenCode or reload its configuration; run `/webengine-doctor` and verify actual command/skill discovery in your installed version.
5. Run `/webengine-create Build Corner Slice, a premium pizza ordering application` and review the plan. Approval is required before implementation.

## Caveats
- This package has been statically checked, **not tested in a live OpenCode runtime**.
- `webengine-create` coordinates phases by explicit handoff; automatic cross-agent delegation is not guaranteed.
- Existing global config may need schema migration; the toolkit does not change it.
- The installed WebEngine source remains authoritative for API support.
