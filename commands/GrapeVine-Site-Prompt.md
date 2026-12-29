Build the GrapeVine developer site using WebEngine libraries. Help developers understand the library, reproduce one example, and find the documented API.

1. Inspect libraries/grapevine, including its package manifest, exports, tests, examples, and real consumers. Read repository instructions and load relevant OpenCode developer skills if available. Find the existing site or docs workspace and follow its build and routing conventions. Before editing, briefly identify the target workspace, rendering approach, and example, then implement.

2. Use Sig.js for JSX, reactive interactions, and the established routing integration. Use Juice for layout, custom attributes, components, and theme tokens. Use semantic HTML and browser APIs. Keep the frontend to Sig.js and Juice. Prefer a static build where supported and add a Seltzer backend only when a feature needs one.

3. Build three page roles. Use /, /docs, and /examples for a standalone site, or map them into existing routes for shared docs.
- Overview. Pair a real infrastructure YAML fixture with reproducible validation or plan output. Show the dependencies represented in that fixture. Link to the quickstart and walkthrough.
- Docs. Document the grape CLI and public API. Verify config keys, supported DigitalOcean resources, and the behavior of validate, plan, apply, and teardown before documenting them. Include verified installation or workspace setup and the exact steps needed to reproduce the example. Label checkout-only behavior when it differs from the published package.
- Examples. Run validation and planning locally with mocks where needed. Explain resource ordering and label commands that would mutate infrastructure. Keep the site demo credential-free.

4. Use readable YAML and plan panels with explicit resource actions. Reproduce the demonstrated plan without changing cloud resources. Make navigation and interactive controls keyboard accessible, keep code panels readable on narrow screens, and give copy buttons clear feedback.

5. Verify direct routes, navigation, mobile layout, and the interactions you built. Run the available site build and typecheck. Reproduce the quickstart using the verified package workflow. Report the workspace path, local run commands, pages, checks run, and any verification gaps. Stop at local verification.
