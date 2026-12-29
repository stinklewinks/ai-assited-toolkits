---
name: gamedev-playtest
description: Reproduce a game scenario, inspect gameplay and presentation, and report observed acceptance and regression results.
---

# Playtest the increment

1. Record the candidate, engine version, scene or map, launch mode, input device, resolution where relevant, and initial state. Use the real game entry point unless the approved brief specifies a test scene. Choose an isolated profile when play can change existing save data.
2. Follow the intended inputs through the loop. Check in-game feedback, navigation, result, and restart or replay as specified. For a changed physics or movement mechanic, use the intended camera and check the relevant collision, reset, and timing paths. For UI changes, inspect the populated and interactive states the player reaches, including focus where relevant.
3. Run the changed behavior and likely regressions. Select the scenarios that apply, such as retrying twice, continuing after a save/load or relaunch, testing alternative input, or trying the shortest strategy that could bypass the intended choice.
4. Record what ran and what was observed. Keep automated logic results, editor or headless runs, packaged builds, real-device results, and human judgments identifiable in the report. A launch or screenshot can show startup or visual state. A successful interaction requires observed input and resulting state.
5. End only the test sessions started for this task. Leave the Developer a reproducible scenario and evidence for each finding.

| Check | Environment and steps | Expected | Observed and evidence | Result |
| --- | --- | --- | --- | --- |
| Agreed check | Build or scene, device or mode, and reproduction steps | Player-visible or state result | Observation and artifact path where available | Passed / Failed / Not verified |

## Verdicts

- **PASS** when every required check passes with evidence at its requested level.
- **CONDITIONAL PASS** when the required checks pass and only explicitly non-blocking conditions remain. State each condition and its owner.
- **FAIL** when any required check has a confirmed failure or a blocking regression was reproduced.
- **NOT VERIFIED** when required evidence is missing and no required failure was confirmed. State precisely which capability, build, device, or human judgment is needed.
