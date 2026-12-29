Build the Seltzer developer site using WebEngine libraries. Help developers understand the library, reproduce one example, and find the documented API.

1. Inspect libraries/seltzer, including its package manifest, exports, tests, examples, and real consumers. Read repository instructions and load relevant OpenCode developer skills if available. Find the existing site or docs workspace and follow its build and routing conventions. Before editing, briefly identify the target workspace, rendering approach, and example, then implement.

2. Use Sig.js for JSX, reactive interactions, and the established routing integration. Use Juice for layout, custom attributes, components, and theme tokens. Use semantic HTML and browser APIs. Keep the frontend to Sig.js and Juice. Prefer a static build where supported and add a Seltzer backend only when a feature needs one.

3. Build three page roles. Use /, /docs, and /examples for a standalone site, or map them into existing routes for shared docs.
- Overview. Pair a real route definition with a captured HTTP response. Show the verified order of middleware and handler execution for that request. Link to the quickstart and walkthrough.
- Docs. Document installation and the smallest runnable server. Confirm route configuration, response contracts, middleware, adapters, and client helpers against the release. Include verified installation or workspace setup and the exact steps needed to reproduce the example. Label checkout-only behavior when it differs from the published package.
- Examples. Create a reproducible local JSON endpoint and exercise a success and an error response. Show captured output on the site. If the site itself runs a live endpoint, implement it in Seltzer and document local startup.

4. Use an HTTP inspector layout with method, path, status, headers, and body. Compare the captured results with actual local requests. Make navigation and interactive controls keyboard accessible, keep code panels readable on narrow screens, and give copy buttons clear feedback.

5. Verify direct routes, navigation, mobile layout, and the interactions you built. Run the available site build and typecheck. Reproduce the quickstart using the verified package workflow. Report the workspace path, local run commands, pages, checks run, and any verification gaps. Stop at local verification.
