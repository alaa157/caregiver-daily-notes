# Current-app Selenium smoke tests

These Python Selenium tests target the current Rafeek web application. They are separate from the historical Java/Maven suite in the parent folder.

## TC-AUTH-001 — Sign-in required-field validation

**Precondition:** The Rafeek web application is running and reachable.

**Steps**
1. Open the landing page.
2. Select **Sign in**.
3. Submit the sign-in form with both fields empty.

**Expected result:** The login page opens, and the form shows required-field validation for both email and password. No credentials are submitted and no account or application data is changed.

**Run:**

```bash
python docs/testing/selenium/python-smoke/tc_auth_001_signin_validation.py
```

## TC-AUTH-002 — Signup required fields and password validation

**Precondition:** The Rafeek web application is running and reachable.

**Steps**
1. Open the landing page and select **Create account**.
2. Submit the signup form with all fields empty.
3. Enter a valid email with a password shorter than 8 characters, and submit.
4. Enter a password of at least 8 characters with a different confirmation, and submit.

**Expected result:** The app shows the required-field errors, rejects the short password, and rejects the mismatched confirmation. Every submission remains on the signup page. Selenium instruments the browser's `fetch` calls and asserts that no `POST /api/auth/register` request is made.

**Run:**

```bash
python docs/testing/selenium/python-smoke/tc_auth_002_signup_validation.py
```

All submitted signup data in this case is intentionally invalid. It does **not** create an account and does not verify successful registration.

## Setup

Use Python 3.10+ and Google Chrome/Chromium. From the repository root:

```bash
python3 -m venv /tmp/rafeek-selenium-venv
source /tmp/rafeek-selenium-venv/bin/activate
python -m pip install -r docs/testing/selenium/python-smoke/requirements.txt
```

The default application URL is `http://127.0.0.1:4174`. Override it with `RAFEEK_APP_URL` when needed.

Environment variables:
- `RAFEEK_APP_URL`: base URL of the running app (default `http://127.0.0.1:4174`).
- `CHROME_BINARY`: optional explicit browser executable path.
- `CHROMEDRIVER`: optional explicit ChromeDriver path; otherwise Selenium Manager resolves it.
- `SELENIUM_HEADLESS=1`: run without a visible browser.
- `SELENIUM_WINDOW_POSITION=830,40`: optional browser position for a side-by-side terminal/browser recording.
- `SELENIUM_STEP_DELAY=2`: optional pause (in seconds) after each visible step, useful for a presentation recording.
- `SELENIUM_SCREENSHOT`: optional screenshot destination. Each script has its own default under `target/selenium-python-smoke/`.

Both scripts close Chrome with `driver.quit()` whether the test passes or fails.

## Scope

These are UI validation smoke tests. They do **not** verify successful authentication or successful account registration. The legacy Java suite and its 216 executions remain pinned to the earlier Task 9 revision and must be described separately.
