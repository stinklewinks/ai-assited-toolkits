---
name: gamedev-unreal
description: Work in an Unreal Engine project through its installed editor MCP tools, Blueprint or C++ workflow, and Play In Editor or packaged checks.
---

# Unreal Engine

Read `.opencode/frameworks/unreal.md` from the game workspace when present. Otherwise read `~/.config/opencode/frameworks/unreal.md`. Use its task table to select the relevant project contract, gameplay, content, MCP, verification, or benchmark reference.

## Target the editor

- Read the `.uproject`, engine association, plugins, relevant config, project source, and entry map. Verify the actual running editor version when accessible, especially in source builds or projects with a custom engine association.
- In Epic's tool-search mode, discover toolsets, describe the matching scene or asset toolset and its schema, then use the exposed invocation tool. Read the current level with its scene tool. Validate project identity via a project-details read if available. A map like `/Game/Maps/Main` can exist in several projects. If metadata is unavailable, corroborate the endpoint with the intended editor's connection or process before writing. [Epic's tool-search documentation](https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor#tool-search)
- Record the map and game mode, pawn or controller, renderer, and input configuration where relevant. Inspect unsaved packages and whether Play In Editor is already running.

## Implement

- Prefer the project's existing gameplay ownership and composition. Check the active GameMode and any per-map overrides before changing pawn or controller setup. When the project uses Enhanced Input, confirm how the relevant input actions and mapping context reach the intended player.
- Use Blueprint components, data assets, and editor-exposed properties for the configuration the project expects. Add C++ or Blueprint behavior according to the established boundary and the scope of the feature.
- Make map and binary asset changes through sanctioned editor tools or the team's editor workflow. Check placement, scale, collision, references, and overrides in the actual map. Compile changed Blueprints and C++ as appropriate. Save the touched packages and reopen the map to confirm wiring. Use the project's full build and reload path where incremental compilation cannot validate type or asset changes.

## Verify

- Run the intended map or normal game entry through PIE. Check possession, input, camera, collision, results, and reset where relevant. Check the Output Log and confirm the correct world or player instance for multiplayer tests. PIE-time actor changes need an explicit durable edit and save if they are part of the deliverable.
- Use a packaged build for target-dependent validation. Check the correct startup map, cooked assets, controls, and runtime logs. [Unreal packaging guide](https://dev.epicgames.com/documentation/unreal-engine/packaging-your-project)
- If a particular toolset is unavailable, continue with supported source edits, builds, or editor operations that fit the brief. Leave binary asset or PIE checks unverified if they cannot be performed through a compatible route.
