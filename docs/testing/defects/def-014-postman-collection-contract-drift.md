# DEF-014 — Postman collection does not match the current API contract

- **Severity:** Minor (test artifact defect; the API behavior matched its implementation, but collection assertions/request parameters were stale or incorrect)
- **Component:** `docs/testing/postman/rafeek-api.postman_collection.json`
- **Environment:** Newman 6 against Spring Boot and disposable PostgreSQL 16 in GitHub Actions run 46663271870 (2026-12-01)
- **Discovered:** 2026-12-01 during the first CI execution of the Postman collection
- **Issue / fix:** [#1130](https://github.com/alaa157/caregiver-daily-notes/issues/1130) · [`756a8077`](https://github.com/alaa157/caregiver-daily-notes/commit/756a8077), [`57a1945a`](https://github.com/alaa157/caregiver-daily-notes/commit/57a1945a), [`14c80d63`](https://github.com/alaa157/caregiver-daily-notes/commit/14c80d63), [`36616a66`](https://github.com/alaa157/caregiver-daily-notes/commit/36616a66) · [PR #1125](https://github.com/alaa157/caregiver-daily-notes/pull/1125)

## Evidence and root causes

1. **Recent activity feed:** the assertion expected exactly four fields: `id`, `kind`, `recipientId`, and `createdAt`. The current `ActivityItemResponse` has five fields: `id`, `noteId`, `kind`, `recipientId`, and `createdAt`. `noteId` is navigation metadata identifying the note associated with an event. The API does not return the note body.
2. **List acknowledgements:** the uploaded collection called the endpoint without the required `periodEndInclusive` and `periodDays` query parameters. The controller requires both, so the server correctly returned HTTP 400. The first CI repair also contained a missing closing brace in the Postman `{{today}}` variable; the collection now uses the complete variable syntax.
3. **BYOK connection test:** the uploaded collection defaulted `byokProvider` to lowercase `openrouter`, while the backend accepts the exact identifier `OPEN_ROUTER`. In addition, the positive connection assertion unconditionally expected HTTP 200 even when the collection's default `byokApiKey` was empty. The request constructor rejects an empty key as `invalid_key` before calling a provider.

## Fix

- Assert the activity response's five documented DTO fields and explicitly reject body/content/observation fields.
- Add `periodEndInclusive={{today}}` and `periodDays=7` to the acknowledgement list request.
- Set the BYOK provider identifier to `OPEN_ROUTER`.
- Make the BYOK connection assertion mode-aware: with no key, require HTTP 400 and `errorCode=invalid_key`; with a configured key, require HTTP 200 and check that the key is not echoed.
- Give the invalid-period BYOK request a synthetic nonblank placeholder key so it reaches period validation, not the missing-key guard.
- Run all eight collection folders in CI. Folder 7 runs only validation/fail-closed requests with an empty key; it does not call an external provider.

## Verification

- Initial Newman run 46663271870 executed 86 requests and reported 2 failed assertions: the recent-activity key set and the acknowledgement-list HTTP status.
- The BYOK provider-ID/default-key defects were identified by comparing Folder 7 against `ByokConnectionTestRequest` and `ProviderCredentials`.
- GitHub Actions run [46664296761](https://github.com/alaa157/caregiver-daily-notes/actions/runs/46664296761) on PR #1125: Newman executed 92 requests and 124 assertions with 0 failures against a fresh PostgreSQL service.

**Status: fixed (verified).**
