package qa;

import static qa.Fixtures.*;

import org.junit.jupiter.api.extension.ExtensionContext;
import org.mindrot.jbcrypt.BCrypt;

import java.io.File;
import java.io.IOException;
import java.net.InetAddress;
import java.net.ServerSocket;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.file.Files;
import java.nio.file.Path;
import java.time.Duration;
import java.util.List;
import java.util.Map;
import java.util.UUID;
import java.util.concurrent.TimeUnit;

final class AppStack implements ExtensionContext.Store.CloseableResource {
    final Path dist;
    final Backend api;
    private final String seedPassword = UUID.randomUUID().toString();
    private final HttpClient http =
            HttpClient.newBuilder()
                    .version(HttpClient.Version.HTTP_1_1)
                    .connectTimeout(Duration.ofSeconds(4))
                    .build();
    private final Path seedDirectory;
    private final LocalProvider provider;
    private Process spring;

    AppStack(Path repo) throws Exception {
        dist = repo.resolve("web/dist");
        seedDirectory = Files.createTempDirectory("caregiver-selenium-");
        provider = new LocalProvider();
        int port;
        try (var socket = new ServerSocket(0, 1, InetAddress.getByName("127.0.0.1"))) {
            port = socket.getLocalPort();
        }
        api = new Backend(URI.create("http://127.0.0.1:" + port), http);
        try {
            seedMedicationPlans();
            Path logDir = Path.of("target", "selenium-logs");
            Files.createDirectories(logDir);
            Path log = logDir.resolve("backend-" + UUID.randomUUID() + ".log").toAbsolutePath();
            String java =
                    Path.of(
                                    System.getProperty("java.home"),
                                    "bin",
                                    AppBuild.WINDOWS ? "java.exe" : "java")
                            .toString();
            String cp =
                    repo.resolve("backend/target/classes")
                            + File.pathSeparator
                            + AppBuild.classpath(repo);
            var builder =
                    new ProcessBuilder(
                            java,
                            "-Xmx640m",
                            "-XX:ActiveProcessorCount=4",
                            "-cp",
                            cp,
                            "com.caregiver.config.CaregiverApplication");
            var env = builder.environment();
            env.put("SERVER_ADDRESS", "127.0.0.1");
            env.put("SERVER_PORT", Integer.toString(port));
            env.put("JWT_SECRET", UUID.randomUUID().toString() + UUID.randomUUID());
            env.put(
                    "SPRING_DATASOURCE_URL",
                    "jdbc:h2:mem:selenium;MODE=PostgreSQL;DB_CLOSE_DELAY=-1");
            env.put("SPRING_DATASOURCE_DRIVER_CLASS_NAME", "org.h2.Driver");
            env.put("SPRING_DATASOURCE_USERNAME", "sa");
            env.put("SPRING_DATASOURCE_PASSWORD", "");
            env.put("SPRING_FLYWAY_PLACEHOLDER_REPLACEMENT", "false");
            env.put(
                    "SPRING_FLYWAY_LOCATIONS",
                    "classpath:db/migration,filesystem:"
                            + seedDirectory.toString().replace('\\', '/'));
            env.put("LLM_BASE_URL", provider.url());
            env.put("LLM_BACKUP_BASE_URL", provider.url());
            env.put("LLM_API_KEY", "");
            env.put("LLM_BACKUP_API_KEY", "");
            env.put("LLM_MAX_ATTEMPTS", "1");
            spring =
                    builder.directory(repo.toFile())
                            .redirectErrorStream(true)
                            .redirectOutput(log.toFile())
                            .start();
            awaitReady(log);
        } catch (Exception e) {
            close();
            throw e;
        }
    }

    private void awaitReady(Path log) throws Exception {
        var request =
                HttpRequest.newBuilder(api.origin.resolve("/v3/api-docs"))
                        .timeout(Duration.ofSeconds(2))
                        .GET()
                        .build();
        long deadline = System.nanoTime() + Duration.ofSeconds(90).toNanos();
        while (spring.isAlive() && System.nanoTime() < deadline) {
            try {
                var response = http.send(request, HttpResponse.BodyHandlers.ofByteArray());
                if (response.statusCode() == 200 && JSON.readTree(response.body()).has("openapi"))
                    return;
            } catch (IOException starting) {
                /* Spring is still binding its port. */
            }
            Thread.sleep(250);
        }
        throw new IOException("Spring did not become ready. See " + log);
    }

    Backend.Account medicationAccount(String profile) {
        return api.authenticate("meds-" + profile + "@example.test", seedPassword, false);
    }

    private void seedMedicationPlans() throws IOException {
        String hash = BCrypt.hashpw(seedPassword, BCrypt.gensalt());
        String doc =
                JSON.writeValueAsString(
                        Map.of(
                                "schemaVersion",
                                1,
                                "changes",
                                List.of(),
                                "medications",
                                List.of(MED)));
        var sql = new StringBuilder();
        for (String profile : BrowserTestCase.ALL_PROFILES) {
            String account = seedId(profile, "account"), recipient = seedId(profile, "recipient");
            sql.append(
                    "INSERT INTO caregivers(id,email,password_hash) VALUES ('%s','meds-%s@example.test','%s');%n"
                            .formatted(account, profile, hash));
            sql.append(
                    "INSERT INTO care_recipients(id,caregiver_id,name) VALUES ('%s','%s','Medication fixture');%n"
                            .formatted(recipient, account));
            sql.append(
                    ("INSERT INTO"
                         + " care_plan_versions(id,recipient_id,version_number,status,content,source_type,active_accepted_key)"
                         + " VALUES ('%s','%s',1,'ACCEPTED','%s','AI_GENERATED',TRUE);%n")
                            .formatted(seedId(profile, "plan"), recipient, doc));
        }
        Files.writeString(seedDirectory.resolve("afterMigrate.sql"), sql);
    }

    @Override
    public void close() throws Exception {
        try {
            if (spring != null && spring.isAlive()) {
                spring.destroy();
                if (!spring.waitFor(8, TimeUnit.SECONDS)) spring.destroyForcibly().waitFor();
            }
        } finally {
            provider.close();
            http.close();
            Files.deleteIfExists(seedDirectory.resolve("afterMigrate.sql"));
            Files.deleteIfExists(seedDirectory);
        }
    }
}
