# Unity framework

## Establish the project

| Inspect | Establish |
| --- | --- |
| `ProjectSettings/ProjectVersion.txt`, manifest and lockfile in `Packages/` | Editor build and exact package versions |
| `ProjectSettings/`, Graphics and Quality settings, relevant pipeline assets | Built-in pipeline, URP or HDRP, active renderer and graphics settings |
| Project build profile or build settings, first scene, and bootstrap | Actual player entry and supported targets |
| Current Editor scene, prefab stage, Game View, and Console | Editing target, compilation status, and what the current run represents |
| Input settings, actions and UI event configuration | Enabled input implementation, active action map or control scheme, and intended device |

Reuse project conventions for scene management, serialized data, assembly boundaries, and test commands. Verify package APIs against installed packages or their version-matched documentation. A package in the manifest establishes a dependency. Verify the actual component or resource uses it.

## Route the work

| Task | Reference |
| --- | --- |
| Build profile, scene entry, package pinning and asset identity | [Project contract](unity/project-contract.md) |
| C# rules, scene lifecycle, input, serialized state, or online boundaries | [Gameplay architecture](unity/gameplay.md) |
| Prefabs, animations, texture imports, UI, or renderer effects | [Content pipeline](unity/content.md) |
| Unity instance routing, compilation and scoped editor operations | [MCP operations](unity/mcp.md) |
| Console, Test Framework, Play Mode, or player builds | [Verification and builds](unity/verification.md) |
| Existing-game edit, specialist asset delivery, or clean-room slice | [Acceptance cases](unity/benchmark.md) |

## Connect through MCP

- Inspect the installed bridge and its OpenCode server entry. Where the Coplay bridge is installed, use its connected instance list, project information and active scene. Select the exact instance before writing, especially when more than one project is open. Other Unity MCP providers may expose different discovery resources. [MCP for Unity](https://github.com/CoplayDev/unity-mcp) · [Coplay transport modes](https://github.com/CoplayDev/unity-mcp/blob/beta/website/docs/architecture/transports.md)
- Verify whether the target is a scene, prefab asset, or Prefab Mode stage. After script changes, wait until compilation and reload settle before attaching new component types or testing in Play Mode.
- Distinguish connected Editor, available tool groups, and actual runtime input. For device checks, verify that the test used the requested hardware and build.

The [shared engineering series](game-development.md#engineering-series) covers the project manifest, evidence gates, context and review across engines.

## Local example

Trivia! Royale uses portrait UI, URP with 2D and board rendering paths, and the Input System. Read its current package versions and test through the normal entry scene. A board effect and a menu effect may run under different renderers in the same game.
