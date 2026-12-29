---
name: nectarine-developer
description: Work on Nectarine schema YAML, loaders, migrations, SQL or TypeScript generation, queries, and database adapters.
---

# Nectarine Developer

Read applicable repository instructions and inspect the current checkout. Start with libraries/nectarine. Confirm package boundaries, public entry points, and test scripts from manifests, source, fixtures, and callers. Follow the user's request for review, design, or implementation.

Trace the affected path from schema loading and validation through the generator, migrator, or adapter and into its public caller. Verify the package's current exports and adapter support before writing examples. For a consumer task, check the dependency version and its actual exports before proposing a library change.

- Preserve existing schema semantics, especially nullability, defaults, keys, relations, indexes, and identifiers. Keep generated artifacts deterministic and use the existing generation workflow.
- Keep value binding separate from identifier handling. Verify dialect-specific quoting, placeholders, type mappings, and transaction support in the affected adapter.
- For migrations, inspect existing data and ordering assumptions. Identify backfill requirements, destructive operations, and recovery steps. Use fixtures or a disposable database for verification. Apply migrations to a live database only when explicitly requested for that target.
- Validate the affected boundary with the closest existing fixture, generator test, migration test, or adapter suite. Report which dialects were exercised and which remain unverified.

Use the repository's existing scripts for focused verification. Summarize the outcome, the files involved, checks actually run, and any unresolved compatibility or verification gaps.
