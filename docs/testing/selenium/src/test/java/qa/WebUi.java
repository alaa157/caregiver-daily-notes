package qa;

import static org.junit.jupiter.api.Assertions.*;

import static qa.Fixtures.*;

import org.openqa.selenium.*;
import org.openqa.selenium.chrome.ChromeDriver;
import org.openqa.selenium.interactions.Actions;
import org.openqa.selenium.support.ui.*;

import java.net.URI;
import java.time.Duration;
import java.util.List;
import java.util.Map;
import java.util.function.BooleanSupplier;

final class WebUi {
    final ChromeDriver driver;
    final Gateway gate;
    final WebDriverWait wait;
    final int width;
    String lang;

    WebUi(ChromeDriver driver, Gateway gate, String profile) {
        this.driver = driver;
        this.gate = gate;
        String[] parts = profile.split("-");
        lang = parts[0];
        width = Integer.parseInt(parts[1]);
        wait = new WebDriverWait(driver, Duration.ofSeconds(10));
        wait.pollingEvery(Duration.ofMillis(90)).ignoring(StaleElementReferenceException.class);
        driver.executeCdpCommand(
                "Emulation.setDeviceMetricsOverride",
                Map.of("width", width, "height", 840, "deviceScaleFactor", 1, "mobile", false));
        driver.manage().window().setSize(new Dimension(width, 840));
        visit("/qa-blank");
        js(
                "sessionStorage.clear();localStorage.clear();localStorage.setItem('caregiver-language',arguments[0])",
                lang);
        assertEquals((long) width, js("return innerWidth"));
    }

    Object js(String script, Object... args) {
        return driver.executeScript(script, args);
    }

    void visit(String path) {
        driver.get(gate.origin + path);
    }

    String path() {
        return URI.create(driver.getCurrentUrl()).getPath();
    }

    String id() {
        String p = path();
        return p.substring(p.lastIndexOf('/') + 1);
    }

    WebElement el(String css) {
        return wait.until(ExpectedConditions.visibilityOfElementLocated(By.cssSelector(css)));
    }

    List<WebElement> all(String css) {
        return driver.findElements(By.cssSelector(css));
    }

    String text(String css) {
        return el(css).getText();
    }

    String prop(String css, String property) {
        return el(css).getDomProperty(property);
    }

    String localized(String english, String arabic) {
        return lang.equals("ar") ? arabic : english;
    }

    void expect(BooleanSupplier test, String description) {
        wait.withMessage(description).until(d -> test.getAsBoolean());
    }

    void absent(String css) {
        expect(() -> all(css).isEmpty(), "removed " + css);
    }

    void expectPath(String path) {
        expect(() -> path().equals(path), "route " + path);
    }

    WebElement pointer(String css) {
        return wait.until(
                d -> {
                    WebElement e = d.findElement(By.cssSelector(css));
                    if (!e.isDisplayed() || !e.isEnabled()) return null;
                    boolean hit =
                            Boolean.TRUE.equals(
                                    js(
                                            """
const e=arguments[0];
e.scrollIntoView({block:'center',inline:'nearest',behavior:'instant'});
const r=e.getClientRects()[0]; if(!r) return false;
const x=(Math.max(0,r.left)+Math.min(innerWidth,r.right))/2;
const y=(Math.max(0,r.top)+Math.min(innerHeight,r.bottom))/2;
return e.contains(document.elementFromPoint(Math.floor(x),Math.floor(y)));
""",
                                            e));
                    return hit ? e : null;
                });
    }

    void click(String css) {
        pointer(css).click();
    }

    void fill(String css, String value) {
        var e = el(css);
        e.clear();
        if (!value.isEmpty()) e.sendKeys(value);
    }

    void date(String css, String day) {
        var e = el(css);
        js(
                """
const e=arguments[0];
Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(e,arguments[1]);
e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}));
""",
                e,
                day);
        assertEquals(day, e.getDomProperty("value"));
    }

    void select(String css, String value) {
        expect(
                () ->
                        new Select(el(css))
                                .getOptions().stream()
                                        .anyMatch(o -> value.equals(o.getDomProperty("value"))),
                "option " + css);
        new Select(el(css)).selectByValue(value);
    }

    void credentials(String email, String password) {
        fill("#auth-email", email);
        fill("#auth-password", password);
        click(".auth-form [type=submit]");
    }

    void login(Backend.Account account) {
        login(account, "/app");
    }

    void login(Backend.Account account, String target) {
        visit(target);
        credentials(account.email, account.password);
        el(".auth-logout");
        expectPath(URI.create(target).getPath());
    }

    String createRecipient(String name) {
        click("a[href='" + REC + "/new']");
        fill("#recipient-name", name);
        fill("#recipient-relationship", "Family");
        click(".recipient-form [type=submit]");
        el(".recipient-success");
        return id();
    }

    void noteForm(String rid) {
        visit(NOTES + "/new");
        select("#note-recipientId", rid);
        date("#note-date", DATE);
        fill("#note-freeText", MIXED);
    }

    String saveNote() {
        click(".note-form [type=submit]");
        el(ORIGINAL);
        return id();
    }

    void addendum(String value) {
        click("a[href$='/addenda/new']");
        click(".note-form .note-field--wide [type=checkbox]");
        fill("#note-freeText", value);
        click(".note-form [type=submit]");
        el(".note-addenda article .note-field--wide dd");
    }

    void onSummary(String rid) {
        visit(SUMMARY);
        select("#summary-recipient", rid);
        date("#summary-end", DATE);
    }

    void summary(int days) {
        click("input[name='summary-period'][value='" + days + "']");
        int before = gate.matches("POST", "/api/summaries").size();
        click(".summary-controls [type=submit]");
        expect(() -> gate.matches("POST", "/api/summaries").size() > before, "summary request");
        expect(() -> el(".summary-controls [type=submit]").isEnabled(), "summary response");
        el(".summary-result");
    }

    void generatePlan(String rid) {
        visit(PLANS + "?recipientId=" + rid);
        date("#plan-generation-end", DATE);
        click(".plan-generation [type=submit]");
        el(SUGGESTED + " .plan-card");
    }

    void decidePlan(boolean accept) {
        click(
                SUGGESTED
                        + " li > .note-actions button:"
                        + (accept ? "first-child" : "nth-child(2)"));
        click(".plan-confirmation .button--primary");
        absent(SUGGESTED + " .plan-card");
    }

    void layout() {
        List<?> actual =
                (List<?>)
                        js(
                                "return"
                                    + " [innerWidth,document.documentElement.scrollWidth,document.documentElement.lang,document.documentElement.dir]");
        assertEquals((long) width, actual.get(0));
        assertTrue(((Number) actual.get(1)).intValue() <= width);
        assertEquals(lang, actual.get(2));
        assertEquals(localized("ltr", "rtl"), actual.get(3));
    }

    void switchLang() {
        click(".language-toggle");
        lang = localized("ar", "en");
        expect(() -> lang.equals(el("html").getDomAttribute("lang")), "language switch");
    }

    void key(Keys key) {
        new Actions(driver).sendKeys(key).perform();
    }

    WebElement focus() {
        return driver.switchTo().activeElement();
    }

    WebElement tabTo(String css) {
        var goal = el(css);
        for (int i = 0; i < 36; i++) {
            if (focus().equals(goal)) return goal;
            key(Keys.TAB);
        }
        throw new AssertionError("Keyboard focus did not reach " + css);
    }

    void demoStep(String english, String arabic) {
        if (!Boolean.getBoolean("qa.demo")) return;
        js(
                """
const panel=document.createElement('aside');panel.id='qa-demo-step';panel.dir=document.documentElement.dir;
panel.style.cssText='position:fixed;bottom:0;inset-inline:0;background:#14382f;color:white;padding:14px;z-index:2147483647;font:16px system-ui';
const label=document.createElement('span');label.textContent=arguments[0];
const next=document.createElement('button');next.textContent=arguments[1];next.style.marginInlineStart='1em';
next.onclick=()=>panel.remove();panel.append(label,next);document.body.append(panel);
""",
                localized(english, arabic),
                localized("Next", "التالي"));
        new WebDriverWait(driver, Duration.ofMinutes(5))
                .until(d -> d.findElements(By.id("qa-demo-step")).isEmpty());
    }
}
