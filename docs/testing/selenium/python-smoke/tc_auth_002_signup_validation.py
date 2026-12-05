#!/usr/bin/env python3
"""TC-AUTH-002: verify signup required fields and password rules in the current Rafeek web app."""

from __future__ import annotations

import os
import shutil
import sys
import time
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


APP_URL = os.environ.get("RAFEEK_APP_URL", "http://127.0.0.1:4174").rstrip("/")
WAIT_SECONDS = 15
STEP_DELAY = max(0.0, float(os.environ.get("SELENIUM_STEP_DELAY", "0")))
SCREENSHOT = Path(
    os.environ.get(
        "SELENIUM_SCREENSHOT",
        "target/selenium-python-smoke/TC-AUTH-002.png",
    )
)


def log(message: str) -> None:
    print(message, flush=True)


def demo_pause() -> None:
    if STEP_DELAY:
        time.sleep(STEP_DELAY)


def create_driver() -> webdriver.Chrome:
    options = Options()
    browser_binary = os.environ.get("CHROME_BINARY")
    if browser_binary:
        options.binary_location = browser_binary
    else:
        detected = (
            shutil.which("google-chrome-stable")
            or shutil.which("google-chrome")
            or shutil.which("chromium")
            or shutil.which("chromium-browser")
        )
        if detected:
            options.binary_location = detected

    options.add_argument("--window-size=970,870")
    window_position = os.environ.get("SELENIUM_WINDOW_POSITION")
    if window_position:
        options.add_argument(f"--window-position={window_position}")
    options.add_argument("--no-first-run")
    options.add_argument("--no-default-browser-check")
    if sys.platform.startswith("linux"):
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
    if os.environ.get("SELENIUM_HEADLESS", "").lower() in {"1", "true", "yes"}:
        options.add_argument("--headless=new")

    driver_path = os.environ.get("CHROMEDRIVER")
    service = Service(executable_path=driver_path) if driver_path else Service()
    options.set_capability(
        "goog:loggingPrefs",
        {"browser": "ALL"},
    )
    return webdriver.Chrome(service=service, options=options)



def run_test() -> None:
    driver: webdriver.Chrome | None = None
    try:
        log("TEST CASE: TC-AUTH-002")
        log("TITLE: Signup required fields and password validation")
        log(f"PRECONDITION: Rafeek web application is running at {APP_URL}")
        log(
            "EXPECTED: Blank fields, a short password, and a mismatched "
            "confirmation are rejected before registration."
        )

        log("\n[1/6] Launching Chrome through Selenium WebDriver...")
        driver = create_driver()
        driver.set_page_load_timeout(25)
        wait = WebDriverWait(driver, WAIT_SECONDS)
        log("PASS: Chrome launched")
        demo_pause()

        log("\n[2/6] Opening the Rafeek landing page...")
        driver.get(f"{APP_URL}/")
        wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "main.landing-main")
            )
        )
        assert "Rafeek" in driver.title, f"Unexpected title: {driver.title}"
        get_started = wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, ".hero-actions a[href='/signup']")
            )
        )
        log("PASS: Landing page loaded and Create account CTA is available")
        demo_pause()

        log("\n[3/6] Clicking Create account and checking the signup form...")
        get_started.click()
        wait.until(lambda browser: browser.current_url.endswith("/signup"))
        email = wait.until(
            EC.visibility_of_element_located((By.ID, "signup-email"))
        )
        password = wait.until(
            EC.visibility_of_element_located((By.ID, "signup-password"))
        )
        confirm = wait.until(
            EC.visibility_of_element_located((By.ID, "signup-confirm"))
        )
        submit = driver.find_element(
            By.CSS_SELECTOR, "form.auth-form button[type='submit']"
        )
        assert email.is_displayed() and password.is_displayed() and confirm.is_displayed()
        assert submit.text.strip() == "Create account"
        log("PASS: Signup page opened; email, password and confirmation fields are visible")

        # Track the real API client call path; invalid form submissions must not
        # reach POST /api/auth/register.
        driver.execute_script(
            """
            window.__signupRequests = [];
            const originalFetch = window.fetch.bind(window);
            window.fetch = (...args) => {
              window.__signupRequests.push(String(args[0]));
              return originalFetch(...args);
            };
            """
        )
        demo_pause()

        log("\n[4/6] Submitting the signup form with all fields empty...")
        submit.click()
        email_error = wait.until(
            EC.visibility_of_element_located((By.ID, "signup-email-error"))
        )
        password_error = wait.until(
            EC.visibility_of_element_located((By.ID, "signup-password-error"))
        )
        confirm_error = wait.until(
            EC.visibility_of_element_located((By.ID, "signup-confirm-error"))
        )
        assert email.get_attribute("aria-invalid") == "true"
        assert password.get_attribute("aria-invalid") == "true"
        assert confirm.get_attribute("aria-invalid") == "true"
        assert email_error.text == "Enter your email address."
        assert password_error.text == "Enter your password."
        assert confirm_error.text == "Enter your password again."
        log("PASS: Required-field errors appear for email, password and confirmation")
        assert driver.current_url.endswith("/signup"), "Empty form unexpectedly navigated away"
        log("PASS: Signup page remains open; invalid form is not submitted")
        demo_pause()

        log("\n[5/6] Entering a valid email and a short password...")
        email.send_keys("selenium.signup@example.test")
        password.send_keys("short")
        confirm.send_keys("short")
        submit.click()
        short_error = wait.until(
            EC.visibility_of_element_located((By.ID, "signup-password-error"))
        )
        assert short_error.text == "Password must be at least 8 characters."
        assert password.get_attribute("aria-invalid") == "true"
        assert confirm.get_attribute("aria-invalid") == "false"
        log("PASS: Password shorter than 8 characters is rejected")
        assert driver.current_url.endswith("/signup"), "Short password unexpectedly navigated away"
        log("PASS: Short password is rejected before registration")
        demo_pause()

        log("\n[6/6] Entering a strong password with a mismatched confirmation...")
        password.clear()
        confirm.clear()
        password.send_keys("A-strong-test-passphrase")
        confirm.send_keys("A-different-test-passphrase")
        submit.click()
        mismatch_error = wait.until(
            EC.visibility_of_element_located((By.ID, "signup-confirm-error"))
        )
        assert mismatch_error.text == "The passwords do not match."
        assert password.get_attribute("aria-invalid") == "false"
        assert confirm.get_attribute("aria-invalid") == "true"
        log("PASS: Mismatched password confirmation is rejected")
        assert driver.current_url.endswith("/signup"), "Mismatched confirmation unexpectedly navigated away"
        log("PASS: Mismatched password is rejected before registration")

        requests = driver.execute_script("return window.__signupRequests || [];")
        registration_requests = [
            url for url in requests if "/api/auth/register" in url
        ]
        assert not registration_requests, (
            f"Invalid signup data reached the registration API: {registration_requests}"
        )
        log("PASS: No POST /api/auth/register request was made during invalid submissions")

        SCREENSHOT.parent.mkdir(parents=True, exist_ok=True)
        driver.save_screenshot(str(SCREENSHOT))
        log(f"EVIDENCE: Screenshot saved to {SCREENSHOT}")

        severe = [
            entry for entry in driver.get_log("browser")
            if entry.get("level") == "SEVERE"
        ]
        log(f"Browser console severe errors: {len(severe)}")
        if severe:
            for entry in severe[:5]:
                log(f"CONSOLE ERROR: {entry.get('message', '')}")
            raise AssertionError("Severe browser console errors were detected")

        log("RESULT: PASS")
        log(
            "SCOPE: Signup client-side validation only. All submissions were invalid; "
            "the signup page remained open and no account was created."
        )
    finally:
        if driver is not None:
            driver.quit()
            log("Browser closed: driver.quit() completed")


if __name__ == "__main__":
    try:
        run_test()
    except Exception as error:
        log(f"RESULT: FAIL — {type(error).__name__}: {error}")
        raise
