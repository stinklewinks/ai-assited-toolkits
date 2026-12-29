# Godot acceptance cases

Follow the [shared benchmark method](../game-development/11-benchmarks.md). Keep the first result, accepted scope, version, renderer, and initial fixture state intact for review.

## Existing-game revision: NumberFall repeat-start check

**Baseline.** Use a disposable NumberFall checkout with the executable matching the project. The configured UID resolves to `NumberFall.tscn` in the inspected checkout. It places a spawner and a node using `PlayerInput.gd`. `Main.gd` contains scoring, lives and pause logic. Verify whether and how that script is wired in the running scene before treating those rules as implemented. Establish what start, input, and restart or relaunch actually do in a visible run before selecting the revision.

**Assignment.** Improve the approved start or reset behavior so a second run begins from the agreed fresh state. Keep controls and geometry in scope by specifying what the player observes if they change. Confirm the owner of any spawner, timer, and screen state before editing.

| Step | Required observation |
| --- | --- |
| Launch the project's default entry | Correct scene, controller or view and expected first-run state |
| Take the agreed input through the normal route | Action produces the observable response named in the brief |
| Restart or relaunch as the brief requires, twice | Only the intended state and spawner or timer activity remains in the new run |
| Reopen the affected scene or resource | Changes persist and parser or import output contains no new blocking error |

Select a failure control that leaves an old run active or a stale state visible. Verify that the same steps catch it before assigning grades. Use logs or diagnostic state to count callbacks when needed, alongside actual input and view evidence.

## Specialist delivery: Compatibility-rendered prop or cue

Use a small assigned scene from a disposable fixture with the Compatibility renderer. Provide the specific texture, AnimationPlayer clip, or cue brief and use the matching discipline. Verify the outcome at the intended view scale after reimport and in the game. Keep other instances unaffected if the changed resource is local. Use a renderer-supported implementation.

## Clean-room slice

Implement the shared fixture in an empty Godot workspace. Pin the engine binary and renderer. Require a saved main scene, an input route the player can exercise, one credit per pickup, visible gate outcome and replay. Export only if the trial calls for it. Confirm packed-scene references and compare the running player result to the same fixture contract as the other engines.
