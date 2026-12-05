package qa;

import static qa.Fixtures.JSON;

import org.w3c.dom.Element;

import java.nio.file.Files;
import java.nio.file.Path;
import java.time.Instant;
import java.time.LocalDateTime;
import java.time.ZoneOffset;
import java.time.format.DateTimeFormatter;
import java.util.*;
import java.util.regex.Pattern;

import javax.xml.XMLConstants;
import javax.xml.parsers.DocumentBuilderFactory;

/** Exports results from this invocation's Surefire XML, including focused runs. */
public final class RunReport {
    private static final Pattern TEST =
            Pattern.compile("^(mt(\\d{2})[A-Za-z0-9]+).*\\[(en|ar)-(1280|768|390|320)]$");

    private record Row(
            String caseId,
            String method,
            String language,
            int width,
            String result,
            double seconds) {}

    public static void main(String[] args) throws Exception {
        Path dir = Path.of(args[0]);
        var parser = DocumentBuilderFactory.newInstance();
        parser.setFeature("http://apache.org/xml/features/disallow-doctype-decl", true);
        parser.setAttribute(XMLConstants.ACCESS_EXTERNAL_DTD, "");
        parser.setAttribute(XMLConstants.ACCESS_EXTERNAL_SCHEMA, "");
        var rows = new ArrayList<Row>();
        var seen = new HashSet<String>();
        try (var reports = Files.newDirectoryStream(dir.resolve("junit"), "TEST-*.xml")) {
            for (Path report : reports) {
                var cases =
                        parser.newDocumentBuilder()
                                .parse(report.toFile())
                                .getElementsByTagName("testcase");
                for (int i = 0; i < cases.getLength(); i++) {
                    var test = (Element) cases.item(i);
                    String testName = test.getAttribute("name");
                    var match = TEST.matcher(testName);
                    String key, method, language;
                    int width;
                    if (match.matches()) {
                        key = "MT-" + match.group(2);
                        method = match.group(1);
                        language = match.group(3);
                        width = Integer.parseInt(match.group(4));
                    } else if ("tcAuth003SuccessfulSignup".equals(testName)
                            || "tcAuth004DuplicateEmailRejected".equals(testName)) {
                        // Current-app live signup tests use one viewport, not
                        // historical language/viewport profile executions.
                        key = testName.startsWith("tcAuth003")
                                ? "TC-AUTH-003"
                                : "TC-AUTH-004";
                        method = testName;
                        language = "live";
                        width = 0;
                    } else {
                        throw new IllegalStateException("Unrecognized JUnit case: " + testName);
                    }
                    if (!seen.add(key + "/" + language + "/" + width))
                        throw new IllegalStateException("Duplicate execution: " + key);
                    String result =
                            List.of("failure", "error", "skipped").stream()
                                    .filter(t -> test.getElementsByTagName(t).getLength() > 0)
                                    .findFirst()
                                    .orElse("passed");
                    rows.add(
                            new Row(
                                    key,
                                    method,
                                    language,
                                    width,
                                    result,
                                    Double.parseDouble(test.getAttribute("time"))));
                }
            }
        }
        if (rows.isEmpty()) throw new IllegalStateException("No JUnit executions found");
        rows.sort(
                Comparator.comparing(Row::caseId)
                        .thenComparing(r -> !r.language().equals("en"))
                        .thenComparing(Comparator.comparingInt(Row::width).reversed()));
        var csv = new StringBuilder("case_id,java_test,language,viewport_css_px,result,seconds\n");
        rows.forEach(
                r ->
                        csv.append(
                                "%s,%s,%s,%d,%s,%s%n"
                                        .formatted(
                                                r.caseId(),
                                                r.method(),
                                                r.language(),
                                                r.width(),
                                                r.result(),
                                                r.seconds())));
        Files.writeString(dir.resolve("executions.csv"), csv);

        var info = new LinkedHashMap<String, Object>();
        Instant start =
                LocalDateTime.parse(args[1], DateTimeFormatter.ofPattern("yyyyMMdd-HHmmss-SSS"))
                        .toInstant(ZoneOffset.UTC);
        info.put("project", "DEPI Caregiver Daily Notes");
        boolean liveApp = rows.stream().anyMatch(
                r -> r.caseId().equals("TC-AUTH-003") || r.caseId().equals("TC-AUTH-004"));
        info.put("revision", liveApp ? "current-live-preview" : AppBuild.REVISION);
        info.put("started_utc", start.toString());
        info.put("finished_utc", Instant.now().toString());
        info.put(
                "profiles",
                rows.stream().map(r -> r.language() + "-" + r.width()).distinct().toList());
        info.put("cases", rows.stream().map(Row::caseId).distinct().count());
        info.put("executions", rows.size());
        var counts = new LinkedHashMap<String, Long>();
        for (String status : List.of("passed", "failure", "error", "skipped"))
            counts.put(status, rows.stream().filter(r -> r.result().equals(status)).count());
        info.put("outcomes", counts);
        info.put("selenium", args[2]);
        info.put("junit_jupiter", args[3]);
        info.put("java", System.getProperty("java.version"));
        info.put("os", System.getProperty("os.name"));
        var browsers = new HashSet<com.fasterxml.jackson.databind.JsonNode>();
        try (var files = Files.newDirectoryStream(dir, "browser-*.json")) {
            for (Path file : files) browsers.add(JSON.readTree(file.toFile()));
        }
        if (browsers.size() != 1)
            throw new IllegalStateException("Missing or inconsistent browser/driver versions.");
        info.put("browser", browsers.iterator().next());
        info.put(
                "backend",
                liveApp
                        ? "Current Rafeek preview backend / in-memory H2 (PostgreSQL mode)"
                        : "Local Spring Boot / disposable H2 in PostgreSQL mode");
        info.put("ai", liveApp ? "Not used" : "Loopback Java test provider");
        Files.writeString(
                dir.resolve("run.json"),
                JSON.writerWithDefaultPrettyPrinter().writeValueAsString(info) + "\n");
        System.out.println("Selenium results: " + dir.toAbsolutePath());
    }

    private RunReport() {}
}
