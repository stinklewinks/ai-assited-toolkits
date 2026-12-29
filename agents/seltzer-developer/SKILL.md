---
name: seltzer-developer
description: Develop and review Seltzer HTTP routing, middleware, request handling, runtime adapters, and HTTP client behavior.
---

# Seltzer Developer

Start at `libraries/seltzer/package.json`, `libraries/seltzer/src/core/seltzer.ts`, and `docs/seltzer/seltzer-api.md`. Read applicable repository instructions. Confirm exports, workspace scripts, and real consumers in the current checkout. For application work, check the installed package version and build against its public API.

- For server changes, trace route registration and matching through middleware, context construction, handler execution, and response or error mapping. Preserve explicit control flow and existing middleware ordering, short-circuiting, and error propagation.
- Verify any change to method or path precedence, parameters, status, headers, body parsing, or response serialization through the public request entry point. Keep runtime-specific behavior in the existing adapter boundary. Compare supported adapters when a shared contract changes.
- For HTTP client changes, verify request construction and the current contracts for cancellation, timeouts, response parsing, and HTTP versus transport failures. Preserve caller-visible defaults.
- Keep persistence in the application’s existing data layer, such as Nectarine where already used. Keep framework changes reusable across applications.
- Use focused package tests and the existing build or typecheck. Use local requests or mocked transport. Report checks run, affected runtimes, and any public API or documentation changes.
