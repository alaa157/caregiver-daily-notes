# DEF-013 — Theme-menu dashboard test fails: "Dashboard top bar not found"

- **Severity:** Minor (test defect; product behavior is unaffected, but CI's frontend job fails before typecheck, build and Playwright)
- **Component:** `web/src/components/AppShell.themeMenu.test.tsx` (introduced in #1124)
- **Environment:** Vitest 2.1.9 locally and GitHub Actions `CI`, run 46655718113 on 2026-12-01
- **Discovered:** 2026-12-01 during the full web unit run

## Evidence

- The reported full web unit run had 1 failure and 1,157 passes (1,158 tests; 1 failed file and 54 passed files).
- GitHub Actions run 46655718113 reported the same failure in `AppShell.themeMenu.test.tsx`: `Error: Dashboard top bar not found`.
- The failed assertion queried `.app-topbar` synchronously immediately after rendering `/app`.

## Root cause

`App.tsx` wraps the application in `<Suspense fallback={<LoadingState />}>`. The `/app` route renders a lazy-loaded workspace page. On the first render, React can still be showing the Suspense fallback, so the dashboard top bar is not yet in the DOM. The test queried it before the lazy route had resolved.

The Arabic version of the same test had the same timing hazard, although its failure was masked when the lazy module was already cached.

## Fix

Import Testing Library's `waitFor` and wait for `topbar(container)` in both the English and Arabic tests before querying buttons. This is a test-only synchronization fix; no application code is changed.

## Verification

- CI-only verification is being run on this branch. The full frontend job and the Postman API collection are configured to run in GitHub Actions.
- Do not mark this defect fully verified until the new CI run reports the frontend unit test job green.

**Status: fixed; CI verification pending.**
