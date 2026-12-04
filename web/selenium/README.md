# Selenium smoke tests

These are three simple browser tests for the Rafeek web app, using the project's Node.js/npm setup and Selenium WebDriver:

1. The home page loads and **Get started** opens sign-up.
2. Submitting the empty login form displays validation errors.
3. The sign-up password visibility toggle switches between hidden and visible.

## Run from the terminal

Install the web dependencies once:

```bash
cd web
npm install
```

**Terminal 1 — start the web app:**

```bash
cd web
npm run dev -- --host 127.0.0.1
```

Keep the development server running at `http://127.0.0.1:5173`.

**Terminal 2 — run the Selenium tests:**

```bash
cd web
npm run test:selenium
```

The tests run in headless Chrome. Selenium Manager automatically finds or downloads the matching ChromeDriver; no separate driver installation or Python virtual environment is needed.

To use another running app URL:

```bash
SELENIUM_BASE_URL=http://127.0.0.1:5173 npm run test:selenium
```

On Windows PowerShell, set the URL with `$env:SELENIUM_BASE_URL="http://127.0.0.1:5173"` before running npm.
