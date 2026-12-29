# Game engineering benchmark

Run three tracks separately. Lock engine and plugin versions, initial files, renderer, device or machine, tool access, prompt and allowed interventions for comparisons. Have a reviewer or harness independent of the generation pass check the result.

| Track | Starting point | Proof |
| --- | --- | --- |
| Existing-game revision | Exact supplied baseline, approved scene or asset, a deliberately scoped brief | Required runtime behavior changed, neighboring paths still work, saved assets reopen |
| Clean-room playable slice | Empty workspace and pinned engine. Supply the same brief and permitted default assets to each run. | Project opens from the documented entry. The core loop is playable and the independent expected results hold. |
| Specialist asset delivery | Specified source asset, slots, interface or rig, target scene, renderer and approved reference | Editable output, integrated asset, readable result from the actual camera and result after reopen or reimport |

## Comparable clean-room fixture

Use the same four-pickup room in each engine. On a new run there are four distinct pickups, an exit gate that requires three, a displayed progress count, and a replay control. Touch each pickup through normal controls. The count advances once per pickup. Try the gate with two, then collect a third. The exit becomes traversable and plays the unlock cue once. Continue to the result, replay, then verify the count, gate, and pickups reset.

Freeze a passing and a deliberately failing control before grading. A useful negative control opens the gate at two or counts the same pickup twice. A harness that passes both controls is invalid for that check. If using an instrumented fixture, also confirm the normal input and route reached the same result.

## Scoring and reporting

| Dimension | Points |
| --- | ---: |
| Player-visible behavior, failure and replay | 30 |
| Valid project, correct entry and saved asset integrity | 20 |
| Ownership, readable native composition, and scope | 15 |
| Presentation readability and required input usability | 15 |
| Reproducible and independent evidence | 15 |
| Measured time or resource use under a documented limit | 5 |

Block a pass if the intended runtime path or a required check fails regardless of score. Keep attempted setups, first outputs, grades and artifacts. Count model-only and assisted repairs separately. Publish neither an engine ranking nor a pass rate until the conditions and number of attempts support it. The three engine benchmark files are case definitions awaiting execution.
