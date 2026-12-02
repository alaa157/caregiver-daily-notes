package qa;

import static qa.Fixtures.JSON;

import com.sun.net.httpserver.HttpExchange;
import com.sun.net.httpserver.HttpServer;

import java.io.IOException;
import java.net.InetSocketAddress;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.security.MessageDigest;
import java.time.Duration;
import java.util.HexFormat;
import java.util.List;
import java.util.concurrent.*;

/** A separate loopback origin for each test invocation, with one-shot transport faults. */
final class Gateway implements AutoCloseable {
    enum Fault {
        UNAUTHORIZED,
        UNAVAILABLE,
        LOSE_ACK,
        HOLD_ACK
    }

    record Event(
            String method,
            String path,
            Integer upstream,
            Integer delivered,
            String digest,
            String key,
            int days) {}

    private final HttpServer server;
    private final ExecutorService executor = Executors.newVirtualThreadPerTaskExecutor();
    private final List<Event> events = new CopyOnWriteArrayList<>();
    private final ConcurrentMap<String, Fault> faults = new ConcurrentHashMap<>();
    private final CountDownLatch release = new CountDownLatch(1);
    private final Path dist;
    private final Backend api;
    final String origin;

    Gateway(Path dist, Backend api) throws IOException {
        this.dist = dist;
        this.api = api;
        server = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
        origin = "http://127.0.0.1:" + server.getAddress().getPort();
        server.createContext("/", this::handle);
        server.setExecutor(executor);
        server.start();
    }

    void next(String method, String path, Fault fault) {
        faults.put(method + " " + path, fault);
    }

    List<Event> matches(String method, String path) {
        return events.stream()
                .filter(e -> e.method().equals(method) && e.path().equals(path))
                .toList();
    }

    void releaseReply() {
        release.countDown();
    }

    private void handle(HttpExchange x) throws IOException {
        try (x) {
            String path = x.getRequestURI().getPath();
            if (path.startsWith("/api/") || path.equals("/v3/api-docs")) {
                proxy(x, path);
                return;
            }
            if (!x.getRequestMethod().equals("GET")) {
                send(x, 405, "text/plain", new byte[0]);
                return;
            }
            if (path.equals("/qa-blank")) {
                send(
                        x,
                        200,
                        "text/html",
                        "<!doctype html><title>QA</title>".getBytes(StandardCharsets.UTF_8));
                return;
            }
            boolean route =
                    path.equals("/")
                            || path.equals("/login")
                            || path.equals("/app")
                            || path.startsWith("/app/");
            Path file = dist.resolve(route ? "index.html" : path.substring(1)).normalize();
            if (!file.startsWith(dist) || !Files.isRegularFile(file)) {
                send(x, 404, "text/plain", new byte[0]);
                return;
            }
            String type =
                    path.endsWith(".js") ? "application/javascript" : Files.probeContentType(file);
            send(
                    x,
                    200,
                    type == null ? "application/octet-stream" : type,
                    Files.readAllBytes(file));
        }
    }

    private void proxy(HttpExchange x, String path) throws IOException {
        String method = x.getRequestMethod();
        byte[] payload = x.getRequestBody().readAllBytes();
        Fault fault = faults.remove(method + " " + path);
        Integer upstream = null;
        int status;
        String type = "application/json";
        byte[] result;
        if (fault == Fault.UNAUTHORIZED || fault == Fault.UNAVAILABLE) {
            status = fault == Fault.UNAUTHORIZED ? 401 : 503;
            result = JSON.writeValueAsBytes(java.util.Map.of("code", fault.name()));
        } else {
            var req =
                    HttpRequest.newBuilder(api.origin.resolve(x.getRequestURI()))
                            .timeout(Duration.ofSeconds(30));
            for (String h : List.of("Content-Type", "Authorization", "Idempotency-Key", "Accept")) {
                String v = x.getRequestHeaders().getFirst(h);
                if (v != null) req.header(h, v);
            }
            try {
                var resp =
                        api.client.send(
                                req.method(
                                                method,
                                                payload.length == 0
                                                        ? HttpRequest.BodyPublishers.noBody()
                                                        : HttpRequest.BodyPublishers.ofByteArray(
                                                                payload))
                                        .build(),
                                HttpResponse.BodyHandlers.ofByteArray());
                status = resp.statusCode();
                upstream = status;
                result = resp.body();
                type = resp.headers().firstValue("Content-Type").orElse(type);
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
                return;
            }
        }
        int days =
                path.equals("/api/summaries") && method.equals("POST")
                        ? JSON.readTree(payload).path("periodDays").asInt()
                        : 0;
        String digest;
        try {
            digest = HexFormat.of().formatHex(MessageDigest.getInstance("SHA-256").digest(payload));
        } catch (java.security.NoSuchAlgorithmException impossible) {
            throw new IllegalStateException(impossible);
        }
        events.add(
                new Event(
                        method,
                        path,
                        upstream,
                        fault == Fault.LOSE_ACK ? null : Integer.valueOf(status),
                        digest,
                        x.getRequestHeaders().getFirst("Idempotency-Key"),
                        days));
        if (fault == Fault.LOSE_ACK) return;
        if (fault == Fault.HOLD_ACK) {
            try {
                release.await(15, TimeUnit.SECONDS);
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
                return;
            }
        }
        send(x, status, type, result);
    }

    static void send(HttpExchange x, int status, String type, byte[] body) throws IOException {
        x.getResponseHeaders().set("Content-Type", type);
        x.getResponseHeaders().set("Cache-Control", "no-store");
        x.getResponseHeaders().set("Connection", "close");
        x.sendResponseHeaders(status, body.length == 0 ? -1 : body.length);
        if (body.length > 0) x.getResponseBody().write(body);
    }

    @Override
    public void close() {
        releaseReply();
        server.stop(0);
        executor.close();
    }
}
