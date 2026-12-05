# Current-app Selenium smoke test

This small Python Selenium test is separate from the historical Java/Maven suite in the parent folder. It targets the currently running Rafeek web application and is intended for a short, visible browser demonstration.

## TC-AUTH-001 — Sign-in required-field validation

**Precondition:** The Rafeek web application is running and reachable.

**Steps**
1. Open the landing page.
2. Select **Sign in**.
3. Submit the sign-in form with both fields empty.

**Expected result:** The login page opens, and the form shows required-field validation for both email and password. No credentials are submitted and no account or application data is changed.

## Run

Use Python 3.10+ and Google Chrome/Chromium. From the repository root:

```bash
python3 -m venv /tmp/rafeek-selenium-venv
source /tmp/rafeek-selenium-venv/bin/activate
python -m pip install -r docs/testing/selenium/python-smoke/requirements.txt
SELENIUM_STEP_DELAY=2 python docs/testing/selenium/python-smoke/tc_auth_001_signin_validation.py
```

The default application URL is `http://127.0.0.1:4174`. Override it with `RAFEEK_APP_URL` when needed:

```bash
RAFEEK_APP_URL=http://127.0.0.1:4174 SELENIUM_STEP_DELAY=2 python docs/testing/selenium/python-smoke/tc_auth_001_signin_validation.py
```

Environment variables:
- `RAFEEK_APP_URL`: base URL of the running app (default `http://127.0.0.1:4174`).
- `CHROME_BINARY`: optional explicit browser executable path.
- `CHROMEDRIVER`: optional explicit ChromeDriver path; otherwise Selenium Manager resolves it.
- `SELENIUM_HEADLESS=1`: run without a visible browser. Leave unset for the presentation demo.
- `SELENIUM_WINDOW_POSITION=830,40`: optional browser position for a side-by-side terminal/browser recording.
- `SELENIUM_STEP_DELAY=2`: optional pause (in seconds) after each visible step, useful for a presentation recording.
- `SELENIUM_SCREENSHOT`: optional screenshot destination. Default: `target/selenium-python-smoke/TC-AUTH-001.png`.

The script closes Chrome with `driver.quit()` whether the test passes or fails.

## Scope

This is a client-side UI validation smoke test. It does **not** verify successful authentication, backend authentication, account creation, or any protected workflow. The legacy Java suite and its 216 executions remain pinned to the earlier Task 9 revision and must be described separately.
