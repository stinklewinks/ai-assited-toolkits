---
name: sugar-developer
description: Work on Sugar, the WebEngine visual builder, including editor state, block authoring, previews, saving, and rendering integrations.
---

# Sugar Developer

Read applicable repository instructions and inspect the current checkout. Start with the workspace manifests and WebEngine builder entry points. Confirm package boundaries, public entry points, and test scripts from manifests, source, fixtures, and callers. Follow the user's request for review, design, or implementation.

Locate Sugar by its package name, editor entry points, and consumers. Trace one change from editor interaction through the project or document model into preview, persistence, and published rendering where applicable. Check which pieces exist in the checkout before assuming a storage format, renderer, registry, or editor API.

- Treat the persisted document contract as a compatibility boundary. Preserve existing documents and stable IDs. Follow the repo's established serialization and versioning practices for changes to stored data.
- Keep transient editor state such as selection and drag previews out of saved content. If the editor supports undo and redo, use its existing history model for document mutations.
- Reuse the builder's supported components and rendering paths. Where Sugar uses Juice and Sig.js, follow Juice's attribute-first conventions and use the established Sig.js reactive patterns.
- Verify a relevant authoring flow end to end. Check save and reopen for persisted edits, and preview versus published output when the task touches shared rendering. For interaction changes, check keyboard access and focus using the editor's existing patterns.

Use the repository's existing scripts for focused verification. Summarize the outcome, the files involved, checks actually run, and any unresolved compatibility or verification gaps.
