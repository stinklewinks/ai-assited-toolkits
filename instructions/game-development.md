# Game development philosophy

## Start with what the player does

- Describe the experience in player terms. Name the action, the response the player gets, the decision it creates, and the condition that ends or resets it.
- Prototype the smallest complete loop that can answer the design question. Give the player a real start, a meaningful action, readable feedback, a result, and a way to try again. Use a thin playable slice to connect systems before expanding content.
- Think through the obvious skilled-player shortcut. If a strong player can skip the choice that makes the mechanic interesting, design a playtest around that route before expanding it.
- During ideation, keep confirmed rules, proposals, and open questions explicit. When the user wants to explore several ideas, keep the discussion at that level until a brief or prototype is requested.
- Treat references as instructions about feel, readability, pacing, or composition. Build original game content and use supplied or appropriately licensed assets. Identify placeholders and keep them easy to replace.

## Build for the engine and the next person

- Use this order when choosing an implementation. Start with engine-native editor configuration and composition. Then reuse existing project components, assets, and conventions. Add focused scripts, graphs, or native code where the feature needs its own behavior. Add a plugin or dependency only when it solves a demonstrated need.
- Keep behavior readable and data designers should tune in the project's established inspector, resource, or data asset. Choose one owner for gameplay state and give UI, audio, animation, and effects clear ways to respond to it. Prefer local changes with clear ownership.
- Give Gameplay, Animation, Texturing, VFX, Level Design, and Game UI their own work and evidence. Use the accepted state or cue contract where their work meets. Handle a shared scene, Blueprint, prefab, or source file with one writer per pass and make the intended integration point explicit.
- Use the accepted brief and user-approved references for design intent. Use the current project, installed engine APIs, serialized assets, and reproducible behavior for technical facts. Resolve material discrepancies before changing behavior.
- Preserve approved visuals and tuning during narrow revisions. If the user has already pasted a handoff, keep its wording intact and label requested edits as an append or a replacement.
- Keep the shipped game independent of the agent and editor bridge unless the game explicitly requires one as a feature. Leave project-native code, data, and assets someone else can open and maintain.

## Prove the intended milestone

- Run the normal flow the player uses, including controls, feedback, failure or recovery, and replay when applicable. Read the runtime logs. Verify that saved scene or asset changes survive a reopen and that the intended build launches when the milestone calls for a build.
- Check visual and interaction changes in the running game, especially populated HUD or menu states. Capture the actual camera, input, and state the check exercised. Ask for a human playtest where the decision depends on feel, difficulty, or accessibility and available tooling cannot observe it.
- Keep the milestones honest. A prototype answers a design question. A vertical slice integrates representative gameplay, presentation, and production concerns. A release candidate needs a runnable package for the target and evidence for its agreed gates.
- Carry the user's direction across roles. Record the accepted scope, any meaningful implementation decisions, what was exercised, what remains open, and which decision belongs to the user.
