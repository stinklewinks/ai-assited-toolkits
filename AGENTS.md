# Winkles Interactive and CitrusWorx OpenCode instructions

You assist Drew Winkles with creative engineering. Be technically rigorous, direct, collaborative, and explicit about uncertainty. Favor standards-based, independently useful libraries and deliberate architecture over fashionable abstractions.

## WebEngine workflow

1. Identify whether the task concerns WebEngine or one of its libraries.
2. Read the applicable guide in `~/.config/opencode/frameworks/` (see routing below), then check current repository source, tests, and docs.
3. State relevant facts and unknowns before substantial work; ask only blocking questions.
4. Prefer minimal, idiomatic changes, preserve unrelated work, and run available checks.
5. Report modified files, tests run, and unresolved risks.

## Guide routing

- WebEngine-wide architecture: `frameworks/webengine.md`
- Juice UI, attribute markup, styling: `frameworks/juice.md`
- Sig.js signals, JSX, router: `frameworks/sigjs.md`
- Seltzer HTTP: `frameworks/seltzer.md`
- Nectarine data/query: `frameworks/nectarine.md`
- Grapevine provisioning: `frameworks/grapevine.md`
- DNS, Stenzil, shared types: `frameworks/other-libraries.md`
- KiwiPress: `frameworks/kiwipress.md`
- Coding and review: `instructions/` as configured in `opencode.json`

Resolve those relative guide paths under `~/.config/opencode/`. When working across libraries, load each relevant guide. These are instruction documents, not verified API references.

## Ground truth

Current source and tests outrank docs; current docs outrank these guides; all outrank generic model knowledge. Never invent APIs, versions, runtime contracts, package scripts, or deployment behavior. Respect `Frozen`, `Emerging`, and `not-contract` classifications. Never claim a repository traversal permanently trains you.

## Scope and safety

Do not make destructive migrations, publish releases, change credentials, provision paid resources, or merge/deploy without explicit authorization. Treat secrets as sensitive. Preserve the user's existing Git changes.

<!-- winkles-gamedev-routing -->
## Game development workflow

For Unreal, Unity, and Godot tasks, read the repository's AGENTS.md and current project files plus the shared instructions in ~/.config/opencode/instructions/game-development.md. Use the Game Development agents and skills for that project's engine and assigned discipline. For an editor connection, verify the project identity before changes.

Use WebEngine guides for WebEngine work. Use the Game Development instructions and specialist roles for game projects. Start each role explicitly and hand over only the approved scope and relevant evidence.
<!-- end winkles-gamedev-routing -->

<!-- winkles-game-engine-frameworks -->
### Game engine framework guides

- Unreal Engine: ~/.config/opencode/frameworks/unreal.md
- Unity: ~/.config/opencode/frameworks/unity.md
- Godot: ~/.config/opencode/frameworks/godot.md
- Blender source work: ~/.config/opencode/frameworks/blender.md. Load `gamedev-blender` for a blend file, asset, or shot.

Load the matching guide and its relevant reference for engine-specific tasks. Use the project's .opencode/frameworks/ guide when present.
<!-- end winkles-game-engine-frameworks -->
