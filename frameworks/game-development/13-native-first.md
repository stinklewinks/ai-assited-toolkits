# Native-first implementation

1. **Use engine configuration and composition.** Inspect the scene, map, prefab, component, resource, input mapping, renderer and existing project settings. If changing a native setting provides the required behavior, test through the normal player flow.
2. **Reuse the project's current building blocks.** Locate the owner whose behavior already matches the feature. Adapt its existing interface before introducing a parallel input, save, animation, material or effects system.
3. **Write scoped logic when the rule needs it.** Use clear engine-native code or graphs for algorithms, timers and state. Keep tunable inputs visible to designers and keep output cues consumable by specialists.
4. **Add a dependency for a concrete gap.** Record the specific capability, supported engine and target, upgrade implications, and evidence that the project needs it.

Use explicit native data and code boundaries. For a reusable prop interaction, data can describe its name, feedback assets, use permission or cooldown. Logic determines eligibility, transition and persistence. Revisit the split if an editable asset grows into an opaque rule engine.

Record why a broader pattern is justified when the brief changes serialization, package structure, or runtime ownership. Check existing assets and callers after migration.
