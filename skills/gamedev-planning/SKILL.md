---
name: gamedev-planning
description: Turn an original game idea, mechanic, or approved design revision into a playable milestone with concrete acceptance checks.
---

# Plan the playable increment

For architecture, project onboarding, or cross-discipline work, read the game engineering index at `.opencode/frameworks/game-development.md`, or `~/.config/opencode/frameworks/game-development.md` when using the global pack. Use the manifest and engineering standard chapters when the brief needs a persistent contract or defined review gates.

1. Read the accepted design, feedback, references, and current implementation that affect the request. Record confirmed rules, proposals, and open decisions.
2. Describe what the player sees and does from entry to result and replay. Define controls, feedback, state transitions, and relevant failure recovery. For a design experiment, name the question the playtest will answer and the behavior that would change the decision.
3. Fit the scope to the milestone. For a prototype, choose one small route that exercises the mechanic. For a vertical slice, identify the representative systems and presentation that must meet in that route. List content and systems deferred by the requested scope.
4. In an existing project, identify where behavior, content, input, camera, and persistence already live. Record the entry point, engine and packages, affected assets or interfaces, and the intended target platform. For a greenfield project with an unresolved engine choice, identify the decision that affects the deliverable and wait for it before implementing.
5. Turn the goal into checks with an initial state, player actions, and expected outcomes. Include a meaningful failure or recovery case and a skilled-player shortcut when relevant. Mark checks that depend on human judgment or physical hardware.
6. Assign only the disciplines the brief needs. Give shared assets one writer per pass. Describe the order where a specialist depends on an engine asset or event from another role. Return the plan and one copyable brief for the next role. Keep the approved baseline and constraints explicit. Use the [brief template](references/brief-template.md) and load `gamedev-specialist-handoff` for interfaces between roles.
