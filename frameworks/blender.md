# Blender production framework

Use Blender for editable models, materials, rigs, animation, and shot assembly. Start with the full path to the assigned `.blend`, the Blender version, the active scene and view layer, and the versioned destination. Get the target engine and import contract when delivering an asset to a game.

| Assignment | Read |
| --- | --- |
| File ownership, dependencies, and versioning | [Project contract](blender/project-contract.md) |
| Modeling, UVs, materials, lighting, and interchange | [Content pipeline](blender/content.md) |
| Rigging, actions, camera, and shot delivery | [Animation pipeline](blender/animation.md) |
| Editor attachment, tool permissions, and background inspection | [MCP and background operation](blender/mcp.md) |
| Saved state, frame evidence, and engine imports | [Verification](blender/verification.md) |
| Asset, shot, and recovery exercises | [Acceptance cases](blender/benchmark.md) |

Use `/blender-check <file or shot>` for read-only preflight and `/blender-asset <brief>` for an assigned asset pass. For a character performance, use `/perform <brief>` and select the assigned `/wi-*` specialist from the Workforce roster. For a game handoff, use [the shared engineering series](game-development.md#engineering-series) and the target engine's import and runtime checks.
