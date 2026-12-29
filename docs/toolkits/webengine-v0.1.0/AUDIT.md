# WebEngine AI Toolkit — static audit and first implementation

## Scope and limits
Reviewed the uploaded archive `opencode.zip` (431 non-directory entries). This is a **static audit**. No live OpenCode execution, library source verification, runtime installation, or end-to-end benchmark was performed.

## Inventory
- Root categories: AGENTS.md (1), README.md (1), agents (13), commands (174), docs (3), frameworks (25), instructions (6), opencode.json (1), resources (17), service.json (1), skills (189).
- SKILL.md files: **15** total; **9** under canonical `skills/`; **6** elsewhere.
- Existing core commands: `webengine-plan`, `webengine-build`, `webengine-audit`, `webengine-handoff`, `webengine-industry`, `webengine-release`.
- Existing primary agents: `webengine-architect`, `webengine-developer`; reviewer is `mode: all`.

## Findings
1. **HIGH — Portable config**: `opencode.json` selects a personal Ollama model and contains local Unity/Unreal/Blender MCP endpoints. Do not ship it as a default public replacement config.
2. **HIGH — Schema validation required**: current agent files use `permissions` arrays and config uses `mcp.servers`; compatibility with the target OpenCode version must be checked against its installed schema. This audit does not assert runtime failure.
3. **HIGH — No evidenced orchestration**: existing `webengine-build` and `webengine-plan` commands are short single-agent entry points. A staged approval/handoff workflow is now provided, but cross-agent automation remains unverified.
4. **MEDIUM — Skill placement**: 6 `SKILL.md` files live outside the top-level `skills/` directory, including nested bundles; discovery is not guaranteed. Inspect before moving or deleting anything.
5. **MEDIUM — Design quality gate**: existing workflow does not guarantee a source-verified, industry-specific visual specification and human screenshot approval. Added `/webengine-design` and a new lifecycle skill.
6. **MEDIUM — Missing capability evidence**: no live check of installed Juice/Sig.js/Nectarine/Seltzer APIs was performed; capability registry should be generated from actual package source in the target repository, not guessed.
7. **LOW — Existing instruction references**: all 6 listed instruction paths were present in the archive.

## Implemented in this overlay
- `/webengine-create`: staged planning, design, approval, implementation handoff, independent review, remediation, and acceptance.
- `/webengine-design`: premium design specification grounded in verified Juice capabilities.
- `/webengine-doctor`: read-only installation and compatibility diagnostics.
- `webengine-application-engineering` skill: lifecycle standards, evidence requirements, and explicit stop conditions.
- `INSTALL.md`: non-destructive installation instructions.

## Next validation gates
1. Confirm command/skill discovery with the installed OpenCode release.
2. Check configuration and agent permission syntax against the installed schema.
3. Run `/webengine-doctor` against a real WebEngine checkout.
4. Run Corner Slice planning and approve design before implementation.
5. Benchmark the generated application with tests, screenshots, human visual review, and an independent reviewer.

## Distribution decision
**PREVIEW / NOT YET PUBLIC-RELEASE READY** until the runtime, schema, and acceptance gates above pass.
