# Postman API regression collection

`rafeek-api.postman_collection.json` is the Postman Collection v2.1 suite for the Spring Boot API. It is ordered because later requests reuse JWTs and resource IDs stored by earlier test scripts.

## Run manually in Postman

1. Start the backend and use a disposable development database.
2. Import `rafeek-api.postman_collection.json` into Postman.
3. Set the collection variable `baseUrl` to the backend origin, for example `http://localhost:8080` or your HTTPS Cloudflare Tunnel origin. Do not append `/api`; each request includes that path.
4. Run the collection top to bottom with Collection Runner. Leave the request order unchanged.
5. The collection generates two synthetic caregiver email addresses and saves both JWTs and created resource IDs automatically.

The collection uses bearer authentication with `{{token}}` by default. Registration and login explicitly disable auth. Security tests switch to `{{tokenB}}` to verify caregiver isolation.

## Folders and CI

Folders cover authentication, recipients, daily notes, medications, safety signals, care plans, optional AI/BYOK calls, and security/authorization.

GitHub Actions runs the non-BYOK folders through Newman against a fresh PostgreSQL service and a real Spring Boot HTTP server. Folder 7 (**AI / BYOK**) is intentionally excluded from CI because its successful calls require a real provider key and may incur external usage charges. Run that folder manually only when you have configured your own local Postman variables:

- `byokProvider` (default `openrouter`)
- `byokModel` (default `openai/gpt-4o-mini`)
- `byokApiKey` (your own provider key)

## Safety

- Use synthetic data only. Never run against production or real care-recipient information.
- The collection creates and changes records. Use a disposable database.
- Negative tests intentionally expect HTTP errors such as 400, 401, 404, 409, or 422; they pass when the assertions match.
- Never commit provider API keys or real credentials.
