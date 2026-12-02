package qa;

import static org.junit.jupiter.api.Assertions.*;

import static qa.Fixtures.*;

import java.io.IOException;
import java.time.OffsetDateTime;
import java.util.List;
import java.util.Set;
import java.util.stream.Collectors;

class AccessTest extends BrowserTestCase {
    @ProfileTest
    void mt01ProtectedDeepLink(String profile) throws IOException {
        var ui = view(profile);
        ui.visit(REC);
        ui.el("#auth-email");
        ui.expectPath("/login");
        assertTrue(ui.all(".recipient-card,.recipient-details,.auth-logout").isEmpty());
        assertTrue(ui.gate.matches("GET", "/api/recipients").isEmpty());
        ui.layout();
    }

    @ProfileTest
    void mt02RejectedThenValidLogin(String profile) throws IOException {
        var ui = view(profile);
        var owner = owner();
        ui.visit("/app");
        ui.credentials(owner.email, "Deliberately-wrong-fixture");
        assertTrue(ui.text(".auth-error").contains(ui.localized("incorrect", "غير صحيحة")));
        assertEquals("", ui.prop("#auth-password", "value"));
        ui.credentials(owner.email, owner.password);
        ui.el(".auth-logout");
        ui.expectPath("/app");
        assertEquals(
                List.of(401, 200),
                ui.gate.matches("POST", "/api/auth/login").stream()
                        .map(Gateway.Event::upstream)
                        .toList());
    }

    @ProfileTest
    void mt03LoginValidation(String profile) throws IOException {
        var ui = view(profile);
        ui.visit("/login");
        ui.click(".auth-submit");
        assertFalse(ui.text("#auth-email-error").isBlank());
        assertFalse(ui.text("#auth-password-error").isBlank());
        ui.fill("#auth-email", "invalid-address");
        ui.fill("#auth-password", "Fixture-value");
        ui.click(".auth-submit");
        assertEquals("true", ui.el("#auth-email").getDomAttribute("aria-invalid"));
        assertFalse(ui.text("#auth-email-error").isBlank());
        ui.expectPath("/login");
        assertTrue(ui.gate.matches("POST", "/api/auth/login").isEmpty());
    }

    @ProfileTest
    void mt04ReloadLogoutAndRevisit(String profile) throws IOException {
        var ui = view(profile);
        ui.login(owner(), REC);
        ui.driver.navigate().refresh();
        ui.el(".auth-logout");
        ui.expectPath(REC);
        assertEquals(true, ui.js("return !!sessionStorage.getItem(arguments[0])", SESSION));
        ui.click(".auth-logout");
        ui.el("#auth-email");
        assertEquals(false, ui.js("return !!sessionStorage.getItem(arguments[0])", SESSION));
        ui.visit(REC);
        ui.el(".auth-form");
        ui.expectPath("/login");
    }

    @ProfileTest
    void mt05RejectedSession(String profile) throws IOException {
        var ui = view(profile);
        ui.login(owner());
        ui.gate.next("GET", "/api/recipients", Gateway.Fault.UNAUTHORIZED);
        ui.click("nav a[href='/app/recipients']");
        ui.el(".auth-form");
        ui.expectPath("/login");
        assertTrue(
                ui.text(".notice[role=alert]").contains(ui.localized("expired", "انتهت صلاحية")));
        assertEquals(false, ui.js("return !!sessionStorage.getItem(arguments[0])", SESSION));
        assertEquals(
                List.of(401),
                ui.gate.matches("GET", "/api/recipients").stream()
                        .map(Gateway.Event::delivered)
                        .toList());
    }

    @ProfileTest
    void mt06CreateRecipientWithCommittedTimestamps(String profile) throws IOException {
        var ui = view(profile);
        var owner = owner();
        ui.login(owner, REC);
        String id = ui.createRecipient("Selenium / مستفيد");
        var record = owner.get("/api/recipients/" + id);
        assertEquals("Selenium / مستفيد", record.required("name").asText());
        assertEquals(record.required("name").asText(), ui.text(".recipient-record-heading h2"));
        assertEquals("Family", record.required("relationship").asText());
        assertEquals(
                record.required("relationship").asText(), ui.text(".recipient-details dd bdi"));
        var dates =
                ui.all(".recipient-details time").stream()
                        .map(e -> e.getDomAttribute("datetime"))
                        .toList();
        assertEquals(
                List.of(
                        record.required("createdAt").asText(),
                        record.required("updatedAt").asText()),
                dates);
        dates.forEach(OffsetDateTime::parse);
        var recipients = owner.get("/api/recipients");
        assertEquals(1, recipients.size());
        assertEquals(id, recipients.get(0).required("id").asText());
        assertEquals(1, ui.gate.matches("POST", "/api/recipients").size());
    }

    @ProfileTest
    void mt07EditAndReloadRecipient(String profile) throws IOException {
        var ui = view(profile);
        var owner = owner();
        String id = owner.recipient();
        ui.login(owner, REC + "/" + id);
        ui.click("a[href$='/edit']");
        ui.el("#recipient-name");
        assertEquals(
                Set.of("name", "relationship"),
                ui.all(".recipient-form input").stream()
                        .map(e -> e.getDomAttribute("name"))
                        .collect(Collectors.toSet()));
        ui.fill("#recipient-name", "Updated / مُحدّث");
        ui.fill("#recipient-relationship", "Relative");
        ui.click(".recipient-form [type=submit]");
        ui.el(".recipient-success");
        ui.driver.navigate().refresh();
        assertEquals("Updated / مُحدّث", ui.text(".recipient-record-heading h2"));
        assertEquals("Relative", ui.text(".recipient-details dd bdi"));
    }

    @ProfileTest
    void mt08CancelThenDeactivateAndKeepHistory(String profile) throws IOException {
        var ui = view(profile);
        var owner = owner();
        String id = owner.recipient();
        String note = owner.note(id, "Preserved synthetic history");
        ui.login(owner, REC + "/" + id);
        ui.click(".recipient-danger-outline");
        ui.click("dialog .button--secondary");
        ui.absent("dialog");
        assertTrue(owner.get("/api/recipients/" + id).required("active").asBoolean());
        ui.click(".recipient-danger-outline");
        ui.click("dialog .recipient-danger");
        ui.el(".recipient-status--inactive");
        assertFalse(owner.get("/api/recipients/" + id).required("active").asBoolean());
        ui.visit(REC + "/" + id + "/edit");
        ui.el(".recipient-inactive-notice");
        assertTrue(ui.all(".recipient-form").isEmpty());
        ui.visit(NOTES + "/" + note);
        assertEquals("Preserved synthetic history", ui.prop(ORIGINAL, "textContent"));
    }

    @ProfileTest
    void mt09SecondCaregiverSeesOwnRecords(String profile) throws IOException {
        var ui = view(profile);
        var first = owner();
        var second = owner();
        String privateId = first.recipient("Private fixture A");
        second.recipient("Visible fixture B");
        ui.login(second, REC);
        assertEquals("Visible fixture B", ui.text(".recipient-card h2"));
        assertEquals(1, ui.all(".recipient-card").size());
        ui.visit(REC + "/" + privateId);
        assertFalse(ui.text(".feedback--error").isBlank());
        assertFalse(ui.text("main").contains("Private fixture A"));
        assertTrue(ui.all(".recipient-details,.recipient-form").isEmpty());
        assertEquals(
                List.of(404),
                ui.gate.matches("GET", "/api/recipients/" + privateId).stream()
                        .map(Gateway.Event::upstream)
                        .toList());
    }
}
