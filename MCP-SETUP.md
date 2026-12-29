# Editor preflight

1. Open only the intended rehearsal project. Record full .uproject path, engine build, expected world and map, dirty packages and whether an output is active. Close or isolate external outputs before testing.
2. Check the existing WI unrealMCP entry first. The game pack records http://127.0.0.1:8000/mcp as a local example. Confirm the actual endpoint in this editor. Do not start a second bridge or overwrite user configuration. If needed merge only the verified entry into opencode.json and restart the session.

~~~json
{"mcp":{"unrealMCP":{"type":"remote","url":"http://127.0.0.1:8000/mcp","enabled":true}}}
~~~

3. Run /live-connect with the expected path and map. List available tools, inspect schemas and use supported reads to compare project identity, map, world type and an expected actor. If identity is ambiguous keep working on paper. Recheck after reconnect or map change.
4. Inventory per-operation support for level assets, Sequencer, Live Link, media, graphics, recording and profiling. Never assume an Unreal bridge controls OBS, DAW or hardware. For missing actions give an operator procedure and request a screenshot, log or recording.
5. For an assigned write capture original values, duplicate the affected assets, change one item, read back, save only the candidate and verify after reopening. On failure revert the candidate binding and preserve the original. Never invoke arbitrary console commands to bypass a missing tool.

[Unreal MCP](https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor)
