---
name: gamedev-release
description: Review a game release candidate against the actual packaged build, target platform, and project release gates.
---

# Review a release candidate

1. Identify the artifact, version or commit, build/export preset, platform, and delivery format. Check whether this is an internal playtest, platform review build, or public candidate. Apply the target and agreed gates for that milestone.
2. Use the project's documented build or export procedure when a candidate must be produced and the task authorizes it. Use a scratch output path. Preserve build logs, the artifact path, and the exact configuration used. Verify an existing candidate rather than rebuilding it when the task is to review that specific artifact.
3. Launch the actual package on the declared hardware or supported test environment. Exercise startup, target input, the core loop, settings or save migration when applicable, restart, and clean exit. Check the player log for failures and confirm required maps, scenes, and content are available.
4. Check agreed performance budgets using the requested hardware, build configuration, representative scenario, and measurement method. Include platform-specific requirements and any applicable attribution or licensing gates from the project brief.
5. Report each gate with evidence, blockers, and the owner of remaining checks. Use the verdict definitions in `gamedev-playtest`. Keep distribution, store submission, signing changes, and publication within their separately requested scope.
