package qa;

import static org.junit.jupiter.api.Assertions.*;

import static qa.Fixtures.*;

import org.openqa.selenium.Keys;

import java.io.IOException;

class WorkflowTest extends BrowserTestCase {
    @ProfileTest
    void mt25LanguageSwitchPreservesDraftAndLayout(String profile) throws IOException {
        var ui = view(profile);
        var owner = owner();
        String rid = owner.recipient();
        ui.login(owner);
        ui.noteForm(rid);
        for (int turn = 0; turn < 2; turn++) {
            ui.switchLang();
            ui.layout();
            assertEquals(MIXED, ui.prop("#note-freeText", "value"));
            assertEquals(rid, ui.prop("#note-recipientId", "value"));
            assertEquals(DATE, ui.prop("#note-date", "value"));
            assertEquals(
                    true,
                    ui.js(
                            """
return [...document.querySelectorAll('.note-form input,.note-form select,.note-form textarea,.note-form button')].every(e=>{
  const r=e.getBoundingClientRect();return r.width>0 && r.left>=-1 && r.right<=innerWidth+1});
"""));
        }
        assertEquals(MIXED, owner.get("/api/notes/" + ui.saveNote()).required("freeText").asText());
        assertEquals(1, ui.gate.matches("POST", "/api/notes").size());
    }

    @ProfileTest
    void mt26KeyboardLoginFormAndConfirmation(String profile) throws IOException {
        var ui = view(profile);
        var owner = owner();
        ui.visit(REC);
        var email = ui.tabTo("#auth-email");
        assertNotEquals("none", email.getCssValue("outline-style"));
        email.sendKeys(owner.email, Keys.TAB);
        var password = ui.el("#auth-password");
        assertEquals(password, ui.focus());
        password.sendKeys(owner.password);
        ui.tabTo(".auth-submit").sendKeys(Keys.ENTER);
        ui.tabTo("a[href='" + REC + "/new']").sendKeys(Keys.ENTER);
        ui.tabTo("#recipient-name").sendKeys("Keyboard fixture", Keys.TAB);
        var relation = ui.el("#recipient-relationship");
        assertEquals(relation, ui.focus());
        relation.sendKeys("Family");
        ui.tabTo(".recipient-form [type=submit]").sendKeys(Keys.ENTER);
        ui.el(".recipient-success");
        var trigger = ui.tabTo(".recipient-danger-outline");
        trigger.sendKeys(Keys.ENTER);
        var cancel = ui.el("dialog .button--secondary");
        var ok = ui.el("dialog .recipient-danger");
        ui.expect(() -> ui.focus().equals(cancel), "dialog initially focuses Cancel");
        ui.key(Keys.TAB);
        assertEquals(ok, ui.focus());
        assertNotEquals("none", ok.getCssValue("outline-style"));
        ui.key(Keys.TAB);
        assertEquals(cancel, ui.focus());
        ui.key(Keys.ESCAPE);
        ui.absent("dialog");
        assertEquals(trigger, ui.focus());
        assertTrue(owner.get("/api/recipients").get(0).required("active").asBoolean());
    }

    @ProfileTest
    void mt27CaregiverJourney(String profile) throws IOException {
        var ui = view(profile);
        var owner = owner();
        ui.login(owner);
        ui.click("nav a[href='/app/recipients']");
        String rid = ui.createRecipient("Journey / رحلة");
        ui.click("nav a[href='/app']");
        ui.click("a[href='/app/notes/new']");
        ui.select("#note-recipientId", rid);
        ui.date("#note-date", DATE);
        ui.fill("#note-freeText", MIXED);
        ui.select("#note-fallReported", "true");
        String nid = ui.saveNote();
        String correction = "Linked correction / تصحيح";
        ui.addendum(correction);
        assertEquals(MIXED, ui.prop(ORIGINAL, "textContent"));
        ui.click("nav a[href='/app/notes']");
        ui.select("#history-recipient", rid);
        ui.date("#history-from", DATE);
        ui.date("#history-to", DATE);
        ui.click(".history-filters [type=submit]");
        ui.click("#history-toggle-" + nid);
        assertEquals(
                correction, ui.prop(".history-correction .note-field--wide dd", "textContent"));
        ui.click("nav a[href='/app/notes/summary']");
        ui.select("#summary-recipient", rid);
        ui.date("#summary-end", DATE);
        ui.summary(7);
        assertEquals(MIXED.lines().findFirst().orElseThrow().strip(), ui.text("blockquote"));
        assertTrue(ui.prop(".summary-evidence a", "href").endsWith(NOTES + "/" + nid));
        assertTrue(ui.text(".summary-safety").contains("HIGH"));
        ui.click("nav a[href='/app/notes/plans']");
        ui.select("#plans-recipient", rid);
        ui.date("#plan-generation-end", DATE);
        ui.click(".plan-generation [type=submit]");
        ui.el(SUGGESTED + " .plan-card");
        ui.decidePlan(true);
        ui.driver.navigate().refresh();
        assertEquals(ui.localized("Accepted", "مقبول"), ui.text(ACTIVE + " .plan-status"));
        ui.click("nav a[href='/app/recipients']");
        ui.click(".recipient-card a[href='" + REC + "/" + rid + "']");
        ui.click(".recipient-danger-outline");
        ui.click("dialog .recipient-danger");
        ui.el(".recipient-status--inactive");
        var saved = owner.get("/api/notes/" + nid);
        assertEquals(MIXED, saved.required("freeText").asText());
        var addenda = saved.required("addenda");
        assertEquals(1, addenda.size());
        assertEquals(correction, addenda.get(0).required("freeText").asText());
        var history = owner.plans(rid);
        assertEquals(1, history.size());
        assertEquals("ACCEPTED", history.get(0).required("status").asText());
        ui.click(".auth-logout");
        ui.el("#auth-email");
        ui.visit(PLANS);
        ui.el("#auth-email");
        ui.expectPath("/login");
        ui.layout();
    }
}
