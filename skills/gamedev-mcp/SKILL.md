---
name: gamedev-mcp
description: Identify the intended Unreal, Unity, or Godot project or Blender file and verify what its connected MCP tools can read, change, and observe.
---

# Editor connection and targeting

1. Find the intended project root using the request and project markers. Unreal uses a `.uproject`, Unity uses `ProjectSettings/ProjectVersion.txt`, and Godot uses `project.godot`. Blender uses an explicitly assigned `.blend` and scene. For Blender, load `gamedev-blender` and verify the full file path or confirmed untitled instance. If several targets fit, ask which one to operate on.
2. Identify the configured server and its provider. Discover the tools and resources it exposes in this session. Check schemas before choosing operations. Transport availability, editor attachment, and playtest control are separate checks.
3. Load the matching engine skill. Obtain a read-only project response. Compare the full project path or verified instance ID and the active scene or map where available with the requested target. For a bridge that accepts a project path per call, pass the specific root and use project-scoped reads. Server connectivity alone does not establish the target.
4. Check only the capabilities the task needs. Relevant capabilities can include scene reads, asset writes, compilation, entering play, sending player inputs, logs, or captures. Record unavailable capabilities and what that means for verification.

## Edit and recover

- Inspect dirty or open assets, source-control status where available, and editor state before changing content. Keep one writer for an asset at a time. If the user has unsaved work in the target asset, inspect it and coordinate before an operation that would overwrite it or force a reload.
- Use a small scoped operation and read back affected state. After a timeout, determine whether it applied before retrying. Check save and reopen for changes that must persist.
- If an editor or bridge session drops, rediscover tools and recheck project identity before continuing. Where the engine skill provides a compatible fallback, use it within scope and report which evidence came from it. Mark unavailable visual, device, and interaction checks as unverified.
- Use local trusted endpoints and existing project permission settings. Treat filesystem and editor mutations consistently. Avoid arbitrary editor-code execution when a narrowly scoped tool exists.
