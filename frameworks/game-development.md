# Game engine frameworks

Use this directory like the WebEngine framework series. The shared chapters define engineering decisions, evidence and ownership. Each engine's handbook maps those decisions to its native architecture, assets, MCP bridge, validation and benchmark cases.

| Engine | Identify the project | Framework | OpenCode skill |
| --- | --- | --- | --- |
| Unreal Engine | `.uproject` and `Config/` | [Unreal Engine](unreal.md) | `gamedev-unreal` |
| Unity | `ProjectSettings/ProjectVersion.txt` and `Packages/manifest.json` | [Unity](unity.md) | `gamedev-unity` |
| Godot | `project.godot` | [Godot](godot.md) | `gamedev-godot` |
| Blender | Assigned `.blend` path, scene, and version | [Blender](blender.md) | `gamedev-blender` |

## Engineering series

| Chapter | Decision it supports |
| --- | --- |
| [01 Philosophy](game-development/01-philosophy.md) | Player loop, human ownership, and original design |
| [02 Architecture](game-development/02-architecture.md) | Player intent, state ownership, content and presentation interfaces |
| [03 Declarative authoring](game-development/03-declarative-authoring.md) | Code and data boundaries in each engine |
| [04 Project manifest](game-development/04-project-manifest.md) | Portable, documented milestone contract |
| [05 Repository structure](game-development/05-repository-structure.md) | Source, metadata, generated content, and verification artifacts |
| [06 Engineering standard](game-development/06-engineering-standard.md) | The checks that define acceptance |
| [07 Enforcement](game-development/07-enforcement.md) | Editor validation, permissions, test gates and actual evidence |
| [08 Context packages](game-development/08-context-packages.md) | Provider-neutral inputs and specialist handoffs |
| [09 MCP](game-development/09-mcp.md) | Capabilities, write boundaries, and recovery |
| [10 Context efficiency](game-development/10-context-efficiency.md) | Task-specific loading and escalation of context |
| [11 Benchmarks](game-development/11-benchmarks.md) | Clean-room, existing-game and specialist trials |
| [12 Reference projects](game-development/12-reference-projects.md) | Winkles Interactive project patterns and worked cases |
| [13 Native-first implementation](game-development/13-native-first.md) | Engine configuration, reuse, explicit code, then dependencies |
| [14 Adoption roadmap](game-development/14-adoption-roadmap.md) | Evidence from framework adoption through a release candidate |
| [15 Studio principles](game-development/15-studio-principles.md) | Maintainer ownership and model independence |

## Choose what to read

- **Gameplay Architect and Gameplay Programmer.** Read the engine overview and gameplay reference for input, state ownership, serialization, and cross-scene lifetime. Trace the current project before proposing a pattern.
- **Animation Designer, Texturizer, VFX Designer, Level Designer, and Game UI Designer.** Read the engine overview and content reference for the native workflow and check the actual asset, renderer, project conventions, and cue contract.
- **Integration Developer and Reviewer.** Read the engine overview and verification reference. Add the gameplay or content reference when a finding crosses that boundary.

Load an engine's project contract when onboarding or changing the entry point, serialization or target configuration. Read its MCP chapter when the installed bridge or operation is uncertain. For evaluation work, pair its benchmark cases with [the shared grading method](game-development/11-benchmarks.md). The manifest and benchmark cases are documented forms and exercises for adoption.

## Source of truth

The accepted project brief governs the experience. Current source, imported assets, active configuration, and observed runtime behavior establish what the project does. Use version-matched official documentation for engine and package APIs. A provider's documentation describes its MCP implementation. The running tool schema establishes what can be called in the current session.

Keep project-specific decisions with their game. Use these guides to locate ownership and verify behavior. If project files and the open editor point at different roots, stop editor mutations until the target is resolved.

## Evidence across engines

1. **Target.** Record the exact game root, engine version, entry point, renderer or platform where relevant, and editor or bridge identity.
2. **Saved state.** Identify the assets and source changed, confirm references, and reopen the affected map, scene, prefab, or resource where persistence matters.
3. **Runtime.** Use the intended input path to exercise the behavior, its recovery path, and the regressions the brief names. Report what was observed from the player camera or UI.
4. **Target build.** When the milestone requires a package, launch the actual packaged player on the agreed environment. Keep automated, editor, and target-device results identifiable.
