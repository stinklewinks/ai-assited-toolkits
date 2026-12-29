# Unreal MCP capability and operation guide

Epic's tool-search documentation describes a discovery pattern with toolset listing, schema description, and invocation. Follow the exposed tool schemas for the installed build. Native Epic and third-party bridges may use different entry points and capabilities. [Epic's Unreal MCP guide](https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor)

| Need | Preflight and read back |
| --- | --- |
| Project inspection | Verify the endpoint through the intended editor and match the `.uproject` and active map. Similar `/Game/` paths can exist in different projects. |
| Level and actor read | Find the relevant scene toolset or operation, confirm world and actor identifiers, and read only the area or actors in scope. |
| Blueprint write | Verify whether the tool edits the graph, defaults, a preset, or only the placed actor. Take the smallest scoped operation. Compile and review the result in the Blueprint and affected map. |
| Map or asset write | Check dirty packages, editor mode, target and save coverage. Read back references, then reopen affected content where persistence matters. |
| PIE and captures | Confirm that the bridge can start or observe the intended world, distinguish editor preview from player camera, and exercise the requested action. Use native editor verification for unavailable controls. |

## When the result is ambiguous

1. Keep the current target and what the last call attempted. Read the exact package, graph node, or actor before repeating a mutation.
2. If there is a lost connection or port collision, corroborate which project owns the server before reconnecting. Arcadium and Sim World have used the same port. Verify identity after switching editors.
3. When tool results cannot expose references or graph behavior reliably, use the project's supported inspector or editor workflow. Record the evidence available and the missing verification.

For a plan or review, prefer read-only queries. If a visible check needs PIE, use the agreed map, runtime fixture and test actions. Keep project writes with the authorized owning role.
