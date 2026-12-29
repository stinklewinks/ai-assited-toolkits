# Unity MCP capability and operation guide

Inspect the installed provider. Coplay's MCP for Unity supports different transports and instance-routing behavior. In a multi-editor session, verify the precise instance route and keep using it for dependent operations. Other providers may use a different transport or tool registry. [Coplay MCP for Unity](https://github.com/CoplayDev/unity-mcp) · [Coplay transport modes](https://github.com/CoplayDev/unity-mcp/blob/beta/website/docs/architecture/transports.md)

| Need | Preflight and read back |
| --- | --- |
| Instance and project read | Discover resources from the provider, confirm the connected project path and active scene or prefab stage |
| Object inspection | Identify the object by stable available ID or path. Request a small hierarchy page or the relevant components and properties. |
| Script changes | Inspect the Console and reload state. After writing scripts, wait for import, compilation and reload before assigning new types or starting Play Mode. |
| Prefab or scene write | Distinguish a prefab asset from an override or scene object. Confirm which serialized asset is dirty. Save and reopen the assigned asset and recheck references. |
| Play, logs, capture, input | Confirm tool visibility and what it observes. Game View, Scene View and a packaged player can show different results. Verify real controls where the requirement depends on them. |

## Recover by level

1. An OpenCode connection proves that the bridge responded. Read project identity and current editor readiness next. If the editor disconnected during compile, reselect the instance and recheck the interface.
2. If a tool writes to a scene and its result is unclear, read the object and saved scene first. Check dirty state before retrying. A missing runtime property after leaving Play Mode can indicate the edit occurred on a running instance.
3. If a cloud or device check is required, use the verified target and authorized test environment. Keep MCP/editor visibility evidence, device input, service state and packaged runtime results separate.

Use the least invasive capability available. Be explicit when a requested Game View interaction requires an editor workflow beyond the connected bridge.
