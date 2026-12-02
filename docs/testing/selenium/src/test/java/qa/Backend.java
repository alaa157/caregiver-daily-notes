package qa;

import static qa.Fixtures.*;

import com.fasterxml.jackson.databind.JsonNode;

import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.time.Duration;
import java.util.Map;
import java.util.UUID;

final class Backend {
    final URI origin;
    final HttpClient client;

    Backend(URI origin, HttpClient client) {
        this.origin = origin;
        this.client = client;
    }

    JsonNode call(String method, String path, Object data, String token, int expected) {
        try {
            var request =
                    HttpRequest.newBuilder(origin.resolve(path))
                            .timeout(Duration.ofSeconds(25))
                            .header("Content-Type", "application/json");
            if (token != null) request.header("Authorization", "Bearer " + token);
            var body =
                    data == null
                            ? HttpRequest.BodyPublishers.noBody()
                            : HttpRequest.BodyPublishers.ofByteArray(JSON.writeValueAsBytes(data));
            var response =
                    client.send(
                            request.method(method, body).build(),
                            HttpResponse.BodyHandlers.ofByteArray());
            if (response.statusCode() != expected)
                throw new AssertionError(
                        method
                                + " "
                                + URI.create(path).getPath()
                                + " returned "
                                + response.statusCode()
                                + ", expected "
                                + expected);
            return response.body().length == 0 ? JSON.nullNode() : JSON.readTree(response.body());
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
            throw new IllegalStateException("Fixture request interrupted", e);
        } catch (java.io.IOException e) {
            throw new IllegalStateException("Local backend request failed", e);
        }
    }

    Account register() {
        String email = "qa-" + UUID.randomUUID() + "@example.test";
        String password = "Fixture-" + UUID.randomUUID();
        return authenticate(email, password, true);
    }

    Account authenticate(String email, String password, boolean register) {
        var result =
                call(
                        "POST",
                        "/api/auth/" + (register ? "register" : "login"),
                        Map.of("email", email, "password", password),
                        null,
                        register ? 201 : 200);
        return new Account(this, email, password, result.required("token").asText());
    }

    static final class Account {
        final Backend api;
        final String email, password;
        private final String token;

        Account(Backend api, String email, String password, String token) {
            this.api = api;
            this.email = email;
            this.password = password;
            this.token = token;
        }

        JsonNode get(String path) {
            return api.call("GET", path, null, token, 200);
        }

        JsonNode create(String path, Object value) {
            return api.call("POST", path, value, token, 201);
        }

        String recipient() {
            return recipient("QA recipient / تجريبي");
        }

        String recipient(String name) {
            return create("/api/recipients", Map.of("name", name, "relationship", "Family"))
                    .required("id")
                    .asText();
        }

        String note(String id) {
            return note(id, "Fixture observation", DATE, Map.of());
        }

        String note(String id, String text) {
            return note(id, text, DATE, Map.of());
        }

        String note(String id, String text, String day, Map<String, Object> fields) {
            var data =
                    JSON.createObjectNode()
                            .put("recipientId", id)
                            .put("date", day)
                            .put("freeText", text);
            fields.forEach((k, v) -> data.set(k, json(v)));
            return create("/api/notes", data).required("id").asText();
        }

        JsonNode history(String id) {
            return get(
                    "/api/notes?recipientId=" + id + "&from=" + DATE + "&to=" + DATE + "&size=100");
        }

        JsonNode plans(String id) {
            return get("/api/recipients/" + id + "/plans/history");
        }
    }
}
