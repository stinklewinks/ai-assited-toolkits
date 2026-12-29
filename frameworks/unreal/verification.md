# Unreal verification and packaging

1. **Compile and save.** Check the intended Blueprint class and dependencies, and compile changed native modules through the project's build path when relevant. Record errors from the Output Log. Use a full editor restart or build when the edit requires validation outside an incremental compile.
2. **Reopen the map or asset.** Verify that class references, components, scripts or graphs, and affected packages persist. For generated or partitioned scenes, check changed actor packages. Note any editor-only diagnostic that inspected a different map from the game entry.
3. **Run the real loop.** In PIE, establish the world and player context. Exercise possession, input, camera, collision, state transition, and reset as applicable. Use the project's automation or functional tests for repeatable checks. A property inspected in the editor does not prove the player experienced it in PIE.
4. **Run a package when the brief calls for it.** Use the project's normal build target, configuration and cooking settings. Verify the actual startup map, loaded content and platform inputs in the resulting executable. Record the artifact and game log.

| Symptom | First comparison |
| --- | --- |
| Wrong pawn or no input | Configured game map versus editor map, World Settings override, possession, and active input context |
| Mutation reported but reopened asset differs | Preview or PIE instance versus saved editor package, dirty package list, and external actor changes |
| Works in PIE but fails in a build | Cooked map and assets, soft references, editor-only dependencies, and target build or configuration |

## Build and release handoff

Use the project's packaging settings, Project Launcher profile, or established AutomationTool invocation. If adapting an invocation, locate the existing project target and confirm the build, cook, stage and package choices before changing them. A successful cook and a playable artifact are separate observations.

Capture editor build, project path, commit or local snapshot, selected map, configuration, platform and artifact location. Retain target logs. When evaluating performance, name hardware, resolution or screen percentage, quality, scenario and measurement interval. Use the project's profiling workflow and compare like-for-like in a representative build.

For online play, record PIE net mode and player instance. A listen server path and dedicated server plus client may exercise different startup and authority code. Run the path required by the brief and state which path was observed.

[Automation Test Framework](https://dev.epicgames.com/documentation/unreal-engine/automation-test-framework-in-unreal-engine) · [Packaging Unreal Engine projects](https://dev.epicgames.com/documentation/unreal-engine/packaging-your-project) · [Build, cook, package, deploy, and run](https://dev.epicgames.com/documentation/unreal-engine/build-operations-cooking-packaging-deploying-and-running-projects-in-unreal-engine)
