package qa;

import static org.junit.jupiter.api.Assertions.*;

import static qa.Fixtures.*;

import org.openqa.selenium.interactions.Actions;

import java.io.IOException;
import java.net.URI;
import java.time.LocalDate;
import java.util.*;
import java.util.stream.Collectors;
import java.util.stream.IntStream;

class NotesTest extends BrowserTestCase {
    @ProfileTest
    void mt10StructuredNoteFields(String profile) throws IOException {
        var ui = view(profile);
        var owner = owner();
        String rid = owner.recipient();
        ui.login(owner);
        ui.noteForm(rid);
        var fields =
                Map.<String, Object>of(
                        "mood",
                        "Calm",
                        "appetite",
                        "Usual",
                        "sleep",
                        "Restful",
                        "mobility",
                        "Independent",
                        "medicationStatus",
                        "UNKNOWN",
                        "medicationVerified",
                        false,
                        "painScore",
                        0,
                        "fallReported",
                        true,
                        "freeText",
                        MIXED);
        for (String key : List.of("mood", "appetite", "sleep", "mobility", "painScore"))
            ui.fill("#note-" + key, fields.get(key).toString());
        for (String key : List.of("medicationStatus", "medicationVerified", "fallReported"))
            ui.select("#note-" + key, fields.get(key).toString());
        var saved = owner.get("/api/notes/" + ui.saveNote());
        fields.forEach((k, v) -> assertEquals(json(v), saved.required(k), k));
        assertEquals(rid, saved.required("recipientId").asText());
        assertEquals(DATE, saved.required("date").asText());
        assertEquals(
                fields.size(), ui.all("article[aria-labelledby='original-note-title'] dd").size());
        assertEquals(MIXED, ui.prop(ORIGINAL, "textContent"));
    }

    @ProfileTest
    void mt11InvalidNoteRemainsEditable(String profile) throws IOException {
        var ui = view(profile);
        var owner = owner();
        String id = owner.recipient();
        ui.login(owner, NOTES + "/new");
        ui.date("#note-date", "");
        ui.fill("#note-painScore", "11");
        ui.click(".note-form [type=submit]");
        for (String field : List.of("painScore", "recipientId", "date"))
            assertFalse(ui.text("#note-" + field + "-error").isBlank());
        assertTrue(ui.gate.matches("POST", "/api/notes").isEmpty());
        ui.select("#note-recipientId", id);
        ui.date("#note-date", DATE);
        ui.fill("#note-painScore", "10");
        assertEquals(10, owner.get("/api/notes/" + ui.saveNote()).required("painScore").asInt());
        assertEquals(1, ui.gate.matches("POST", "/api/notes").size());
    }

    @ProfileTest
    void mt12VerbatimBilingualNote(String profile) throws IOException {
        var ui = view(profile);
        var owner = owner();
        String id = owner.recipient();
        ui.login(owner);
        ui.noteForm(id);
        ui.saveNote();
        ui.driver.navigate().refresh();
        var element = ui.el(ORIGINAL);
        assertEquals(MIXED, element.getDomProperty("textContent"));
        assertEquals("auto", element.getDomAttribute("dir"));
        assertTrue(Set.of("pre-wrap", "break-spaces").contains(element.getCssValue("white-space")));
        ui.layout();
    }

    @ProfileTest
    void mt13SeparateAddendum(String profile) throws IOException {
        var ui = view(profile);
        var owner = owner();
        String note = owner.note(owner.recipient(), MIXED, DATE, Map.of("mood", "Calm"));
        String correction = "Correction only / تصحيح";
        ui.login(owner, NOTES + "/" + note);
        ui.addendum(correction);
        ui.driver.navigate().refresh();
        assertEquals(MIXED, ui.prop(ORIGINAL, "textContent"));
        assertEquals(correction, ui.prop(".note-addenda .note-field--wide dd", "textContent"));
        var saved = owner.get("/api/notes/" + note);
        assertEquals(MIXED, saved.required("freeText").asText());
        assertEquals("Calm", saved.required("mood").asText());
        var addenda = saved.required("addenda");
        assertEquals(1, addenda.size());
        var addition = addenda.get(0);
        assertNotEquals(note, addition.required("id").asText());
        assertEquals(correction, addition.required("freeText").asText());
        assertTrue(addition.required("mood").isNull());
    }

    @ProfileTest
    void mt14LostConfirmationAndRetry(String profile) throws IOException {
        var ui = view(profile);
        var owner = owner();
        String rid = owner.recipient();
        ui.login(owner);
        ui.noteForm(rid);
        ui.demoStep("The note is ready to save.", "الملاحظة جاهزة للحفظ.");
        ui.gate.next("POST", "/api/notes", Gateway.Fault.LOSE_ACK);
        ui.click(".note-form [type=submit]");
        ui.el(".note-form [role=alert]");
        assertFalse(ui.el("#note-freeText").isEnabled());
        assertEquals(
                ui.localized("Retry the same save", "إعادة محاولة الحفظ نفسه"),
                ui.text(".note-form [type=submit]"));
        ui.demoStep(
                "The server saved the note. Retry after the lost confirmation.",
                "الخادم حفظ الملاحظة، لكن تأكيد الحفظ لم يصل. نعيد المحاولة.");
        String note = ui.saveNote();
        var requests = ui.gate.matches("POST", "/api/notes");
        assertEquals(2, requests.size());
        var first = requests.getFirst();
        var replay = requests.getLast();
        assertEquals(201, first.upstream());
        assertNull(first.delivered());
        assertTrue(Set.of(200, 201).contains(replay.upstream()));
        assertEquals(replay.upstream(), replay.delivered());
        assertNotNull(first.key());
        assertFalse(first.key().isBlank());
        assertEquals(first.key(), replay.key());
        assertEquals(first.digest(), replay.digest());
        var history = owner.history(rid);
        assertEquals(1, history.required("totalElements").asInt());
        assertEquals(note, history.required("content").get(0).required("id").asText());
        if (Boolean.getBoolean("qa.demo")) {
            ui.visit(NOTES + "?recipientId=" + rid + "&from=" + DATE + "&to=" + DATE);
            ui.expect(() -> cards(ui).equals(Set.of(note)), "one saved note in history");
            ui.demoStep(
                    "History contains exactly one note.",
                    "السجل يحتوي على ملاحظة واحدة بعد إعادة المحاولة.");
        }
    }

    @ProfileTest
    void mt15RapidDoubleSave(String profile) throws IOException {
        var ui = view(profile);
        var owner = owner();
        String rid = owner.recipient();
        ui.login(owner);
        ui.noteForm(rid);
        ui.gate.next("POST", "/api/notes", Gateway.Fault.HOLD_ACK);
        var save = ui.pointer(".note-form [type=submit]");
        try {
            new Actions(ui.driver).doubleClick(save).perform();
            ui.expect(() -> !ui.gate.matches("POST", "/api/notes").isEmpty(), "held save request");
            assertFalse(save.isEnabled());
        } finally {
            ui.gate.releaseReply();
        }
        ui.el(ORIGINAL);
        assertEquals(1, ui.gate.matches("POST", "/api/notes").size());
        assertEquals(1, owner.history(rid).required("totalElements").asInt());
    }

    private Set<String> cards(WebUi ui) {
        return ui.all(".history-note header a").stream()
                .map(e -> e.getDomProperty("href"))
                .map(h -> h.substring(h.lastIndexOf('/') + 1))
                .collect(Collectors.toSet());
    }

    @ProfileTest
    void mt16InclusiveHistoryFiltersAndReset(String profile) throws IOException {
        var ui = view(profile);
        var owner = owner();
        String a = owner.recipient("A fixture"), b = owner.recipient("B fixture");
        String first = owner.note(a, "Boundary one", "2026-10-10", Map.of());
        String last = owner.note(a, "Boundary two", "2026-10-12", Map.of());
        owner.note(a, "Earlier", "2026-10-09", Map.of());
        owner.note(b, "Different recipient", "2026-10-11", Map.of());
        ui.login(owner, NOTES);
        String from = ui.prop("#history-from", "value"), to = ui.prop("#history-to", "value");
        ui.select("#history-recipient", a);
        ui.date("#history-from", "2026-10-10");
        ui.date("#history-to", "2026-10-12");
        ui.click(".history-filters [type=submit]");
        ui.expect(() -> cards(ui).equals(Set.of(first, last)), "two boundary notes");
        ui.click(".history-filters .button--secondary");
        ui.expect(() -> ui.prop("#history-recipient", "value").isEmpty(), "recipient filter reset");
        assertEquals(from, ui.prop("#history-from", "value"));
        assertEquals(to, ui.prop("#history-to", "value"));
        assertFalse(ui.driver.getCurrentUrl().contains("recipientId="));
    }

    @ProfileTest
    void mt17HistoryPaginationAndReload(String profile) throws IOException {
        var ui = view(profile);
        var owner = owner();
        String rid = owner.recipient();
        var ids =
                IntStream.range(0, 22)
                        .mapToObj(
                                i ->
                                        owner.note(
                                                rid,
                                                "Fixture observation",
                                                LocalDate.of(2026, 10, 1).plusDays(i).toString(),
                                                Map.of()))
                        .toList();
        ui.login(owner, NOTES + "?recipientId=" + rid + "&from=2026-10-01&to=2026-10-22");
        ui.select("#history-page-size", "20");
        ui.expect(
                () -> cards(ui).equals(Set.copyOf(ids.subList(2, 22))), "first 20 distinct notes");
        ui.click(".history-pagination button:last-child");
        var last = Set.copyOf(ids.subList(0, 2));
        ui.expect(() -> cards(ui).equals(last), "two remaining notes");
        assertEquals(
                Set.of("page=1", "recipientId=" + rid, "from=2026-10-01", "to=2026-10-22"),
                Set.of(URI.create(ui.driver.getCurrentUrl()).getQuery().split("&")));
        ui.driver.navigate().refresh();
        ui.expect(() -> cards(ui).equals(last), "restored page");
        assertFalse(ui.el(".history-pagination button:last-child").isEnabled());
    }

    @ProfileTest
    void mt18EmptyFailedAndRecoveredHistory(String profile) throws IOException {
        var ui = view(profile);
        var owner = owner();
        String note = owner.note(owner.recipient());
        ui.login(owner, NOTES + "?from=2026-01-01&to=2026-01-01");
        assertFalse(ui.text(".history-results .feedback--empty").isBlank());
        ui.gate.next("GET", "/api/notes", Gateway.Fault.UNAVAILABLE);
        ui.visit(NOTES + "?from=" + DATE + "&to=" + DATE);
        assertFalse(ui.text(".history-results .feedback--error").isBlank());
        ui.click(".history-results .feedback-retry");
        ui.expect(() -> cards(ui).equals(Set.of(note)), "history retry recovers");
        var statuses =
                ui.gate.matches("GET", "/api/notes").stream()
                        .map(Gateway.Event::delivered)
                        .toList();
        assertEquals(List.of(503, 200), statuses.subList(statuses.size() - 2, statuses.size()));
    }
}
