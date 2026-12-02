package qa;

import org.junit.jupiter.api.*;
import org.junit.jupiter.api.extension.*;
import org.openqa.selenium.chrome.*;

import java.nio.file.Path;
import java.time.Duration;
import java.util.Arrays;
import java.util.HashSet;
import java.util.List;
import java.util.stream.Stream;

@TestInstance(TestInstance.Lifecycle.PER_CLASS)
@ExtendWith(BrowserTestCase.Application.class)
abstract class BrowserTestCase {
    static final List<String> ALL_PROFILES =
            List.of(
                    "en-1280", "en-768", "en-390", "en-320", "ar-1280", "ar-768", "ar-390",
                    "ar-320");
    AppStack app;
    private ChromeDriver driver;
    private Gateway gate;

    static Stream<String> profiles() {
        var list =
                Arrays.stream(
                                System.getProperty("qa.profiles", String.join(",", ALL_PROFILES))
                                        .split(",", -1))
                        .map(String::strip)
                        .toList();
        if (!ALL_PROFILES.containsAll(list) || new HashSet<>(list).size() != list.size())
            throw new IllegalArgumentException("Choose distinct profiles from " + ALL_PROFILES);
        return list.stream();
    }

    static final class Application implements ParameterResolver {
        public boolean supportsParameter(ParameterContext p, ExtensionContext c) {
            return p.getParameter().getType() == AppStack.class;
        }

        public Object resolveParameter(ParameterContext p, ExtensionContext c) {
            return c.getRoot()
                    .getStore(ExtensionContext.Namespace.create(AppStack.class))
                    .getOrComputeIfAbsent(
                            AppStack.class,
                            k -> {
                                try {
                                    return new AppStack(AppBuild.prepare());
                                } catch (Exception e) {
                                    throw new IllegalStateException(
                                            "Local application setup failed", e);
                                }
                            },
                            AppStack.class);
        }
    }

    @BeforeAll
    void startBrowser(AppStack shared) throws java.io.IOException {
        app = shared;
        var options = new ChromeOptions();
        if (!Boolean.getBoolean("qa.demo")) options.addArguments("--headless");
        options.addArguments("--disable-dev-shm-usage");
        if ("1".equals(System.getenv("QA_CHROME_NO_SANDBOX"))) options.addArguments("--no-sandbox");
        String browser = System.getenv("QA_CHROME_BINARY"),
                binary = System.getenv("QA_CHROMEDRIVER");
        if (browser != null && !browser.isBlank()) options.setBinary(browser);
        var service = new ChromeDriverService.Builder();
        if (binary != null && !binary.isBlank())
            service.usingDriverExecutable(Path.of(binary).toFile());
        driver = new ChromeDriver(service.build(), options);
        driver.manage().timeouts().pageLoadTimeout(Duration.ofSeconds(25));
        var capabilities = driver.getCapabilities();
        var chrome = (java.util.Map<?, ?>) capabilities.getCapability("chrome");
        String driverVersion = chrome.get("chromedriverVersion").toString().split(" ")[0];
        var versions =
                java.util.Map.of(
                        "name",
                        capabilities.getBrowserName(),
                        "version",
                        capabilities.getBrowserVersion(),
                        "driver_version",
                        driverVersion);
        Path results = Path.of(System.getProperty("qa.resultsDir", "target/selenium-runs/ide"));
        java.nio.file.Files.createDirectories(results);
        Fixtures.JSON.writeValue(
                results.resolve("browser-" + getClass().getSimpleName() + ".json").toFile(),
                versions);
    }

    WebUi view(String profile) throws java.io.IOException {
        gate = new Gateway(app.dist, app.api);
        return new WebUi(driver, gate, profile);
    }

    Backend.Account owner() {
        return app.api.register();
    }

    @AfterEach
    void closeOrigin() {
        if (gate != null) {
            gate.close();
            gate = null;
        }
    }

    @AfterAll
    void closeBrowser() {
        if (driver != null) driver.quit();
    }
}
