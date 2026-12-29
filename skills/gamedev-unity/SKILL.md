---
name: gamedev-unity
description: Work in a Unity project using its installed MCP bridge, scenes and prefabs, C# compilation, and Play Mode or player-build checks.
---

# Unity

Read `.opencode/frameworks/unity.md` from the game workspace when present. Otherwise read `~/.config/opencode/frameworks/unity.md`. Use its task table to select the relevant project contract, gameplay, content, MCP, verification, or benchmark reference.

## Target the editor

- Read `ProjectSettings/ProjectVersion.txt` and the relevant package manifest and lockfile. Identify the project's render pipeline, input system, active scene and build target when relevant.
- In Coplay MCP, discover the available project and editor resources. The provider exposes instance, project and readiness resources with URIs such as `mcpforunity://instances`, `mcpforunity://project/info`, and `mcpforunity://editor/state`. Use only the URIs listed by the running server. If more than one editor is connected, select or route to the exact instance before reading the active scene or modifying anything. Confirm whether the relevant asset is open in a scene or prefab stage. [MCP for Unity provider](https://github.com/CoplayDev/unity-mcp)

## Implement

- Use the project's established prefabs, scenes, components, and ScriptableObjects where they own behavior or tuning. Preserve `.meta` GUIDs, scene references, prefab overrides, and input bindings. Use supported asset moves and editor scene or prefab tools when changing serialized ownership.
- After C# edits, wait for compilation and any reload to settle. Inspect Console errors before adding a component of the new type or running Play Mode. Resolve missing references in the actual scene or prefab and save only the intended assets.
- Use the project's actual Input System actions, active control scheme, event routing, and camera setup when testing UI or movement. Check render pipeline and package APIs against installed project assets or version-matched docs before introducing dependencies.

## Verify

- Reopen saved assets for durable wiring. Enter Play Mode from the agreed scene or bootstrap. Exercise the requested player actions, inspect the Console, and check reload, restart, or repeat-play behavior when relevant. Record Play Mode state separately from saved scene and prefab state.
- For a build, use the project's build pipeline or applicable Unity 6 build profile. Verify included scenes, target settings, and the player log. Launch the player on the agreed platform and use the real input device when required. [Unity build profiles](https://docs.unity.com/en-us/engine/6000.0/manual/building-and-publishing/build-settings/build-profiles)
- If MCP cannot interact with the editor, use compatible source changes and the project's existing test runner or command-line workflow where available. Check project locks before launching a second Unity process against the workspace. Report inspector wiring, Play Mode, and player checks at the level actually observed.
