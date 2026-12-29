# Godot gameplay architecture

## Find scene and state ownership

| Need | Start with |
| --- | --- |
| One actor's behavior | The actor's scene, root node or script, and the child nodes it composes |
| Scene-to-scene communication | Named signals and references set by the parent or current coordinator |
| Designer tuning and shared data | Exported properties and typed Resources used by the project |
| Cross-scene lifetime | Existing autoload or game bootstrap where the project needs one |
| Persistence or multiplayer | Existing save format or multiplayer ownership and synchronization path |

Prefer explicit node and scene composition. Keep scene-local dependencies within the scene or pass them through the owning parent. A Resource may be shared by multiple instances. Decide where each instance's mutable state lives and test more than one instance if the work affects shared data. [Godot scene organization](https://docs.godotengine.org/en/stable/tutorials/best_practices/scene_organization.html) · [Godot Resources](https://docs.godotengine.org/en/stable/tutorials/scripting/resources.html)

## Trace a game action

1. Start with the project's Input Map. Follow the action through the owning node and rule. For UI changes, check focus and which handlers consume the input.
2. Separate frame-driven presentation from physics-step movement where appropriate. Check pause and process modes when a timer, transition, scene change, or gameplay handler can run while the game is paused. [Idle and physics processing](https://docs.godotengine.org/en/stable/tutorials/scripting/idle_and_physics_processing.html)
3. Define the data or signal other roles consume and when the effect ends. When a scene or node is removed, check cleanup, reconnection after reload, and which state survives.
4. Follow the project's GDScript or C# conventions. For C#, confirm the compatible .NET editor, SDK, and project build flow before promising runtime or export checks.

## Pick the lifetime explicitly

| State | Validate when it changes |
| --- | --- |
| Node or scene instance | Spawn a second instance and confirm local mutable state stays separate. Exercise freeing it or leaving the scene. |
| Shared Resource | Confirm which scene instances reference it and which need their own mutable copy. Verify any stored designer value after reload. |
| Active scene and autoload | Start via project entry and directly into a test scene where both paths are supported. Switch scenes and confirm a new run has the intended app-level state. |
| Timer or signal during transitions | Trigger during a transition or pause if relevant. Verify the subscriber stopped receiving stale work after the owning scene ends. |
| Authority and persistence | Use the existing save or multiplayer path. Report the peer, run state and content version involved when a result depends on them. |

For a reusable pickup, the scene can own shape, prompt and appearance, while the round owner decides whether the pickup counts. Emit one scoped event or signal after the result and let UI and VFX handle feedback. Test the pickup scene as part of the actual started round.
