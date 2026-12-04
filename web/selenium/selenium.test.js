import assert from "node:assert/strict";
import { after, before, beforeEach, test } from "node:test";
import { Builder, By, until } from "selenium-webdriver";
import chrome from "selenium-webdriver/chrome.js";

const BASE_URL = process.env.SELENIUM_BASE_URL ?? "http://127.0.0.1:5173";
const WAIT_MS = 10_000;

let driver;

before(async () => {
  const options = new chrome.Options();
  options.addArguments(
    "--headless=new",
    "--no-sandbox",
    "--disable-dev-shm-usage",
    "--window-size=1280,900",
  );

  // Selenium Manager automatically locates or downloads the matching ChromeDriver.
  driver = await new Builder()
    .forBrowser("chrome")
    .setChromeOptions(options)
    .build();
});

beforeEach(async () => {
  await driver.get(BASE_URL);
  await driver.executeScript(
    "window.localStorage.setItem('caregiver-language', 'en');",
  );
});

after(async () => {
  if (driver) await driver.quit();
});

async function visible(selector) {
  const element = await driver.wait(
    until.elementLocated(By.css(selector)),
    WAIT_MS,
  );
  await driver.wait(until.elementIsVisible(element), WAIT_MS);
  return element;
}

test("home page opens the sign-up page", async () => {
  await driver.get(BASE_URL);

  const heading = await visible(".hero h1");
  assert.ok((await heading.getText()).trim().length > 0);

  const getStarted = await visible(".hero-actions a[href='/signup']");
  await getStarted.click();
  await driver.wait(until.urlContains("/signup"), WAIT_MS);
  await visible("#signup-email");
  assert.match(await driver.getCurrentUrl(), /\/signup$/);
});

test("login shows validation errors for empty fields", async () => {
  await driver.get(`${BASE_URL}/login`);

  const email = await visible("#auth-email");
  const password = await visible("#auth-password");
  assert.equal(await email.getAttribute("type"), "email");
  assert.equal(await password.getAttribute("type"), "password");

  const submit = await visible("button.auth-submit");
  await submit.click();

  const emailError = await visible("#auth-email-error");
  const passwordError = await visible("#auth-password-error");
  assert.ok((await emailError.getText()).trim().length > 0);
  assert.ok((await passwordError.getText()).trim().length > 0);
});

test("sign-up password visibility toggle works", async () => {
  await driver.get(`${BASE_URL}/signup`);

  await visible("#signup-email");
  const password = await visible("#signup-password");
  await visible("#signup-confirm");
  assert.equal(await password.getAttribute("type"), "password");

  const toggle = await visible("button[aria-controls='signup-password']");
  await toggle.click();
  assert.equal(await password.getAttribute("type"), "text");

  await toggle.click();
  assert.equal(await password.getAttribute("type"), "password");
});
