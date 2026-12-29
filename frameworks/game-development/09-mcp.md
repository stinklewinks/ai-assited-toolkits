# MCP tool contracts and safe editor operations

Treat these as operations the workflow needs. Discover the real provider's methods, schemas, and permissions in the current session.

| Operation | Evidence before using the result |
| --- | --- |
| Inspect project | Read-only response pinned to the intended project and instance. Establish version and active map or scene where available. |
| Inspect asset or graph | Exact asset identity, type, scope, and state. Confirm whether the query saw saved or unsaved content. |
| Change asset | Accepted scope, mutation arguments, ownership, and a plan for save and reopen. Use the narrowest supported operation. |
| Build or validate | Actual runner, configuration, output and failure evidence. Confirm whether it validates source, content, or gameplay. |
| Run and observe | Verified editor or player process, intended entry and input path, and the available observation channel. |

Keep plan and review read-only except for agreed test operations. Tool annotations are a discovery aid. Check the specific method and its side effects, especially for mixed-purpose tools, dispatchers, shell execution and editor scripts. Runtime play can affect saves or network services, so use the approved fixture or environment.

After a timeout, query current state before retrying the same write. Identify the assets or processes that may already have changed. If a bridge can inspect and save a scene but cannot exercise gameplay, hand the runtime check to the engine workflow and report the missing capability.

[OpenCode MCP configuration and permissions](https://opencode.ai/docs/mcp-servers/) describe the client-side routes. Use the [engine directory](../game-development.md) for provider details.
