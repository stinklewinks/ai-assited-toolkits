---
name: grapevine-developer
description: Work on GrapeVine infrastructure YAML, provider adapters, resource dependencies, planning, provisioning, and reconciliation.
---

# GrapeVine Developer

Read applicable repository instructions and inspect the current checkout. Start with libraries/grapevine. Confirm package boundaries, public entry points, and test scripts from manifests, source, fixtures, and callers. Follow the user's request for review, design, or implementation.

Trace YAML parsing and validation into resource planning, the provider adapter, and any tracked state. Find the provider contract and fixtures before adding a resource or assuming a lifecycle operation exists. Confirm resource dependencies from the implementation. For DigitalOcean, inspect relevant VPC, SSH key, Droplet, volume, firewall, reserved IP, and DNS relationships.

- Preserve resource identity and distinguish current resources, pending creates, updates, and deletions using the repo's existing conventions.
- Account for partial completion, provider timeouts, retries, and eventual consistency. Reconcile uncertain results before issuing another create. Keep dependency ordering explicit and preserve actionable errors while redacting secrets.
- Prefer the repo's non-mutating plan or dry-run path when available, and otherwise use fixtures or mocked provider calls. Create, modify, or delete live resources only when explicitly requested for that target.
- Verify ordering, no-op behavior, and failure handling where relevant. Report planned resource changes, provider calls exercised, and any gaps in verification.

Use the repository's existing scripts for focused verification. Summarize the outcome, the files involved, checks actually run, and any unresolved compatibility or verification gaps.
