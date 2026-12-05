#!/usr/bin/env python3
"""TC-AUTH-001: verify required-field validation on the current Rafeek sign-in form."""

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
        "target/selenium-python-smoke/TC-AUTH-001.png",
    )
)


def log(message: str) -> None:
    print(message, flush=True)


def demo_pause() -> None:
    """Optionally slow the visible steps for a presentation recording."""
    if STEP_DELAY:
        time.sleep(STEP_DELAY)


def create_driver() -> webdriver.Chrome:
    options = Options()
    browser_binary = os.environ.get("CHROME_BINARY")
    if browser_binary:
        options.binary_location = browser_binary
    else:
        detected = (shutil.which("google-chrome-stable") or shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser"))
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
    options.set_capability("goog:loggingPrefs", {"browser": "ALL"})
    return webdriver.Chrome(service=service, options=options)


def run_test() -> None:
    driver: webdriver.Chrome | None = None
    try:
        log("TEST CASE: TC-AUTH-001")
        log("TITLE: Sign-in form required-field validation")
        log(f"PRECONDITION: Rafeek web application is running at {APP_URL}")
        log("EXPECTED: Empty email and password are rejected with field-level errors.")

        log("\n[1/5] Launching Chrome through Selenium WebDriver...")
        driver = create_driver()
        driver.set_page_load_timeout(25)
        wait = WebDriverWait(driver, WAIT_SECONDS)
        log("PASS: Chrome launched")
        demo_pause()

        log("\n[2/5] Opening the Rafeek landing page...")
        driver.get(f"{APP_URL}/")
        wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "main.landing-main")))
        assert "Rafeek" in driver.title, f"Unexpected page title: {driver.title}"
        wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ".hero h1")))
        log(f"PASS: Landing page rendered — {driver.title}")
        demo_pause()

        log("\n[3/5] Selecting Sign in from the application header...")
        sign_in = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, ".site-header a[href='/login']"))
        )
        sign_in.click()
        wait.until(lambda browser: browser.current_url.endswith("/login"))
        email = wait.until(EC.visibility_of_element_located((By.ID, "auth-email")))
        password = wait.until(EC.visibility_of_element_located((By.ID, "auth-password")))
        assert email.is_displayed() and password.is_displayed()
        log("PASS: Login page opened; email and password fields are visible")
        demo_pause()

        log("\n[4/5] Submitting the sign-in form with both fields empty...")
        driver.find_element(
            By.CSS_SELECTOR, "form.auth-form button[type='submit']"
        ).click()
        email_error = wait.until(
            EC.visibility_of_element_located((By.ID, "auth-email-error"))
        )
        password_error = wait.until(
            EC.visibility_of_element_located((By.ID, "auth-password-error"))
        )
        assert email.get_attribute("aria-invalid") == "true"
        assert password.get_attribute("aria-invalid") == "true"
        assert email_error.text.strip(), "Email validation message is empty"
        assert password_error.text.strip(), "Password validation message is empty"
        log(f"PASS: Email validation — {email_error.text}")
        log(f"PASS: Password validation — {password_error.text}")
        demo_pause()

        SCREENSHOT.parent.mkdir(parents=True, exist_ok=True)
        driver.save_screenshot(str(SCREENSHOT))
        log(f"EVIDENCE: Screenshot saved to {SCREENSHOT}")

        severe = [
            entry for entry in driver.get_log("browser")
            if entry.get("level") == "SEVERE"
        ]
        log(f"\n[5/5] Browser console severe errors: {len(severe)}")
        if severe:
            for entry in severe[:5]:
                log(f"CONSOLE ERROR: {entry.get('message', '')}")
            raise AssertionError("Severe browser console errors were detected")

        log("RESULT: PASS")
        log("SCOPE: Client-side form validation only; no credentials or data submitted.")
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
