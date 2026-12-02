package qa;

import static org.junit.jupiter.api.Assertions.*;

import static qa.Fixtures.*;

import org.openqa.selenium.WebElement;

import java.io.IOException;
import java.time.LocalDate;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

class PlansTest extends BrowserTestCase {
    @ProfileTest
    void mt19SummaryPeriodEvidenceAndUncertainty(String profile) throws IOException {
        var ui = view(profile);
        var owner = owner();
        String rid = owner.recipient();
        record Boundary(String day, String quote, String id) {}
        var boundary = new HashMap<Integer, Boundary>();
        for (int days : List.of(7, 14, 30, 31)) {
            String start = LocalDate.parse(DATE).minusDays(days - 1).toString();
            String quote = "Boundary fixture " + days + " / ملاحظة";
            boundary.put(days, new Boundary(start, quote, owner.note(rid, quote, start, Map.of())));
        }
        ui.login(owner);
        ui.onSummary(rid);
        for (int days : List.of(7, 14, 30)) {
            var expected = boundary.get(days);
            ui.summary(days);
            ui.expect(
                    () -> ui.text("blockquote").equals(expected.quote()),
                    "boundary quote for " + days + " days");
            String range = ui.text(".summary-result-heading");
            assertTrue(range.contains(expected.day()) && range.contains(DATE));
            assertTrue(
                    ui.prop(".summary-evidence a", "href").endsWith(NOTES + "/" + expected.id()));
            assertTrue(ui.text(".summary-uncertainties").contains("Fixture context"));
        }
        assertEquals(
                List.of(7, 14, 30),
                ui.gate.matches("POST", "/api/summaries").stream()
                        .map(Gateway.Event::days)
                        .toList());
    }

    @ProfileTest
    void mt20ProviderFailurePreservesSafety(String profile) throws IOException {
        var ui = view(profile);
        var owner = owner();
        String rid = owner.recipient();
        String nid = owner.note(rid, "Flagged fixture", DATE, Map.of("fallReported", true));
        ui.login(owner);
        ui.onSummary(rid);
        ui.summary(7);
        assertEquals("Flagged fixture", ui.text("blockquote"));
        assertTrue(ui.text(".summary-safety").contains("HIGH"));
        owner.create(
                "/api/notes/" + nid + "/addenda",
                Map.of("freeText", "PROVIDER_UNAVAILABLE_FIXTURE"));
        ui.summary(7);
        assertTrue(
                ui.text(".summary-notice[role=status]")
                        .contains(ui.localized("unavailable", "غير متاح")));
        assertTrue(ui.text(".summary-safety").contains("HIGH"));
        assertTrue(ui.all("blockquote").isEmpty());
        assertTrue(ui.el("#summary-disclaimer").isDisplayed());
    }

    @ProfileTest
    void mt21DisclaimersOnBothScreens(String profile) throws IOException {
        var ui = view(profile);
        var owner = owner();
        String rid = owner.recipient();
        owner.note(rid);
        ui.login(owner);
        ui.onSummary(rid);
        String footer =
                ui.localized(
                        "Care-support information only. Not medical advice.",
                        "معلومات لدعم الرعاية فقط، وليست نصيحة طبية.");
        assertEquals(footer, ui.text(".footer-note"));
        assertTrue(
                ui.text("#summary-disclaimer")
                        .contains(ui.localized("not a diagnosis", "ليس تشخيص")));
        ui.generatePlan(rid);
        assertEquals(footer, ui.text(".footer-note"));
        assertTrue(ui.text(".plan-lock").contains(ui.localized("read-only", "للقراءة فقط")));
    }

    @ProfileTest
    void mt22ReviewAcceptReloadAndProvenance(String profile) throws IOException {
        var ui = view(profile);
        var owner = owner();
        String rid = owner.recipient();
        String nid = owner.note(rid, "Source for plan");
        ui.login(owner);
        ui.generatePlan(rid);
        var plans = owner.plans(rid);
        assertEquals(1, plans.size());
        var proposal = plans.get(0);
        assertEquals("SUGGESTED", proposal.required("status").asText());
        assertEquals("AI_GENERATED", proposal.required("sourceType").asText());
        ui.click(SUGGESTED + " li > .note-actions button:first-child");
        assertFalse(ui.text(".plan-confirmation").isBlank());
        assertEquals("SUGGESTED", owner.plans(rid).get(0).required("status").asText());
        ui.click(".plan-confirmation .button--primary");
        String label = ui.localized("Accepted", "مقبول");
        ui.expect(
                () -> ui.text(ACTIVE + " .plan-status").equals(label), "accepted on confirmation");
        ui.driver.navigate().refresh();
        assertEquals(label, ui.text(ACTIVE + " .plan-status"));
        var history = owner.plans(rid);
        assertEquals(1, history.size());
        var saved = history.get(0);
        assertEquals(proposal.required("id"), saved.required("id"));
        assertEquals("ACCEPTED", saved.required("status").asText());
        assertTrue(saved.required("sourceSummaryId").asText().startsWith("summary-sha256:"));
        assertTrue(ui.prop(ACTIVE + " .plan-provenance a", "href").endsWith(NOTES + "/" + nid));
        assertEquals(
                label,
                ui.text(
                        "#plan-history-"
                                + saved.required("id").asText()
                                + " summary .plan-status"));
    }

    @ProfileTest
    void mt23EditedPlanPreservesMedications(String profile) throws IOException {
        var ui = view(profile);
        var owner = app.medicationAccount(profile);
        String rid = seedId(profile, "recipient");
        owner.note(rid, "Medication preservation fixture");
        ui.login(owner);
        ui.generatePlan(rid);
        var source = owner.plans(rid).get(0);
        assertEquals("SUGGESTED", source.required("status").asText());
        assertEquals(
                json(List.of(MED)), source.required("structuredContent").required("medications"));
        String fields = ui.text(SUGGESTED + " .plan-medications");
        MED.values().forEach(v -> assertTrue(fields.contains(v)));
        assertTrue(
                ui.all(
                                SUGGESTED
                                        + " .plan-medications"
                                        + " :is(input,textarea,select,[contenteditable=true])")
                        .isEmpty());
        ui.click(SUGGESTED + " li > .note-actions button:nth-child(3)");
        var inputs = ui.all(".plan-editor input");
        assertEquals(1, inputs.size());
        assertTrue(inputs.getFirst().getDomAttribute("id").endsWith("withinDays"));
        ui.fill(".plan-editor input", "10");
        ui.click(".plan-editor [type=submit]");
        assertEquals(
                List.of("7", "10"),
                ui.all(".plan-editor .plan-confirmation dd").stream()
                        .map(WebElement::getText)
                        .toList());
        ui.click(".plan-editor .plan-confirmation .button--primary");
        ui.absent(".plan-editor");
        var history = owner.plans(rid);
        var edited = history.get(0);
        var original = history.get(1);
        assertEquals("EDITED_AND_ACCEPTED", edited.required("status").asText());
        assertEquals("ARCHIVED", original.required("status").asText());
        assertEquals(source.required("id"), edited.required("sourcePlanId"));
        assertEquals(source.required("id"), original.required("id"));
        assertTrue(edited.required("version").asInt() > original.required("version").asInt());
        assertEquals(source.required("content"), original.required("content"));
        assertEquals(
                json(Map.of("withinDays", "10")),
                edited.required("structuredContent").required("changes").get(0).required("params"));
        assertEquals(
                json(List.of(MED)), edited.required("structuredContent").required("medications"));
        ui.driver.navigate().refresh();
        String active = ui.text(ACTIVE + " .plan-medications");
        MED.values().forEach(v -> assertTrue(active.contains(v)));
        String anchor = "#plan-history-" + original.required("id").asText();
        ui.click(ACTIVE + " a[href='" + anchor + "']");
        assertEquals("true", ui.prop(anchor, "open"));
    }

    @ProfileTest
    void mt24DismissalStaysInHistory(String profile) throws IOException {
        var ui = view(profile);
        var owner = owner();
        String rid = owner.recipient();
        owner.note(rid);
        ui.login(owner);
        ui.generatePlan(rid);
        var pending = owner.plans(rid);
        assertEquals(1, pending.size());
        String id = pending.get(0).required("id").asText();
        ui.decidePlan(false);
        ui.driver.navigate().refresh();
        assertEquals(
                ui.localized("Dismissed", "مرفوض"),
                ui.text("#plan-history-" + id + " summary .plan-status"));
        assertTrue(ui.all(SUGGESTED + " .plan-card").isEmpty());
        assertTrue(ui.all(ACTIVE + " .plan-card").isEmpty());
        var history = owner.plans(rid);
        assertEquals(1, history.size());
        assertEquals("DISMISSED", history.get(0).required("status").asText());
        assertEquals(id, history.get(0).required("id").asText());
    }
}
