package qa;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;

import java.nio.charset.StandardCharsets;
import java.util.Map;
import java.util.UUID;

final class Fixtures {
    static final ObjectMapper JSON = new ObjectMapper();
    static final String DATE = "2026-10-26";
    static final String MIXED = "  ملاحظة يومية / English text\nالسطر الثاني — 42  ";
    static final Map<String, String> MED =
            Map.of(
                    "name",
                    "QA sample item",
                    "dose",
                    "Fixture quantity A",
                    "schedule",
                    "Fixture slot B");
    static final String REC = "/app/recipients",
            NOTES = "/app/notes",
            PLANS = NOTES + "/plans",
            SUMMARY = NOTES + "/summary";
    static final String ORIGINAL =
            "article[aria-labelledby='original-note-title'] .note-field--wide dd";
    static final String ACTIVE = "section[aria-labelledby='plans-active']",
            SUGGESTED = ".plan-suggestions";
    static final String SESSION = "caregiver-auth-session-v1";

    static String seedId(String profile, String kind) {
        return UUID.nameUUIDFromBytes(
                        ("task9:" + profile + ":" + kind).getBytes(StandardCharsets.UTF_8))
                .toString();
    }

    static JsonNode json(Object value) {
        return JSON.valueToTree(value);
    }

    private Fixtures() {}
}
