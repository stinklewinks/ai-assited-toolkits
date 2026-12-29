# Unity gameplay architecture

## Locate the rule and its lifecycle

| Need | Existing owner to inspect |
| --- | --- |
| Input and movement | Gameplay controller, input component or action callbacks, active maps or control schemes, and the project's physics component |
| Rules and deterministic calculations | Existing C# rule types or state machine, with components calling it through their normal entry points |
| Designer-authored data | Serialized fields, ScriptableObject assets, content data, and existing assembly definitions |
| Session lifetime and saves | Bootstrap, scene or service lifetime, and save or account boundary |
| Online rules and data | Actual service or networking stack, its authority and test environment, and local fallback |

Use MonoBehaviour and scene or prefab composition where behavior depends on Unity objects and their lifecycle. Use ordinary C# for rule logic when it can be exercised independently. Preserve constructor or Inspector expectations in existing callers. Treat ScriptableObject tuning assets as shared data with an explicit rule for runtime mutation. Use the project's save system for player persistence. [Unity ScriptableObject reference](https://docs.unity.com/en-us/engine/6000.6/script-reference/unityengine/scriptableobject)

## Trace one action through the game

1. Trace the physical input, action or UI callback, owning component, rule state, and presentation event. Match the project's configured input stack and package version.
2. For physics changes, verify how the project crosses between input sampling, frame updates, and fixed-step motion. Check reruns, scene reload, and cleanup for changed listeners, timers, coroutines, or static state.
3. Preserve serialized bindings when renaming a field, moving assets, or changing prefabs. Inspect the project's actual migration pattern and verify an existing scene or prefab after reload. [Unity serialization rules](https://docs.unity.com/en-us/engine/6000.0/manual/programming-environment/code-reload-serialization/script-serialization/rules)
4. For online features, state who computes the result, how retries are handled, and how to distinguish the editor test from a verified interaction with the intended environment. Use the existing fixtures or test accounts where applicable.

[Unity Input System documentation](https://docs.unity.com/en-us/com.unity.inputsystem/7.1.0/manual) is a versioned reference. Select the page matching the package installed in the project.

## Pick the lifetime explicitly

| State | Verify |
| --- | --- |
| Scene-local component | Scene initialization, enable or disable behavior, and delegate or coroutine cleanup when replaying or leaving |
| Session object or service | Which bootstrap creates it, which scenes keep it, and what resets it when starting another mode or signing out |
| Designer-authored data asset | Which consumers share it, where runtime copies or overrides live, and whether load or launch preserves authored values |
| Online result | Which service is authoritative for the mode, how a cached view refreshes, and how duplicate submissions or a missing response behave |

For Trivia Quest, verify the seeded game state and graph independently from UI and dice motion where possible. Check the player path through the actual board scene afterward, including the cue or UI path. For ranked trivia, trace the current client and service owner before test writes. A local result and a verified service result require different evidence.
