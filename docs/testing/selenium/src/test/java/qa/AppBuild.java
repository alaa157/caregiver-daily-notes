package qa;

import static java.nio.file.StandardCopyOption.REPLACE_EXISTING;
import static java.nio.file.StandardOpenOption.CREATE;
import static java.nio.file.StandardOpenOption.WRITE;

import java.io.File;
import java.io.IOException;
import java.io.InputStream;
import java.net.InetSocketAddress;
import java.net.ProxySelector;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.channels.FileChannel;
import java.nio.file.Files;
import java.nio.file.Path;
import java.time.Duration;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import java.util.regex.Pattern;
import java.util.zip.ZipInputStream;

/** Builds only the disposable copy of the application used for this test baseline. */
final class AppBuild {
    static final String REVISION = "30b01f08bc51c8da2ed11bbc89dba1f3a73dfbe7";
    static final boolean WINDOWS =
            System.getProperty("os.name").toLowerCase(Locale.ROOT).contains("win");
    static final Path CACHE = Path.of(".qa-cache").toAbsolutePath();
    private static final String ARCHIVE_ROOT = "caregiver-daily-notes-" + REVISION;

    static Path prepare() throws Exception {
        Files.createDirectories(CACHE);
        try (var channel = FileChannel.open(CACHE.resolve("build.lock"), CREATE, WRITE);
                var lock = channel.lock()) {
            Path repo = CACHE.resolve(ARCHIVE_ROOT);
            Path ready = repo.resolve(".build-complete");
            if (Files.exists(ready)
                    && Files.exists(repo.resolve("web/dist/index.html"))
                    && Files.exists(
                            repo.resolve(
                                    "backend/target/classes/com/caregiver/config/CaregiverApplication.class"))
                    && classpathReady(repo)) {
                return repo;
            }
            Path zip = CACHE.resolve("task9.zip");
            if (!Files.isRegularFile(zip)) download(zip);
            unpack(zip, repo);
            Path web = repo.resolve("web");
            Path page = web.resolve("src/features/notes/NotesPages.tsx");
            String source = Files.readString(page);
            // Resolve the React component explicitly on case-insensitive Windows filesystems.
            Files.writeString(page, source.replace("from './NoteForm';", "from './NoteForm.tsx';"));
            String npm = WINDOWS ? "npm.cmd" : "npm";
            run(web, List.of(npm, "ci", "--no-audit", "--no-fund"));
            run(web, List.of(npm, "run", "build"));
            String mvnName = WINDOWS ? "mvn.cmd" : "mvn";
            String home =
                    System.getProperty(
                            "qa.mavenHome", System.getenv().getOrDefault("MAVEN_HOME", ""));
            String mvn = home.isBlank() ? mvnName : Path.of(home, "bin", mvnName).toString();
            var args = new ArrayList<>(List.of(mvn, "-B", "-ntp"));
            String settings = System.getenv("QA_MAVEN_SETTINGS");
            if (settings != null && !settings.isBlank()) args.addAll(List.of("-s", settings));
            args.addAll(
                    List.of(
                            "-f",
                            "backend/pom.xml",
                            "compile",
                            "dependency:build-classpath",
                            "-Dmdep.outputFile=target/selenium-classpath.txt"));
            run(repo, args);
            if (!classpathReady(repo))
                throw new IOException("The backend dependency classpath is incomplete.");
            Files.writeString(ready, REVISION);
            return repo;
        }
    }

    static String classpath(Path repo) throws IOException {
        return Files.readString(repo.resolve("backend/target/selenium-classpath.txt")).strip();
    }

    private static boolean classpathReady(Path repo) throws IOException {
        if (!Files.isRegularFile(repo.resolve("backend/target/selenium-classpath.txt")))
            return false;
        String jars = classpath(repo);
        return !jars.isBlank()
                && java.util.Arrays.stream(jars.split(Pattern.quote(File.pathSeparator)))
                        .allMatch(p -> Files.isRegularFile(Path.of(p)));
    }

    private static void download(Path destination) throws Exception {
        URI url =
                URI.create(
                        "https://codeload.github.com/alaa157/caregiver-daily-notes/zip/"
                                + REVISION);
        var builder =
                HttpClient.newBuilder()
                        .connectTimeout(Duration.ofSeconds(25))
                        .followRedirects(HttpClient.Redirect.NORMAL);
        String proxy = System.getenv().getOrDefault("HTTPS_PROXY", System.getenv("https_proxy"));
        if (proxy != null && !proxy.isBlank()) {
            URI uri = URI.create(proxy);
            builder.proxy(
                    ProxySelector.of(
                            new InetSocketAddress(
                                    uri.getHost(), uri.getPort() > 0 ? uri.getPort() : 80)));
        }
        Path partial = CACHE.resolve("task9.partial");
        try (HttpClient client = builder.build()) {
            var req = HttpRequest.newBuilder(url).timeout(Duration.ofMinutes(3)).GET().build();
            var response = client.send(req, HttpResponse.BodyHandlers.ofInputStream());
            try (InputStream body = response.body()) {
                if (response.statusCode() != 200)
                    throw new IOException("Task 9 download returned HTTP " + response.statusCode());
                Files.copy(body, partial, REPLACE_EXISTING);
            }
            Files.move(partial, destination, REPLACE_EXISTING);
        } finally {
            Files.deleteIfExists(partial);
        }
    }

    private static void unpack(Path zip, Path repo) throws IOException {
        try (var stream = new ZipInputStream(Files.newInputStream(zip))) {
            for (var entry = stream.getNextEntry(); entry != null; entry = stream.getNextEntry()) {
                Path path = CACHE.resolve(entry.getName()).normalize();
                if (!path.startsWith(repo))
                    throw new IOException("Unexpected path in the Task 9 archive.");
                if (entry.isDirectory()) Files.createDirectories(path);
                else {
                    Files.createDirectories(path.getParent());
                    Files.copy(stream, path, REPLACE_EXISTING);
                }
            }
        }
        if (!Files.isRegularFile(repo.resolve("backend/pom.xml")))
            throw new IOException("Incomplete Task 9 archive.");
    }

    private static void run(Path directory, List<String> command) throws Exception {
        List<String> actual = new ArrayList<>();
        if (WINDOWS) actual.addAll(List.of("cmd.exe", "/d", "/c", "call"));
        actual.addAll(command);
        var process = new ProcessBuilder(actual).directory(directory.toFile()).inheritIO().start();
        if (process.waitFor() != 0)
            throw new IOException("Build step failed: " + command.getFirst());
    }

    public static void main(String[] args) throws Exception {
        System.out.println("Prepared application: " + prepare());
    }
}
