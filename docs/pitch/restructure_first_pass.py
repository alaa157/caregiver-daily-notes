
from pathlib import Path
import subprocess
import tempfile
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
import re
from io import BytesIO

ROOT = Path(__file__).resolve().parents[2]
ORIGINAL_COMMIT = "644f3059f61acd081fb3f93e016e500b0f077d3a"
DECK = ROOT / "docs/pitch/rafeek-pitch-deck.pptx"

PINE = "285B45"
DARK = "1D4635"
CLAY = "C77F68"
INK = "213B32"
MUTED = "59695F"
BORDER = "DDE4D8"
BG = "FAFAF6"
PALE = "EEF2E8"
WHITE = "FFFFFF"
FONT = "DM Sans"


def rgb(value):
    return RGBColor.from_string(value)


def set_text(shape, value, size=None, color=None, bold=None):
    tf = shape.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.margin_left = Pt(0)
    tf.margin_right = Pt(0)
    tf.margin_top = Pt(0)
    tf.margin_bottom = Pt(0)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT
    p.space_before = Pt(0)
    p.space_after = Pt(0)
    run = p.add_run()
    run.text = value
    run.font.name = FONT
    if size is not None:
        run.font.size = Pt(size)
    if color is not None:
        run.font.color.rgb = rgb(color)
    if bold is not None:
        run.font.bold = bold


def add_rect(slide, x, y, w, h, fill=WHITE, outline=BORDER):
    sh = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(x), Inches(y), Inches(w), Inches(h)
    )
    sh.fill.solid()
    sh.fill.fore_color.rgb = rgb(fill)
    sh.line.color.rgb = rgb(outline)
    sh.line.width = Pt(0.8)
    try:
        sh.adjustments[0] = 0.10
    except Exception:
        pass
    return sh


def add_text(slide, value, x, y, w, h, size, color=INK, bold=False,
             align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.MIDDLE):
    sh = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = sh.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.margin_left = Pt(0)
    tf.margin_right = Pt(0)
    tf.margin_top = Pt(0)
    tf.margin_bottom = Pt(0)
    tf.vertical_anchor = valign
    p = tf.paragraphs[0]
    p.alignment = align
    p.space_before = Pt(0)
    p.space_after = Pt(0)
    p.line_spacing = 1.0
    r = p.add_run()
    r.text = value
    r.font.name = FONT
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = rgb(color)
    return sh


def remove_content(slide, top_min=2.0, top_max=6.8):
    for shape in list(slide.shapes)[::-1]:
        y = shape.top / 914400
        if top_min <= y < top_max:
            slide.shapes._spTree.remove(shape._element)


def card(slide, x, y, w, h, num, heading, body, heading_size=13.2, body_size=9.3):
    add_rect(slide, x, y, w, h, WHITE, BORDER)
    add_text(slide, num, x + .18, y + .12, .42, .20, 8.8, CLAY, True)
    add_text(slide, heading, x + .18, y + .38, w - .36, .30, heading_size, PINE, True,
             valign=MSO_ANCHOR.TOP)
    add_text(slide, body, x + .18, y + .77, w - .36, h - .88, body_size, MUTED,
             False, valign=MSO_ANCHOR.TOP)


def edit_solution_and_capabilities(slide):
    # Keep the original slide's branded kicker, typography, page footer and logo.
    set_text(slide.shapes[1], "SOLUTION & CAPABILITIES", 11, PINE, True)
    set_text(slide.shapes[2], "One structured record — from capture to handover.", 26, INK, True)
    set_text(slide.shapes[3],
             "Rafeek brings daily observations, medication status and history into one reviewable record.",
             13, MUTED, False)
    remove_content(slide)

    # Four-stage workflow from the original solution slide.
    workflow = [
        ("01", "RECORD", "Capture daily observations and the caregiver's own words."),
        ("02", "PRESERVE", "Keep the original note; append traceable corrections."),
        ("03", "RETRIEVE", "Search a recipient's history by date and record type."),
        ("04", "HAND OVER", "Share a clearer bilingual record of what changed."),
    ]
    xs = [.70, 3.75, 6.82, 9.89]
    for (n, title, body), x in zip(workflow, xs):
        add_rect(slide, x, 2.48, 2.75, 1.52, WHITE, BORDER)
        add_text(slide, n, x + .20, 2.63, .48, .20, 9.2, CLAY, True)
        add_text(slide, title, x + .20, 2.96, 2.30, .28, 14.2, PINE, True)
        add_text(slide, body, x + .20, 3.34, 2.30, .50, 9.2, MUTED, False,
                 valign=MSO_ANCHOR.TOP)
    for x in [3.48, 6.55, 9.62]:
        add_text(slide, "›", x, 3.00, .23, .34, 23, CLAY, True, PP_ALIGN.CENTER)

    # Group the six capabilities from the old feature slide into three concise cards.
    features = [
        ("01", "DAILY RECORD", "Mood, appetite, sleep, mobility, pain, falls, medication status and free text."),
        ("02", "BILINGUAL CARE", "Arabic and English in one record, with RTL / LTR layouts and mixed-language text."),
        ("03", "HISTORY & SAFETY", "Searchable recipient history, per-dose medication events and deterministic review cues."),
    ]
    feature_xs = [.70, 4.80, 8.90]
    for (n, title, body), x in zip(features, feature_xs):
        card(slide, x, 4.35, 3.78, 1.48, n, title, body, 11.6, 8.6)

    add_rect(slide, .70, 6.03, 11.98, .42, PALE, PALE)
    add_text(slide,
             "CARE-SUPPORT DOCUMENTATION  ·  Not a diagnostic system or medical advice.  ·  Synthetic data only.",
             .92, 6.12, 11.52, .20, 8.3, PINE, True, PP_ALIGN.CENTER)


def edit_technology_and_architecture(slide):
    # Reuse original architecture-slide header/footer and visual language.
    set_text(slide.shapes[1], "TECH STACK & APPLICATION ARCHITECTURE", 9.5, PINE, True)
    set_text(slide.shapes[2], "One connected path. One standalone client.", 25, INK, True)
    set_text(slide.shapes[3],
             "Java powers the connected backend; Android keeps its own local-first storage.",
             11.2, MUTED, False)
    remove_content(slide)

    # Connected web application panel, left.
    add_rect(slide, .72, 2.12, 7.72, 3.58, PALE, BORDER)
    add_text(slide, "CONNECTED WEB APPLICATION", .98, 2.36, 4.2, .22, 9, PINE, True)

    # Web client.
    add_rect(slide, .98, 3.04, 1.78, 1.22, WHITE, BORDER)
    add_text(slide, "WEB CLIENT", 1.10, 3.21, 1.54, .22, 8.1, CLAY, True, PP_ALIGN.CENTER)
    add_text(slide, "React 18 · TypeScript", 1.10, 3.57, 1.54, .30, 8.8, INK, True, PP_ALIGN.CENTER)

    # REST API.
    add_rect(slide, 3.42, 3.04, 1.78, 1.22, WHITE, BORDER)
    add_text(slide, "REST API", 3.54, 3.21, 1.54, .22, 8.1, CLAY, True, PP_ALIGN.CENTER)
    add_text(slide, "HTTPS · JWT", 3.54, 3.57, 1.54, .30, 9.0, INK, True, PP_ALIGN.CENTER)

    # Backend card includes the important stack facts from the original technology slide.
    add_rect(slide, 5.86, 3.04, 2.32, 1.22, WHITE, BORDER)
    add_text(slide, "JAVA BACKEND", 5.98, 3.16, 2.08, .20, 8.1, CLAY, True, PP_ALIGN.CENTER)
    add_text(slide, "Java 21 · Spring Boot 3.3.4",
             5.98, 3.53, 2.08, .34, 8.0, INK, True, PP_ALIGN.CENTER)

    add_text(slide, "→", 2.82, 3.43, .48, .38, 22, CLAY, True, PP_ALIGN.CENTER)
    add_text(slide, "→", 5.27, 3.43, .48, .38, 22, CLAY, True, PP_ALIGN.CENTER)
    add_text(slide, "↓", 6.70, 4.28, .40, .36, 18, CLAY, True, PP_ALIGN.CENTER)

    # Database under backend.
    add_rect(slide, 5.86, 4.73, 2.32, .65, DARK, DARK)
    add_text(slide, "POSTGRESQL", 6.00, 4.81, 2.04, .22, 10.0, WHITE, True, PP_ALIGN.CENTER)
    add_text(slide, "Flyway migrations", 6.00, 5.07, 2.04, .16, 7.5, "DCE5D6", False, PP_ALIGN.CENTER)

    # Supporting security and persistence facts in the lower-left of the connected panel.
    add_text(slide, "SPRING SECURITY · JWT", 1.00, 4.63, 3.95, .20, 8.0, PINE, True)
    add_text(slide, "SPRING DATA JPA · HIBERNATE", 1.00, 4.94, 4.55, .20, 8.0, MUTED, True)

    # Standalone Android panel, right.
    add_rect(slide, 8.78, 2.12, 3.86, 3.58, WHITE, BORDER)
    add_text(slide, "STANDALONE ANDROID", 9.08, 2.40, 3.24, .22, 9, CLAY, True, PP_ALIGN.CENTER)
    add_text(slide, "Kotlin · Jetpack Compose", 9.10, 3.27, 3.10, .36, 13.2, INK, True, PP_ALIGN.CENTER)
    add_text(slide, "Room · local-first storage", 9.12, 4.12, 3.08, .33, 11, MUTED, False, PP_ALIGN.CENTER)
    add_text(slide, "Independent from the connected web backend.",
             9.12, 4.72, 3.08, .52, 9.2, MUTED, False, PP_ALIGN.CENTER)

    # Build and test strip, without the old JaCoCo metric.
    add_rect(slide, .68, 6.04, 11.99, .42, WHITE, BORDER)
    add_text(slide, "BUILD & TEST", .90, 6.14, 1.05, .17, 8.0, PINE, True)
    add_text(slide, "Maven  ·  JUnit 5", 2.00, 6.10, 3.20, .23, 9.8, INK, True)
    add_text(slide, "Web → REST → Spring Boot → PostgreSQL",
             7.22, 6.10, 5.12, .23, 9.2, MUTED, False, PP_ALIGN.RIGHT)


def delete_slide(prs, index):
    slide_id = prs.slides._sldIdLst[index]
    r_id = slide_id.rId
    prs.part.drop_rel(r_id)
    prs.slides._sldIdLst.remove(slide_id)



def remove_old_aggregate_count(prs):
    old = "Historic issue: HTTP 500 when correcting a note with a Not recorded observation. Fixed with canonical defaults for null observation states; verified by 18/18 focused controller tests and the 700/700 backend suite."
    new = "Historic issue: HTTP 500 when correcting a note with a Not recorded observation. Fixed with canonical defaults for null observation states; verified by 18/18 focused controller tests."
    for slide in prs.slides:
        for shape in slide.shapes:
            if shape.has_text_frame and old in shape.text:
                runs = [run for paragraph in shape.text_frame.paragraphs for run in paragraph.runs]
                if runs:
                    runs[0].text = new
                    for run in runs[1:]:
                        run.text = ""

def renumber(prs):
    total = len(prs.slides)
    for idx, slide in enumerate(prs.slides, 1):
        for shape in slide.shapes:
            if not shape.has_text_frame:
                continue
            value = shape.text.strip()
            if re.fullmatch(r"\d{2}\s*/\s*\d{2}", value):
                runs = [run for paragraph in shape.text_frame.paragraphs for run in paragraph.runs]
                if runs:
                    runs[0].text = f"{idx:02d} / {total:02d}"
                    for run in runs[1:]:
                        run.text = ""



def edit_design_workflow(slide, diagram_blob):
    # Merge the old class diagram into the existing daily-note design walkthrough.
    set_text(slide.shapes[1], "OOP DESIGN & DAILY-NOTE WORKFLOW", 9.4, PINE, True)
    set_text(slide.shapes[2], "OOP responsibilities protect one daily note.", 25, INK, True)
    set_text(slide.shapes[3],
             "Follow the request from controller to persistence, audit and traceable history.",
             11.5, MUTED, False)
    remove_content(slide)

    steps = [
        ("01", "WEB REQUEST", "React sends the caregiver's note through the REST API."),
        ("02", "IDENTITY", "Authentication establishes the signed-in caregiver."),
        ("03", "VALIDATION & OWNERSHIP", "The request and recipient relationship are checked."),
        ("04", "SAVE & AUDIT", "The note and its audit event are committed together."),
        ("05", "SAFE RETRY", "A matching retry returns the saved result, not a duplicate."),
        ("06", "TRACEABLE CORRECTION", "A later correction is separate; the original remains intact."),
    ]
    for i, (num, heading, body) in enumerate(steps):
        y = 2.10 + i * 0.72
        add_rect(slide, .72, y, 4.20, .63, WHITE, BORDER)
        add_text(slide, num, .90, y + .10, .36, .18, 8.2, CLAY, True)
        add_text(slide, heading, 1.36, y + .08, 3.35, .19, 9.0, PINE, True)
        add_text(slide, body, 1.36, y + .31, 3.36, .22, 7.6, MUTED, False,
                 valign=MSO_ANCHOR.TOP)

    # Reuse the original diagram artwork as a legible inset, without rebuilding it.
    add_rect(slide, 5.12, 2.08, 7.50, 4.58, PALE, BORDER)
    slide.shapes.add_picture(BytesIO(diagram_blob), Inches(5.25), Inches(2.18),
                             width=Inches(7.22))
    add_rect(slide, 5.25, 6.30, 7.22, .30, WHITE, BORDER)
    oop_labels = [
        ("ENCAPSULATION · protects data", 5.36, 2.22),
        ("INHERITANCE · reuses shared fields", 7.65, 2.35),
        ("ABSTRACTION · hides DB details", 10.08, 2.28),
    ]
    for label, x, width in oop_labels:
        add_text(slide, label, x, 6.345, width, .18, 6.8, PINE, True,
                 PP_ALIGN.CENTER)
    for footer in slide.shapes:
        if footer.has_text_frame and footer.text.strip() == "SYSTEM WORKFLOW":
            set_text(footer, "OOP & WORKFLOW", 8.5, MUTED, True)



def reorder_slides(prs, order):
    slide_ids = list(prs.slides._sldIdLst)
    if sorted(order) != list(range(len(slide_ids))):
        raise ValueError("Slide order must include every current slide exactly once")
    reordered = [slide_ids[i] for i in order]
    for node in slide_ids:
        prs.slides._sldIdLst.remove(node)
    for node in reordered:
        prs.slides._sldIdLst.append(node)


def update_demo_cues(prs):
    # Slides 9-12 after the new order: JUnit logic, JUnit integration, Postman, Selenium.
    cues = {
        8: ("Narrator: Mohamed Hemdan  ·  Driver: Alaa Shehata",
            "Alaa runs the prepared JUnit scenario and shows the execution summary and result."),
        9: ("Narrator: Ebrahim Ahmed  ·  Driver: Alaa Shehata",
            "Alaa runs the prepared integration scenario and shows the execution summary and result."),
        10: ("Narrator / driver: Alaa Shehata",
             "Alaa runs Register caregiver A → Create recipient → reject blank name."),
        11: ("Narrator: Mahmoud Hewidy  ·  Driver: Alaa Shehata",
             "Alaa runs the selected Java Selenium scenario and shares the browser and JUnit/Surefire result."),
    }
    for slide_index, (role_line, driver_line) in cues.items():
        slide = prs.slides[slide_index]
        set_text(slide.shapes[9], role_line, 9.2, "EAF0E9", False)
        set_text(slide.shapes[5], driver_line, 10.0, "EAF0E9", False)



def add_code_text(slide, code, x, y, w, h, font_size):
    shape = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = shape.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.margin_left = Pt(0)
    tf.margin_right = Pt(0)
    tf.margin_top = Pt(0)
    tf.margin_bottom = Pt(0)
    tf.vertical_anchor = MSO_ANCHOR.TOP
    for index, line in enumerate(code.splitlines()):
        paragraph = tf.paragraphs[0] if index == 0 else tf.add_paragraph()
        paragraph.space_before = Pt(0)
        paragraph.space_after = Pt(0)
        paragraph.alignment = PP_ALIGN.LEFT
        paragraph.line_spacing = Pt(font_size * 1.06)
        run = paragraph.add_run()
        run.text = line
        run.font.name = "Consolas"
        run.font.size = Pt(font_size)
        run.font.color.rgb = rgb(INK)
    return shape


def edit_junit_demo_slide(slide, file_label, code, code_size, takeaway, role_line):
    # Replace the generic handoff / audience cards with one representative
    # real test unit from the corresponding backend test class.
    for shape in list(slide.shapes)[::-1]:
        y = shape.top / 914400
        if 2.80 <= y < 6.85:
            slide.shapes._spTree.remove(shape._element)

    add_rect(slide, .82, 2.82, 11.70, 3.34, "F4F6F1", BORDER)
    add_text(slide, file_label, 1.06, 2.96, 11.20, .18, 8.3, PINE, True)
    add_code_text(slide, code, 1.06, 3.22, 11.20, 2.79, code_size)

    add_text(slide, takeaway, .92, 6.20, 11.55, .20, 9.0, "EAF0E9", True)
    add_text(slide, role_line, .92, 6.49, 11.55, .20, 9.0, "EAF0E9", False)


def edit_junit_demo_slides(prs):
    logic_code = """@Test
void highPainBelowAtAndAboveThresholdPreservesSeverityAndBanner() {
    for (int pain : List.of(6, 7, 8)) {
        var evaluation = evaluator.evaluate(
            List.of(note("r1", END, false, pain, null, false, null)), END, 7);
        boolean expected = pain >= 7;
        assertThat(hasRule(evaluation, SafetyRuleId.HIGH_PAIN))
            .isEqualTo(expected);
        assertThat(evaluation.needsDoctorBanner()).isEqualTo(expected);
        if (expected) {
            var signal = evaluation.signals().stream()
                .filter(value -> value.ruleId() == SafetyRuleId.HIGH_PAIN)
                .findFirst().orElseThrow();
            assertThat(signal.severity()).isEqualTo(Severity.HIGH);
        }
    }
}"""
    integration_code = """@Test
void saveAndFindRoundtrip() {
    Caregiver saved = repository.saveAndFlush(
        caregiver("  Fatma@Example.COM "));
    entityManager.clear();

    assertThat(saved.getId()).isNotNull();
    assertThat(saved.getCreatedAt()).isNotNull();
    var found = repository.findByEmail("fatma@example.com");
    assertThat(found).isPresent();
    assertThat(found.get().getId()).isEqualTo(saved.getId());
}"""


    edit_junit_demo_slide(
        prs.slides[8],
        "KEY TEST UNIT  ·  SafetySignalEvaluatorTest.java",
        logic_code,
        10.0,
        "BOUNDARY CHECK  ·  Pain 6 → no HIGH signal  ·  Pain 7 / 8 → HIGH signal + banner",
        "Narrator: Mohamed Hemdan  ·  Driver: Alaa Shehata",
    )
    edit_junit_demo_slide(
        prs.slides[9],
        "KEY TEST UNIT  ·  CaregiverRepositoryTest.java  ·  saveAndFindRoundtrip()",
        integration_code,
        11.2,
        "SAVE → CLEAR → FIND  ·  Confirm the same caregiver record comes back",
        "Narrator: Ebrahim Ahmed  ·  Driver: Alaa Shehata",
    )
    set_text(prs.slides[9].shapes[2],
             "Save a caregiver record, reload it, and find it by normalized email.",
             11.5, "DCE5D6", False)



def edit_selenium_demo_slide(prs):
    """Present the two verified Java Selenium signup outcomes."""
    slide = prs.slides[11]
    set_text(slide.shapes[0], "LIVE DEMO 04 · JAVA BROWSER TEST", 8.8, CLAY, True)
    set_text(slide.shapes[1], "Selenium: signup + duplicate protection", 23.0, WHITE, True)
    remove_content(slide, top_min=2.0, top_max=6.8)
    add_text(
        slide,
        "TC-AUTH-003 + TC-AUTH-004 · Verify account creation and reject reused email addresses.",
        .82, 2.05, 11.60, .22, 10.5, "DCE5D6", False,
    )

    # Left: both Java Selenium journeys and the deterministic demo command.
    add_rect(slide, .82, 2.42, 5.92, 4.08, "274F3C", "547564")
    add_text(slide, "JAVA SELENIUM  ·  TWO LIVE CASES", 1.10, 2.68, 5.28, .20,
             8.6, CLAY, True)
    add_text(slide, "Create once. Reject duplicates.", 1.10, 3.02,
             5.30, .40, 14.5, WHITE, True)

    steps = [
        ("01", "Create a synthetic account; verify HTTP 201 + workspace."),
        ("02", "Return to signup in a clean browser session."),
        ("03", "Reuse the email; verify HTTP 422 / DUPLICATE_EMAIL."),
    ]
    for index, (number, description) in enumerate(steps):
        y = 3.62 + index * .58
        add_rect(slide, 1.10, y, .42, .34, "425E4E", "547564")
        add_text(slide, number, 1.10, y + .02, .42, .25, 8.0,
                 CLAY, True, PP_ALIGN.CENTER)
        add_text(slide, description, 1.70, y + .01, 4.70, .29,
                 8.0, "EAF0E9", False)

    add_rect(slide, 1.10, 5.48, 5.34, .43, "425E4E", "425E4E")
    add_text(slide, "PASS  ·  201 created  ·  422 rejected  ·  No duplicate session",
             1.18, 5.58, 5.18, .20, 7.1, WHITE, True)
    add_text(slide, "RUN FROM docs/testing/selenium  ·  JAVA 21 + MAVEN",
             1.10, 6.02, 5.35, .16, 6.7, CLAY, True)
    add_text(
        slide,
        "./Run-Signup-Success-Demo.sh",
        1.10, 6.22, 5.36, .17, 7.0, "FFFFFF", False,
    )

    # Right: actual duplicate-email validation shown by the browser.
    screenshot = ROOT / "artifacts/caregiver-signup-duplicate-java-selenium-slide.png"
    if not screenshot.is_file():
        raise FileNotFoundError(f"Missing duplicate-email evidence screenshot: {screenshot}")
    add_rect(slide, 6.98, 2.42, 5.60, 4.20, "F4F6F1", "547564")
    slide.shapes.add_picture(
        str(screenshot),
        Inches(7.06), Inches(2.50),
        width=Inches(5.44), height=Inches(4.08),
    )
    add_text(slide, "HTTP 422  ·  DUPLICATE_EMAIL  ·  User sees clear sign-in guidance",
             7.04, 6.64, 5.50, .15, 6.7, "DCE5D6", False,
             PP_ALIGN.CENTER)

    add_text(slide, "Narrator: Mahmoud Hewidy  ·  Driver: Alaa Shehata",
             .86, 6.67, 5.75, .17, 8.3, "EAF0E9", False)

def build():
    with tempfile.NamedTemporaryFile(suffix=".pptx") as original:
        subprocess.run([
            "git", "show",
            f"{ORIGINAL_COMMIT}:docs/pitch/rafeek-pitch-deck.pptx"
        ], cwd=ROOT, stdout=original, check=True)
        original.flush()
        prs = Presentation(original.name)
    assert len(prs.slides) == 20, f"Expected original 20-slide deck, got {len(prs.slides)}"

    # Capture the original class diagram before its standalone slide is removed.
    diagram_shape = prs.slides[8].shapes[4]
    diagram_blob = prs.slides[8].part.related_part(diagram_shape._element.blipFill.blip.rEmbed).blob

    edit_solution_and_capabilities(prs.slides[3])
    edit_technology_and_architecture(prs.slides[6])
    edit_design_workflow(prs.slides[9], diagram_blob)

    # Carry the one useful database-overview point onto the ERD slide.
    erd = prs.slides[11]
    # Remove the unwanted database explanatory note from the ERD sidebar.
    db_note = erd.shapes[15]
    db_note._element.getparent().remove(db_note._element)

    # Remove superseded slides: old feature / tech slides, class diagram,
    # database overview, and the old aggregate quality-results slide.
    for index in [12, 10, 8, 5, 4]:
        delete_slide(prs, index)

    # Keep the OOP and ERD material together, then put testing immediately before demos.
    reorder_slides(prs, [0, 1, 2, 3, 4, 6, 7, 5] + list(range(8, 15)))
    update_demo_cues(prs)
    edit_junit_demo_slides(prs)
    edit_selenium_demo_slide(prs)

    remove_old_aggregate_count(prs)
    renumber(prs)
    assert len(prs.slides) == 15
    prs.save(DECK)
    print(f"Saved {DECK} with {len(prs.slides)} slides")


if __name__ == "__main__":
    build()
