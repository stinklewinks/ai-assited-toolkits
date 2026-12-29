# Unreal gameplay architecture

## Find the state owner

| Need | Start with |
| --- | --- |
| Match rules, spawning, and authoritative flow | Active GameMode, including overrides. In networked play, GameMode exists on the server. |
| Shared match state or per-player values other participants need | GameState or PlayerState as used by the project. Trace actual replication and initialization. |
| Player input, possession, and movement | PlayerController, possessed Pawn or Character, and their components. Confirm which object gets replaced on respawn. |
| State across map loads during one running game | Existing GameInstance or subsystem if appropriate. For state across launches, find the project's SaveGame or backend path. |
| Reusable behavior and designer tuning | Existing Actor Components, Blueprint classes, data assets, or tables that own the behavior. |

The owner determines when a mechanic starts, resolves, cancels, and resets. Keep UI, animation, effects, and audio downstream from the state or cue. In a Blueprint-first game, prefer readable existing Blueprint logic and test at that boundary. Add C++ when the task calls for a source-level change, a reusable native type, or another concrete project need. [Gameplay Framework quick reference](https://dev.epicgames.com/documentation/unreal-engine/gameplay-framework-quick-reference-in-unreal-engine)

## Trace a player action

1. Identify the active player, possessed pawn, and control mode. In projects using Enhanced Input, trace the Input Action, Mapping Context, context priority and activation, then the receiver and trigger event.
2. Trace the transition through the rule owner and capture the baseline. Check relevant failure paths such as same-frame input and overlap, repeated triggers, loss of possession, map travel, or a timer ending.
3. Define the published state or cue with its parameters and lifetime. Coordinate animation markers or root motion before they influence movement, collision, or a gameplay window.
4. For networked behavior, test the owning client, server, and a relevant other client. Check the mode, player count, and replication direction. Add latency or reconnect scenarios when the change depends on them.

[Enhanced Input](https://dev.epicgames.com/documentation/unreal-engine/enhanced-input-in-unreal-engine) · [Game Mode and Game State](https://dev.epicgames.com/documentation/unreal-engine/game-mode-and-game-state-in-unreal-engine)

## Blueprint and C++ boundaries

| Change | Preferred native owner | Regression to try |
| --- | --- | --- |
| One level's threshold or destination | Existing level config instance or data asset | Another level still uses its own values. Expected map travel uses the correct asset. |
| Same gated interaction on multiple actor types | Reuse or extend the project's existing component or interface | Test one real instance of each changed consumer. Check repeats and only one outcome per intent. |
| Stateful interaction surviving map travel | Existing GameInstance, subsystem, save or server authority as appropriate | Travel out, re-enter, and restart. Compare carried versus freshly initialized values. |
| New native API consumed by Blueprint | Native module with a small and explicit Blueprint-facing surface | A Blueprint derived before the change compiles and reads the correct defaults. |

Before changing a shared Blueprint, inspect the target graph and the Class Defaults, child types and placed overrides. Name and reproduce the actor that owns completion. If the rule runs on overlap, test duplicate or repeated overlaps and decision order when two events occur in the same approach.

For a networked change, verify owner and server paths separately. Observe a late join or replicated state refresh where the brief calls for it. A one-time VFX cue and the durable state that reconstitutes the view after join can have different delivery semantics.
