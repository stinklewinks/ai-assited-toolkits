# Godot framework

## Establish the project

| Inspect | Establish |
| --- | --- |
| `project.godot` and running executable | Game root, feature tags, actual editor version, and standard or .NET build |
| `run/main_scene`, scenes, and autoloads | Normal entry, bootstrap, scoped test scenes, and persistent singletons |
| Rendering, Input Map, and physics settings | Compatibility, Mobile, or Forward+ renderer, input actions, and the relevant 2D or 3D setup |
| `addons/` if present, editor plugin settings, and project dependencies | Installed bridge or editor extensions and test runner |
| `export_presets.cfg` if present | Named presets, target, required templates, and resources in the export |

Resolve the main scene even when it is a UID. A feature tag describes project settings and compatibility. Confirm the actual executable when opening, importing, or exporting. Select docs for the version in use.

## Route the work

| Task | Reference |
| --- | --- |
| Engine choice, project entry, resource identity and exports | [Project contract](godot/project-contract.md) |
| Node and scene ownership, GDScript or C#, input, resource state | [Gameplay architecture](godot/gameplay.md) |
| Packed scenes, animation, imported materials, effects, and UI | [Content pipeline](godot/content.md) |
| Process bridge, editor plugin or native CLI fallback | [MCP operations](godot/mcp.md) |
| Script parsing, import, visible play, or export | [Verification and exports](godot/verification.md) |
| Existing-game edit, specialist asset delivery, or clean-room slice | [Acceptance cases](godot/benchmark.md) |

## Connect through MCP

- Identify whether the installed bridge launches Godot processes for an explicit project path or attaches to a running editor. Confirm the supported version and exact project target using a read-only query.
- With a process-oriented bridge such as Coding-Solo's, query the engine version and project info for the directory containing `project.godot`. A project-level read through this bridge confirms a project path. For an editor plugin, also corroborate the editor session and active scene.
- Check the available schemas for scene writes, gameplay launch, input simulation, logs, and captures before promising those capabilities. A bridge may launch a visible game without providing controls or observation beyond runtime logs. [Coding-Solo Godot MCP](https://github.com/Coding-Solo/godot-mcp)

The [shared engineering series](game-development.md#engineering-series) covers the project manifest, evidence gates, context and review across engines.

## Local examples

NumberFall and Hackermans both declare the Compatibility renderer in their project files. Their main-scene and feature settings differ. Check each project before reusing an effect or launch command. [Godot renderer capabilities](https://docs.godotengine.org/en/stable/tutorials/rendering/renderers.html)
