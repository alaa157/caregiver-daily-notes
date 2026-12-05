package qa;

import static org.junit.jupiter.api.Assertions.*;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardCopyOption;
import java.time.Duration;
import java.util.UUID;
import java.util.Map;

import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.Test;
import org.openqa.selenium.By;
import org.openqa.selenium.Dimension;
import org.openqa.selenium.Point;
import org.openqa.selenium.JavascriptExecutor;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.TakesScreenshot;
import org.openqa.selenium.chrome.ChromeDriver;
import org.openqa.selenium.chrome.ChromeOptions;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.WebDriverWait;

/**
 * Live end-to-end signup test for the currently running Rafeek web app.
 *
 * Unlike the historical BrowserTestCase suite, this test intentionally uses
 * the real frontend + backend origin supplied with -Dqa.baseUrl. It creates
 * one synthetic account in the preview's disposable in-memory H2 database.
 */
class SignupSuccessLiveCheck {
    private WebDriver driver;

    @Test
    void tcAuth003SuccessfulSignup() throws IOException {
        String baseUrl = System.getProperty("qa.baseUrl", "http://127.0.0.1:4174")
                .replaceAll("/+$", "");
        String unique = UUID.randomUUID().toString().replace("-", "").substring(0, 12);
        String email = "selenium.success." + unique + "@example.test";
        // A fresh unpredictable passphrase is generated for this run. It is
        // deliberately not logged or persisted in the repository.
        String password = "Rafeek-" + UUID.randomUUID() + "!";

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
            System.out.println("TEST CASE: TC-AUTH-003");
            System.out.println("TITLE: Successful caregiver account registration");
            System.out.println("TARGET: " + baseUrl);
            System.out.println("SYNTHETIC EMAIL: " + email);
            System.out.println("[1/6] Launching Chrome with Java Selenium WebDriver...");

            driver = new ChromeDriver(options);
            driver.manage().window().setPosition(new Point(790, 50));
            driver.manage().window().setSize(new Dimension(1120, 930));
            driver.manage().timeouts().pageLoadTimeout(Duration.ofSeconds(25));
            WebDriverWait wait = new WebDriverWait(driver, Duration.ofSeconds(20));
            var capabilities = ((ChromeDriver) driver).getCapabilities();
            var chrome = (Map<?, ?>) capabilities.getCapability("chrome");
            String driverVersion = chrome.get("chromedriverVersion").toString().split(" ")[0];
            Path reportDir = Path.of(System.getProperty(
                    "qa.resultsDir", "target/selenium-live"));
            Files.createDirectories(reportDir);
            Files.writeString(
                    reportDir.resolve("browser-SignupSuccessLiveCheck.json"),
                    Fixtures.JSON.writeValueAsString(Map.of(
                            "name", capabilities.getBrowserName(),
                            "version", capabilities.getBrowserVersion(),
                            "driver_version", driverVersion)));
            ((ChromeDriver) driver).executeCdpCommand(
                    "Page.addScriptToEvaluateOnNewDocument",
                    Map.of("source", """
                        window.__qaRegistrationStatus = null;
                        const originalFetch = window.fetch.bind(window);
                        window.fetch = (...args) => {
                          const url = typeof args[0] === 'string' ? args[0] : args[0].url;
                          return originalFetch(...args).then(response => {
                            if (url.includes('/api/auth/register')) {
                              window.__qaRegistrationStatus = response.status;
                            }
                            return response;
                          });
                        };
                        """));

            System.out.println("[2/6] Opening the Rafeek landing page...");
            driver.get(baseUrl + "/");
            wait.until(ExpectedConditions.visibilityOfElementLocated(
                    By.cssSelector("main.landing-main")));
            assertTrue(driver.getTitle().contains("Rafeek"));
            System.out.println("PASS: Landing page loaded.");
            pauseForDemo();

            System.out.println("[3/6] Selecting Create account...");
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
            System.out.println("PASS: Signup page and all three fields are visible.");
            pauseForDemo();

            System.out.println("[4/6] Entering valid synthetic registration details...");
            emailField.sendKeys(email);
            passwordField.sendKeys(password);
            confirmField.sendKeys(password);

            System.out.println("[5/6] Submitting the Create account form...");
            driver.findElement(By.cssSelector("form.auth-form button[type='submit']")).click();

            wait.until(ExpectedConditions.urlContains("/app"));
            wait.until(ExpectedConditions.visibilityOfElementLocated(
                    By.xpath("//h1[normalize-space()='Caregiver workspace']")));
            Object storedSession = ((JavascriptExecutor) driver).executeScript(
                    "return sessionStorage.getItem('caregiver-auth-session-v1')");
            assertNotNull(storedSession, "A successful signup must store a browser session.");
            assertTrue(storedSession.toString().contains("token"),
                    "The stored session must contain the authentication token.");
            Object status = wait.until(d ->
                    ((JavascriptExecutor) d).executeScript(
                            "return window.__qaRegistrationStatus"));
            assertEquals(201L, ((Number) status).longValue(),
                    "Registration endpoint should return HTTP 201.");
            System.out.println("PASS: Backend returned HTTP 201 Created.");
            System.out.println("PASS: Authentication session was stored in this browser tab.");
            System.out.println("PASS: Redirected into the authenticated Caregiver workspace.");
            pauseForDemo();

            Files.copy(
                    ((TakesScreenshot) driver).getScreenshotAs(org.openqa.selenium.OutputType.FILE).toPath(),
                    evidence.resolve("TC-AUTH-003-success.png"),
                    StandardCopyOption.REPLACE_EXISTING);
            Files.writeString(
                    evidence.resolve("TC-AUTH-003-account.txt"),
                    "TEST CASE: TC-AUTH-003\n"
                            + "RESULT: PASS\n"
                            + "Synthetic email: " + email + "\n"
                            + "Registration response: HTTP 201 Created\n"
                            + "Authenticated destination: /app (Caregiver workspace)\n"
                            + "Password: generated per run; intentionally not persisted\n");
            System.out.println("[6/6] Verifying successful workspace access.");
            System.out.println("RESULT: PASS");
        } catch (RuntimeException | AssertionError failure) {
            if (driver != null) {
                try {
                    Files.copy(
                            ((TakesScreenshot) driver).getScreenshotAs(org.openqa.selenium.OutputType.FILE).toPath(),
                            evidence.resolve("TC-AUTH-003-failure.png"),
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
