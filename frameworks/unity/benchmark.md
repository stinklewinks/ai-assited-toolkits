# Unity acceptance cases

Follow the [shared benchmark method](../game-development/11-benchmarks.md). These cases define what to verify in a future run.

## Existing-game revision: Trivia! Royale populated question view

**Baseline.** Stage a disposable copy of Trivia! Royale. From `Assets/Scenes/MainMenu.unity`, navigate to an approved offline mode with an agreed question fixture. Capture short and long question/answer layouts in portrait and the interaction and result reached by a test player.

**Assignment.** Improve readability of the affected populated question view using the existing visual system. Use the project's UI view owner. Changes to the timer, correct answer, scoring, input action or game mode logic need their own scope.

| Step | Required observation |
| --- | --- |
| Launch from MainMenu and select the agreed mode | Player reaches the intended populated view through ordinary navigation |
| Render the fixture at two declared portrait sizes | Question and answer content are legible. Controls fit safe area and required touch or focus target dimensions set in the brief. |
| Select an answer, then repeat with timeout | Intended input and reveal happen. Score and next-question behavior still match the baseline rules. |
| Reopen the scene or prefab and repeat | Saved layout and bindings persist. Check a neighboring mode when the edited owner is shared. |

Use a fixture with a known clipping or overflow threshold as a negative control. Use the same inputs, size, safe area and question content on both candidates. Store screenshots and event results. Real touch and accessibility gates require an observation from the agreed device or assistive technology.

## Specialist delivery: Trivia Quest board finish

Use an assigned board asset and the approved `TQ_Palette` assets. Preserve the geometry, marker alignment, shared palette uses and movement route. Verify the finished look in the board camera and renderer after reimport. Deliver a traceable editable source, engine import and scope of any atlas change.

## Clean-room slice

Use the four-pickup fixture in an empty Unity workspace with the pinned editor and input setup. Require proper scene entry, durable prefab references, normal-game input, single credit per pickup, visible outcome and replay. For benchmark consistency, record the prior build or package cache state and the exact runner.
