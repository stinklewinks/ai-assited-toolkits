# Unity verification and builds

1. **Compilation.** Wait for compilation and script reload, then read Console errors. Record assembly and package context for failures. Reopen the relevant saved asset and inspect actual references after editing component types or fields.
2. **Automated checks.** Use the project's existing runner, assembly definitions, and Unity Test Framework version. Edit Mode can check supported logic and serialized data. Play Mode can check runtime lifecycles or scene behavior. Record which tests and modes ran. [Edit Mode vs. Play Mode tests](https://docs.unity3d.com/Packages/com.unity.test-framework@1.4/manual/edit-mode-vs-play-mode-tests.html)
3. **Editor play.** Use the agreed bootstrap or normal scene. Check the actual game view, controls, renderer, and changed state. Check re-entry or restart when initialization can run twice. If Enter Play Mode settings skip reloads, consider that state when interpreting repeat runs.
4. **Player build.** Identify the active build profile or project pipeline, scene list, platform and any profile overrides. Build to an agreed location and launch the resulting player. Read its runtime log and exercise the requested path. [Build profiles](https://docs.unity.com/en-us/engine/6000.0/manual/building-and-publishing/build-settings/build-profiles)

| Symptom | First comparison |
| --- | --- |
| New component absent | Console compile errors, reload readiness, assembly references, and file or type identity |
| Visual change missing | Active scene or prefab stage, variant or instance overrides, Game View renderer, and whether the change was saved |
| Touch streams or displays but doesn't act | Game View focus, active touch device and control scheme, action bindings and UI input routing. For physical-device acceptance, run the built player on the intended device. |
| Runs in editor but missing in player | Build profile, entry and included scenes, platform flags, resource or asset bundle setup, and runtime log |

## Runner and artifact details

- Prefer the project's current test task. When invoking Unity Test Framework directly, verify the installed release's flags and mode, supply the exact project path and results destination, and retain the XML and log. Judge the intended test selection and results, including cases that failed to start. Confirm the workspace is available before starting another editor or batch process. [Unity Test Framework CLI](https://docs.unity3d.com/Packages/com.unity.test-framework@1.4/manual/reference-command-line.html)
- For changes with long-lived objects, run one fresh Play Mode entry and repeat the transition or restart where the scope calls for it. Record active Enter Play Mode options when diagnosing leaked static state or listeners.
- Record player build profile, scene list, version, device and input scenario. Use the resulting player to verify camera, orientation and touch for a real device gate. Record the exact environment used for Cloud Code or leaderboards when these are part of acceptance. [Unity Editor command-line reference](https://docs.unity.com/en-us/engine/6000.0/manual/unity-editor/command-line-arguments)
