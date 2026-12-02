package qa;

import static qa.Fixtures.JSON;

import com.fasterxml.jackson.databind.JsonNode;
import com.sun.net.httpserver.HttpExchange;
import com.sun.net.httpserver.HttpServer;

import java.io.IOException;
import java.net.InetSocketAddress;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.regex.Pattern;

/** Deterministic responses in the wire format expected by the Task 9 backend. */
final class LocalProvider implements AutoCloseable {
    private static final Pattern NOTE =
            Pattern.compile("\\[NOTE id=\"([^\"]+)\"[^\\n]*]\\n(.*?)\\n\\[/NOTE]", Pattern.DOTALL);
    private static final Pattern UUID =
            Pattern.compile("[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}");
    private final HttpServer server;
    private final ExecutorService executor = Executors.newVirtualThreadPerTaskExecutor();

    LocalProvider() throws IOException {
        server = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
        server.createContext("/", this::respond);
        server.setExecutor(executor);
        server.start();
    }

    String url() {
        return "http://127.0.0.1:" + server.getAddress().getPort();
    }

    private void respond(HttpExchange x) throws IOException {
        try (x) {
            if (!x.getRequestMethod().equals("POST")) {
                Gateway.send(x, 405, "application/json", new byte[0]);
                return;
            }
            try {
                JsonNode messages = JSON.readTree(x.getRequestBody()).required("messages");
                String text = messages.required(messages.size() - 1).required("content").asText();
                if (text.contains("PROVIDER_UNAVAILABLE_FIXTURE")) {
                    Gateway.send(x, 503, "application/json", new byte[0]);
                    return;
                }
                Object result =
                        text.contains("CURRENT MEDS:") && text.contains("CATALOG:")
                                ? plan(text)
                                : summary(text);
                var choice =
                        Map.of(
                                "message",
                                Map.of("content", JSON.writeValueAsString(result)),
                                "finish_reason",
                                "stop");
                Gateway.send(
                        x,
                        200,
                        "application/json",
                        JSON.writeValueAsBytes(Map.of("choices", List.of(choice))));
            } catch (IllegalArgumentException | IndexOutOfBoundsException e) {
                Gateway.send(x, 400, "application/json", new byte[0]);
            }
        }
    }

    private Object plan(String text) {
        var id = UUID.matcher(text);
        if (!id.find()) throw new IllegalArgumentException("Missing fixture note");
        var medications = new ArrayList<Map<String, String>>();
        String section = text.split("CURRENT MEDS:\n", 2)[1].split("CATALOG:", 2)[0];
        for (String line : section.lines().filter(l -> l.startsWith("- ")).toList()) {
            String[] fields = line.substring(2).split("\\|", -1);
            medications.add(Map.of("name", fields[0], "dose", fields[1], "schedule", fields[2]));
        }
        var change =
                Map.of(
                        "actionId",
                        "SCHEDULE_CHECK_IN",
                        "params",
                        Map.of("withinDays", "7"),
                        "reason",
                        "Review recorded observations.",
                        "evidenceNoteIds",
                        List.of(id.group()));
        return Map.of("changes", List.of(change), "proposedMedications", medications);
    }

    private Object summary(String text) {
        var notes = NOTE.matcher(text);
        if (!notes.find()) throw new IllegalArgumentException("Missing fixture note");
        String quote =
                notes.group(2)
                        .split("Free text \\(verbatim\\):\n", 2)[1]
                        .lines()
                        .findFirst()
                        .orElseThrow()
                        .strip();
        return Map.of(
                "observations",
                List.of(
                        Map.of(
                                "text",
                                "Recorded observation from the selected note.",
                                "noteId",
                                notes.group(1),
                                "quote",
                                quote)),
                "uncertainties",
                List.of(
                        Map.of(
                                "topic",
                                "Fixture context",
                                "detail",
                                "Synthetic provider output for integration verification.")));
    }

    @Override
    public void close() {
        server.stop(0);
        executor.close();
    }
}
