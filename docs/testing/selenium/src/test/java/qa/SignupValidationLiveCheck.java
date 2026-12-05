package qa;

import static org.junit.jupiter.api.Assertions.*;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardCopyOption;
import java.time.Duration;
import java.util.Map;
import java.util.UUID;

import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.Test;
import org.openqa.selenium.By;
import org.openqa.selenium.Dimension;
import org.openqa.selenium.JavascriptExecutor;
import org.openqa.selenium.Point;
import org.openqa.selenium.TakesScreenshot;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.chrome.ChromeDriver;
import org.openqa.selenium.chrome.ChromeOptions;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.WebDriverWait;

/**
 * Live browser test proving a previously registered email is rejected.
 *
 * The first registration and duplicate attempt both go through the real
 * Rafeek UI and the running preview backend. Only synthetic test data is used.
 */
class SignupValidationLiveCheck {
    private WebDriver driver;

    @Test
    void tcAuth004DuplicateEmailRejected() throws IOException {
        String baseUrl = System.getProperty("qa.baseUrl", "http://127.0.0.1:4174")
                .replaceAll("/+$", "");
        String unique = UUID.randomUUID().toString().replace("-", "").substring(0, 12);
        String email = "selenium.duplicate." + unique + "@example.test";
        String firstPassword = "Rafeek-First-" + UUID.randomUUID() + "!";
        String duplicatePassword = "Rafeek-Second-" + UUID.randomUUID() + "!";

        Path evidence = Path.of("target", "selenium-live");
        Files.createDirectories(evidence);

        ChromeOptions options = new ChromeOptions();
        String browserBinary = System.getenv("QA_CHROME_BINARY");
        if (browserBinary != null && !browserBinary.isBlank()) {
            options.setBinary(browserBinary);
        }
        if (!Boolean.getBoolean("qa.demo")) {
            options.addArguments("--headless=new");
        }
        options.addArguments(
                "--no-sandbox",
                "--disable-dev-shm-usage",
                "--no-first-run",
                "--no-default-browser-check",
                "--window-size=1120,930",
                "--window-position=790,50");

        String driverBinary = System.getenv("QA_CHROMEDRIVER");
        if (driverBinary != null && !driverBinary.isBlank()) {
            System.setProperty("webdriver.chrome.driver", driverBinary);
        }

        try {
            System.out.println("TEST CASE: TC-AUTH-004");
            System.out.println("TITLE: Duplicate caregiver email is rejected");
            System.out.println("TARGET: " + baseUrl);
            System.out.println("SYNTHETIC EMAIL: " + email);
            System.out.println("[1/7] Launching Chrome with Java Selenium WebDriver...");

            driver = new ChromeDriver(options);
            driver.manage().window().setPosition(new Point(790, 50));
            driver.manage().window().setSize(new Dimension(1120, 930));
            driver.manage().timeouts().pageLoadTimeout(Duration.ofSeconds(25));
            WebDriverWait wait = new WebDriverWait(driver, Duration.ofSeconds(20));

            var capabilities = ((ChromeDriver) driver).getCapabilities();
            var chrome = (Map<?, ?>) capabilities.getCapability("chrome");
            String driverVersion = chrome.get("chromedriverVersion").toString().split(" ")[0];
            Path reportDir = Path.of(System.getProperty(
                    "qa.resultsDir", "target/selenium-runs/local"));
            Files.createDirectories(reportDir);
            Files.writeString(
                    reportDir.resolve("browser-SignupValidationLiveCheck.json"),
                    Fixtures.JSON.writeValueAsString(Map.of(
                            "name", capabilities.getBrowserName(),
                            "version", capabilities.getBrowserVersion(),
                            "driver_version", driverVersion)));

            ((ChromeDriver) driver).executeCdpCommand(
                    "Page.addScriptToEvaluateOnNewDocument",
                    Map.of("source", """
                        window.__qaRegistrationStatus = null;
                        window.__qaRegistrationCode = null;
                        const originalFetch = window.fetch.bind(window);
                        window.fetch = (...args) => {
                          const url = typeof args[0] === 'string' ? args[0] : args[0].url;
                          return originalFetch(...args).then(response => {
                            if (url.includes('/api/auth/register')) {
                              window.__qaRegistrationStatus = response.status;
                              response.clone().json().then(body => {
                                window.__qaRegistrationCode = body.code || null;
                              }).catch(() => {});
                            }
                            return response;
                          });
                        };
                        """));

            System.out.println("[2/7] Opening Rafeek and navigating to Create account...");
            driver.get(baseUrl + "/");
            wait.until(ExpectedConditions.visibilityOfElementLocated(
                    By.cssSelector("main.landing-main")));
            wait.until(ExpectedConditions.elementToBeClickable(
                    By.cssSelector(".hero-actions a[href='/signup']"))).click();
            wait.until(ExpectedConditions.urlContains("/signup"));

            var emailField = wait.until(ExpectedConditions.visibilityOfElementLocated(
                    By.id("signup-email")));
            var passwordField = wait.until(ExpectedConditions.visibilityOfElementLocated(
                    By.id("signup-password")));
            var confirmField = wait.until(ExpectedConditions.visibilityOfElementLocated(
                    By.id("signup-confirm")));
            assertTrue(emailField.isDisplayed());
            assertTrue(passwordField.isDisplayed());
            assertTrue(confirmField.isDisplayed());
            pauseForDemo();

            System.out.println("[3/7] Creating the initial account through the real signup form...");
            emailField.sendKeys(email);
            passwordField.sendKeys(firstPassword);
            confirmField.sendKeys(firstPassword);
            driver.findElement(By.cssSelector("form.auth-form button[type='submit']")).click();

            wait.until(ExpectedConditions.urlContains("/app"));
            wait.until(ExpectedConditions.visibilityOfElementLocated(
                    By.xpath("//h1[normalize-space()='Caregiver workspace']")));
            Object firstStatus = wait.until(d ->
                    ((JavascriptExecutor) d).executeScript(
                            "return window.__qaRegistrationStatus"));
            assertEquals(201L, ((Number) firstStatus).longValue(),
                    "The first registration must create the account.");
            System.out.println("PASS: First registration returned HTTP 201 Created.");
            System.out.println("PASS: The account now exists in the preview backend.");
            pauseForDemo();

            System.out.println("[4/7] Clearing only this tab's session and reopening signup...");
            ((JavascriptExecutor) driver).executeScript(
                    "sessionStorage.removeItem('caregiver-auth-session-v1')");
            driver.get(baseUrl + "/signup");
            wait.until(ExpectedConditions.visibilityOfElementLocated(By.id("signup-email")));
            assertTrue(driver.getCurrentUrl().endsWith("/signup"));

            System.out.println("[5/7] Resubmitting the exact same email with valid password fields...");
            emailField = driver.findElement(By.id("signup-email"));
            passwordField = driver.findElement(By.id("signup-password"));
            confirmField = driver.findElement(By.id("signup-confirm"));
            emailField.sendKeys(email);
            passwordField.sendKeys(duplicatePassword);
            confirmField.sendKeys(duplicatePassword);
            driver.findElement(By.cssSelector("form.auth-form button[type='submit']")).click();

            System.out.println("[6/7] Verifying backend duplicate response and UI message...");
            var alert = wait.until(ExpectedConditions.visibilityOfElementLocated(
                    By.cssSelector("form.auth-form [role='alert']")));
            assertEquals(
                    "An account with this email already exists. Try signing in instead.",
                    alert.getText().trim(),
                    "The user must see the translated duplicate-email guidance.");

            Object duplicateStatus = wait.until(d ->
                    ((JavascriptExecutor) d).executeScript(
                            "return window.__qaRegistrationStatus"));
            Object duplicateCode = wait.until(d ->
                    ((JavascriptExecutor) d).executeScript(
                            "return window.__qaRegistrationCode"));
            assertEquals(422L, ((Number) duplicateStatus).longValue(),
                    "Duplicate registration must return HTTP 422.");
            assertEquals("DUPLICATE_EMAIL", duplicateCode,
                    "The backend must identify the duplicate-email error code.");
            assertTrue(driver.getCurrentUrl().endsWith("/signup"),
                    "A duplicate registration must not enter the authenticated workspace.");
            assertNull(
                    ((JavascriptExecutor) driver).executeScript(
                            "return sessionStorage.getItem('caregiver-auth-session-v1')"),
                    "A duplicate attempt must not create a new authenticated session.");

            Files.copy(
                    ((TakesScreenshot) driver).getScreenshotAs(
                            org.openqa.selenium.OutputType.FILE).toPath(),
                    evidence.resolve("TC-AUTH-004-duplicate.png"),
                    StandardCopyOption.REPLACE_EXISTING);
            Files.writeString(
                    evidence.resolve("TC-AUTH-004-account.txt"),
                    "TEST CASE: TC-AUTH-004\n"
                            + "RESULT: PASS\n"
                            + "Synthetic email: " + email + "\n"
                            + "Initial registration: HTTP 201 Created\n"
                            + "Duplicate registration: HTTP 422 / DUPLICATE_EMAIL\n"
                            + "UI: An account with this email already exists. Try signing in instead.\n"
                            + "Authenticated session created by duplicate attempt: no\n"
                            + "Passwords: generated per run; intentionally not persisted\n");

            System.out.println("PASS: Backend returned HTTP 422 / DUPLICATE_EMAIL.");
            System.out.println("PASS: Signup page displayed the duplicate-email guidance.");
            System.out.println("PASS: Duplicate attempt did not create an authenticated session.");
            System.out.println("[7/7] Duplicate email is safely rejected.");
            System.out.println("RESULT: PASS");
        } catch (RuntimeException | AssertionError failure) {
            if (driver != null) {
                try {
                    Files.copy(
                            ((TakesScreenshot) driver).getScreenshotAs(
                                    org.openqa.selenium.OutputType.FILE).toPath(),
                            evidence.resolve("TC-AUTH-004-failure.png"),
                            StandardCopyOption.REPLACE_EXISTING);
                } catch (Exception ignored) {
                    // Preserve the original Selenium assertion/driver failure.
                }
            }
            throw failure;
        }
    }

    private static void pauseForDemo() {
        long millis = Long.getLong("qa.demoPauseMs", 1200L);
        if (millis <= 0) return;
        try {
            Thread.sleep(millis);
        } catch (InterruptedException interrupted) {
            Thread.currentThread().interrupt();
            throw new IllegalStateException("Demo pause interrupted.", interrupted);
        }
    }

    @AfterEach
    void closeBrowser() {
        if (driver != null) {
            driver.quit();
            driver = null;
            System.out.println("Browser closed: ChromeDriver.quit() completed.");
        }
    }
}
