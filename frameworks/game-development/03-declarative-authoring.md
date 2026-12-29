# Declarative authoring and native composition

Use inspectable engine assets for composition and tuning. Use the existing script or graph owner for state transitions and decisions. Choose the smallest representation a maintainer can edit, verify, and understand later.

| Decision | Unreal | Unity | Godot |
| --- | --- | --- | --- |
| Reusable actor or screen composition | Blueprint class, component, widget, or level instance as established | Prefab, component, scene, or UI asset | Packed scene, composed nodes, Control scene, or theme |
| Designer tuning | Exposed Blueprint defaults, data assets, or data tables | Serialized fields or ScriptableObject assets | Exported fields or typed Resources |
| Device input | Existing Enhanced Input or project bindings | Existing Input Actions and control schemes or other project input stack | Input Map and node input handlers |
| Time-dependent outcome | Gameplay Blueprint graph or C++ owner | Gameplay component or C# rule service | GDScript or C# game-state owner |
| Ship target | Target and cooking settings | Build profile or project build pipeline | Export preset and templates |

For every editable value, record its unit, valid range, and owner where the project needs tuning. Keep imported or generated files attributable to their source. Before centralizing an override, list the assets that inherit the default and decide which should change. Reopen representative instances and confirm intended overrides persist.

Example: a timed door has an exposed open duration, an authored opening clip, and a rule that answers whether the door is traversable. A clip can visualize the interval. Collision transition timing needs an agreed state contract and a test from the player path.
