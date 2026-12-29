Build the official Nectarine developer site using WebEngine libraries. Help a developer understand Nectarine by taking one real YAML schema from source to generated output.

1. Read repository instructions and load the Nectarine, Sig.js, and Juice developer skills if available. Inspect libraries/nectarine, public exports, package and workspace scripts, docs, fixtures, and real consumers. Locate an existing Nectarine site or follow the closest WebEngine site convention. Before editing, name the target workspace, render strategy, and example you will verify, then implement.

2. Use Sig.js for JSX and reactive interactions and Juice for styling through its documented custom attributes and theme tokens. Reuse the established routing and build integration. Keep the frontend to Sig.js, Juice, semantic HTML, and browser APIs. Prefer a static build if supported.

3. Build three routes or map them into the existing documentation structure.
- Overview (/). Introduce Nectarine with one concrete schema-to-output example. Show the YAML next to verified generated TypeScript or SQL, with language labels and copy controls. Link to the quickstart and walkthrough.
- Docs (/docs). Include verified installation, the exact CLI command or public API call, expected output, and the next step in using that output. Cover schema options, migrations, and adapters where supported. Label checkout-only features and identify relevant dialects.
- Examples (/examples). Reuse the homepage fixture for a reproducible walkthrough. Generate the displayed artifacts through the documented entry point or use a checked-in fixture whose provenance you can verify. Label each SQL dialect. Use a disposable database if demonstrating a migration.

4. Give the site warm nectarine accents, neutral surfaces, and readable code typography. Pair input and output on wide screens and stack them on narrow screens. Provide keyboard-accessible navigation, visible focus, and copy feedback. A reproducible precomputed example is sufficient for the first version.

5. Run the site's available build and typecheck, verify direct links and navigation, and reproduce the quickstart from the commands readers will see. Check narrow layouts, keyboard access, and example interactions. Report the workspace path, local run commands, and verification results. Stop at local verification.
