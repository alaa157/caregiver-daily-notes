from pathlib import Path
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

ROOT = Path(__file__).resolve().parents[2]
PITCH = ROOT / "docs" / "pitch"
ASSETS = PITCH / "assets"
OUT = PITCH / "rafeek-pitch-deck.pptx"

# Rafeek "The Gather" brand palette
PINE = "285B45"
DARK = "1D4635"
CLAY = "C77F68"
CLAY_LIGHT = "E0A08C"
INK = "213B32"
BG = "FAFAF6"
MUTED = "59695F"
BORDER = "DDE4D8"
SOFT = "EEF2E8"
WHITE = "FFFFFF"
PALE = "F4F6F1"
FONT = "DM Sans"
W = 13.333
H = 7.5


def color(value):
    return RGBColor.from_string(value)


def set_bg(slide, value=BG):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color(value)


def rect(slide, x, y, w, h, fill=WHITE, line=BORDER, rounded=True, width=0.8):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE,
        Inches(x), Inches(y), Inches(w), Inches(h)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = color(fill)
    shape.line.color.rgb = color(line)
    shape.line.width = Pt(width)
    if rounded:
        try:
            shape.adjustments[0] = 0.12
        except Exception:
            pass
    return shape


def line(slide, x1, y1, x2, y2, stroke=BORDER, width=1):
    shape = slide.shapes.add_connector(
        MSO_CONNECTOR.STRAIGHT,
        Inches(x1), Inches(y1), Inches(x2), Inches(y2)
    )
    shape.line.color.rgb = color(stroke)
    shape.line.width = Pt(width)
    return shape


def text(slide, value, x, y, w, h, size=14, fill=INK, bold=False,
         align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.MIDDLE, font=FONT,
         margin=0, italic=False):
    shape = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = shape.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.margin_left = Pt(margin)
    tf.margin_right = Pt(margin)
    tf.margin_top = Pt(0)
    tf.margin_bottom = Pt(0)
    tf.vertical_anchor = valign

    rows = str(value).split("\n")
    for index, row in enumerate(rows):
        paragraph = tf.paragraphs[0] if index == 0 else tf.add_paragraph()
        paragraph.alignment = align
        paragraph.space_before = Pt(0)
        paragraph.space_after = Pt(1)
        paragraph.line_spacing = 1.0
        run = paragraph.add_run()
        run.text = row
        run.font.name = font
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.italic = italic
        run.font.color.rgb = color(fill)
    return shape


def image_fit(slide, path, x, y, w, h):
    path = Path(path)
    with Image.open(path) as image:
        ratio = image.width / image.height
    target = w / h
    if ratio > target:
        draw_w = w
        draw_h = w / ratio
        draw_x = x
        draw_y = y + (h - draw_h) / 2
    else:
        draw_h = h
        draw_w = h * ratio
        draw_x = x + (w - draw_w) / 2
        draw_y = y
    return slide.shapes.add_picture(
        str(path), Inches(draw_x), Inches(draw_y),
        width=Inches(draw_w), height=Inches(draw_h)
    )


def footer(slide, page, section, dark=False):
    stroke = "547564" if dark else BORDER
    label = "C3CFC5" if dark else MUTED
    number = WHITE if dark else INK
    line(slide, 0.66, 6.96, 12.67, 6.96, stroke, 0.8)
    logo = ASSETS / ("logo-white.png" if dark else "logo-horizontal-en.png")
    slide.shapes.add_picture(str(logo), Inches(0.68), Inches(7.04), width=Inches(1.28))
    text(slide, section.upper(), 9.18, 7.05, 2.55, 0.20, 8, label, True, PP_ALIGN.RIGHT)
    text(slide, f"{page:02d} / 12", 12.03, 7.05, 0.62, 0.20, 8.3, number, True, PP_ALIGN.RIGHT)


def header(slide, kicker, title, subtitle=None, speaker=None, duration=None):
    rect(slide, 0.67, 0.57, 0.25, 0.035, CLAY, CLAY, False)
    text(slide, kicker.upper(), 1.03, 0.46, 8.2, 0.24, 9.3, PINE, True)
    text(slide, title, 0.68, 0.87, 11.95, 0.58, 24.5, INK, True, valign=MSO_ANCHOR.TOP)
    if subtitle:
        text(slide, subtitle, 0.70, 1.51, 11.75, 0.32, 10.9, MUTED, valign=MSO_ANCHOR.TOP)
    if speaker and duration:
        rect(slide, 10.25, 0.43, 2.34, 0.34, SOFT, BORDER, True)
        text(slide, f"{speaker}  ·  {duration}", 10.35, 0.49, 2.14, 0.19, 8.5, PINE, True, PP_ALIGN.CENTER)


def pill(slide, label, x, y, w, fill=SOFT, fg=PINE, line_color=BORDER):
    rect(slide, x, y, w, 0.30, fill, line_color, True)
    text(slide, label, x + 0.09, y + 0.045, w - 0.18, 0.20, 8.2, fg, True, PP_ALIGN.CENTER)


def info_card(slide, x, y, w, h, number, title, body, fill=WHITE,
              accent=CLAY, title_size=13, body_size=9.8):
    rect(slide, x, y, w, h, fill, BORDER, True)
    text(slide, number, x + 0.19, y + 0.13, 0.48, 0.22, 9, accent, True)
    text(slide, title, x + 0.19, y + 0.43, w - 0.38, 0.33,
         title_size, INK, True, valign=MSO_ANCHOR.TOP)
    text(slide, body, x + 0.19, y + 0.84, w - 0.38, h - 0.96,
         body_size, MUTED, False, valign=MSO_ANCHOR.TOP)


def demo_base(slide, page, kicker, title, subtitle, speaker, duration, section):
    set_bg(slide, DARK)
    text(slide, kicker.upper(), 0.78, 0.60, 6.0, 0.24, 9.4, CLAY_LIGHT, True)
    text(slide, title, 0.78, 1.05, 11.75, 1.04, 29, WHITE, True, valign=MSO_ANCHOR.TOP)
    text(slide, subtitle, 0.82, 2.15, 11.55, 0.42, 13.2, "DCE5D6", valign=MSO_ANCHOR.TOP)
    text(slide, f"{speaker}  ·  {duration}  ·  Leave the deck for the live tool",
         0.83, 6.43, 11.6, 0.28, 9.6, "DCE5D6")
    footer(slide, page, section, dark=True)


def add_cover(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide, DARK)
    image_fit(slide, ASSETS / "logo-white.png", 0.78, 0.48, 1.92, 0.52)
    image_fit(slide, ASSETS / "depi-logo.png", 11.45, 0.38, 1.18, 0.95)
    text(slide, "DEPI SOFTWARE TESTING TRACK  ·  CAPSTONE 2026",
         0.82, 1.48, 8.9, 0.26, 9.4, CLAY_LIGHT, True)
    text(slide, "Testing the behaviours\nthat matter in care",
         0.80, 1.93, 9.75, 1.30, 32, WHITE, True, valign=MSO_ANCHOR.TOP)
    text(slide, "Rafeek — رفيق  ·  Bilingual daily-care documentation and continuity",
         0.84, 3.37, 10.6, 0.42, 15.3, "DCE5D6")
    pill(slide, "TEAM & TESTING RESPONSIBILITIES", 0.84, 4.22, 2.80,
         fill="274F3C", fg="F4F6F1", line_color="547564")

    people = [
        ("ALAA SHEHATA", "Test strategy\n& backend rules"),
        ("EBRAHIM AHMED", "JUnit integration\n& persistence"),
        ("MAHMOUD HEWIDY", "Selenium browser\n& RTL workflows"),
        ("MOHAMED HEMDAN", "JUnit logic\n& API / security"),
    ]
    for i, (name, role) in enumerate(people):
        x = 0.82 + i * 3.12
        rect(slide, x, 4.78, 2.86, 1.30, "274F3C", "547564", True)
        text(slide, f"0{i+1}", x + 0.18, 4.94, 0.35, 0.20, 9, CLAY_LIGHT, True)
        text(slide, name, x + 0.18, 5.25, 2.48, 0.24, 10.6, WHITE, True)
        text(slide, role, x + 0.18, 5.57, 2.48, 0.40, 9.3, "DCE5D6", valign=MSO_ANCHOR.TOP)
    footer(slide, 1, "Introduction", dark=True)
    return slide


def add_architecture(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide)
    header(slide, "System under test", "One connected web path. One standalone Android app.",
           "The demonstrations focus on the API-backed web experience.")
    rect(slide, 0.72, 2.06, 8.92, 3.64, SOFT, SOFT, True)
    text(slide, "CONNECTED WEB APPLICATION", 0.98, 2.30, 4.2, 0.22, 8.9, PINE, True)
    blocks = [
        (0.98, "WEB CLIENT", "React 18\nTypeScript"),
        (3.12, "REST API", "HTTP\nJWT"),
        (5.26, "JAVA BACKEND", "Spring Boot\nvalidation + ownership"),
        (7.40, "DATABASE", "PostgreSQL\npersistent records"),
    ]
    for x, label, desc in blocks:
        rect(slide, x, 3.18, 1.82, 1.42, WHITE, BORDER, True)
        text(slide, label, x + 0.12, 3.40, 1.58, 0.22, 8.2, CLAY, True, PP_ALIGN.CENTER)
        text(slide, desc, x + 0.12, 3.81, 1.58, 0.55, 11.2, INK, True, PP_ALIGN.CENTER)
    for x in (2.83, 4.97, 7.11):
        text(slide, "→", x, 3.63, 0.25, 0.36, 20, CLAY, True, PP_ALIGN.CENTER)
    text(slide, "Requests are authenticated, validated and scoped to the caregiver.",
         1.00, 5.00, 8.34, 0.30, 10.1, PINE, True, PP_ALIGN.CENTER)

    rect(slide, 9.92, 2.06, 2.68, 3.64, WHITE, BORDER, True)
    text(slide, "STANDALONE ANDROID", 10.17, 2.35, 2.18, 0.22, 8.5, CLAY, True, PP_ALIGN.CENTER)
    text(slide, "Kotlin\nJetpack Compose", 10.18, 3.12, 2.16, 0.78, 17.2, INK, True, PP_ALIGN.CENTER)
    text(slide, "Room · local-first storage", 10.17, 4.18, 2.18, 0.30, 10, MUTED, False, PP_ALIGN.CENTER)
    line(slide, 10.24, 4.74, 12.28, 4.74, BORDER, 0.8)
    text(slide, "Independent from the connected web backend.",
         10.18, 4.93, 2.18, 0.52, 8.6, MUTED, False, PP_ALIGN.CENTER)
    text(slide, "Presentation path: React  →  REST  →  Spring Boot  →  PostgreSQL",
         0.84, 6.10, 11.70, 0.28, 10.7, PINE, True, PP_ALIGN.CENTER)
    footer(slide, 2, "System under test")
    return slide


def add_risks(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide)
    header(slide, "Risk analysis", "Four failures deserve the first test effort.",
           "Risk-based testing starts with the harm a failure could cause.",
           speaker="Mohamed", duration="1:10")
    risks = [
        ("01", "A safety cue is lost", "A deterministic red flag is missed, suppressed or invented.\nGuard: rule-focused JUnit tests."),
        ("02", "A caregiver sees another caregiver's records", "One caregiver can access another caregiver's recipient or note.\nGuard: ownership and JWT isolation tests."),
        ("03", "A retry creates a duplicate", "A repeated write creates a second note or event.\nGuard: idempotency replay and conflict contracts."),
        ("04", "The original record changes", "A correction replaces rather than preserves source content.\nGuard: append-only correction and addendum tests."),
    ]
    for i, (n, title, body) in enumerate(risks):
        col = i % 2
        row = i // 2
        x = 0.74 + col * 6.10
        y = 2.06 + row * 1.78
        info_card(slide, x, y, 5.72, 1.52, n, title, body,
                  fill=WHITE, title_size=13.3, body_size=9.6)
    pill(slide, "SOURCE: docs/testing/README.md  ·  §2 RISK FOCUS",
         0.78, 5.84, 4.28, fill=SOFT, fg=PINE)
    text(slide, "Use synthetic accounts and records throughout every demonstration.",
         6.30, 5.89, 6.05, 0.24, 9.4, MUTED, False, PP_ALIGN.RIGHT)
    footer(slide, 3, "Risk analysis")
    return slide


def add_strategy(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide)
    header(slide, "Test strategy", "Map each risk to a test level and a tool.",
           "The formal case on the right shows how a test is specified and evidenced.",
           speaker="Mohamed", duration="1:15")

    x0, y0 = 0.73, 2.02
    widths = [2.45, 1.58, 2.85]
    labels = ["RISK", "TEST LEVEL", "TOOL / PROOF"]
    xx = x0
    for label, width in zip(labels, widths):
        rect(slide, xx, y0, width, 0.43, DARK, DARK, True)
        text(slide, label, xx + 0.11, y0 + 0.10, width - 0.22, 0.22, 8.4, WHITE, True)
        xx += width + 0.05

    rows = [
        ("Safety cue lost", "Unit / logic", "JUnit · SafetySignalEvaluatorTest"),
        ("Cross-caregiver access", "API / security", "Postman · ownership contract"),
        ("Duplicate writes", "Integration / API", "JUnit + Postman · idempotency"),
        ("Silent record change", "Regression", "JUnit · append-only correction"),
    ]
    for row, (risk, level, tool) in enumerate(rows):
        yy = 2.55 + row * 0.70
        fill = WHITE if row % 2 == 0 else PALE
        values = [risk, level, tool]
        xx = x0
        for value, width in zip(values, widths):
            rect(slide, xx, yy, width, 0.61, fill, BORDER, True)
            text(slide, value, xx + 0.11, yy + 0.12, width - 0.22, 0.36,
                 8.7 if width < 2.0 else 9.0, INK, width == 2.45,
                 valign=MSO_ANCHOR.MIDDLE)
            xx += width + 0.05

    rect(slide, 8.18, 2.02, 4.42, 3.48, SOFT, BORDER, True)
    pill(slide, "FORMAL TEST CASE  ·  PRINTED PDF PAGE 5", 8.42, 2.25, 3.55)
    text(slide, "TC-KEY-006", 8.42, 2.72, 2.0, 0.30, 15.5, PINE, True)
    text(slide, "Typed correction on a note with never-recorded fields",
         8.42, 3.08, 3.90, 0.44, 10.6, INK, True, valign=MSO_ANCHOR.TOP)
    case_rows = [
        ("PRECONDITION", "Some observations are not recorded."),
        ("STEP", "POST a typed correction batch; inspect effective observations."),
        ("EXPECTED", "201; append events; replay values without changing the source."),
        ("ACTUAL", "Previously 500; fixed; 201 with correct replay."),
    ]
    yy = 3.67
    for label, value in case_rows:
        text(slide, label, 8.42, yy, 0.92, 0.20, 7.4, CLAY, True)
        text(slide, value, 9.38, yy - 0.01, 2.88, 0.30, 8.2, MUTED, False,
             valign=MSO_ANCHOR.TOP)
        yy += 0.40
    text(slide, "Open docs/testing/rafeek-test-cases.pdf at TC-KEY-006.",
         0.80, 6.04, 11.70, 0.27, 9.8, PINE, True, PP_ALIGN.CENTER)
    footer(slide, 4, "Test strategy")
    return slide


def add_junit_logic(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    demo_base(slide, 5, "Live demo 01 · JUnit logic",
              "Does the deterministic rule preserve the signal?",
              "Target: backend/src/test/java/com/caregiver/ai/SafetySignalEvaluatorTest.java",
              "Mohamed Hemdan", "0:45", "JUnit logic")
    rect(slide, 0.82, 2.70, 5.70, 2.88, "274F3C", "547564", True)
    text(slide, "RUN IN THE TERMINAL", 1.10, 2.98, 3.20, 0.22, 8.6, CLAY_LIGHT, True)
    text(slide, "mvn -f backend/pom.xml\n-Dtest=SafetySignalEvaluatorTest test",
         1.10, 3.48, 5.05, 0.90, 13.0, WHITE, True, valign=MSO_ANCHOR.TOP,
         font="Consolas")
    text(slide, "Then open the test class and show:", 1.10, 4.75, 4.95, 0.26,
         9.4, "DCE5D6", True)
    rect(slide, 6.83, 2.70, 5.68, 2.88, "F4F6F1", "F4F6F1", True)
    text(slide, "WHAT THE AUDIENCE SHOULD SEE", 7.12, 2.98, 4.95, 0.22, 8.4, PINE, True)
    text(slide, "• Pain threshold boundary is explicit.\n• Repeated missed medication counts distinct verified dates.\n• Two reports on one date do not count as two days.",
         7.12, 3.43, 4.96, 1.34, 11, INK, False, valign=MSO_ANCHOR.TOP)
    text(slide, "Safety cues support caregiver review; they are not diagnoses.",
         7.13, 5.06, 4.96, 0.24, 8.6, PINE, True)
    return slide


def add_junit_integration(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    demo_base(slide, 6, "Live demo 02 · JUnit integration",
              "Can the repository reload the intake event correctly?",
              "Target: backend/src/test/java/com/caregiver/medications/MedicationIntakeEventRepositoryTest.java",
              "Ebrahim Ahmed", "0:45", "JUnit integration")
    rect(slide, 0.82, 2.70, 5.70, 2.88, "274F3C", "547564", True)
    text(slide, "RUN IN THE TERMINAL", 1.10, 2.98, 3.20, 0.22, 8.6, CLAY_LIGHT, True)
    text(slide, "mvn -f backend/pom.xml\n-Dtest=MedicationIntakeEventRepositoryTest test",
         1.10, 3.48, 5.08, 0.92, 11.8, WHITE, True, valign=MSO_ANCHOR.TOP,
         font="Consolas")
    text(slide, "An isolated JPA test with Flyway and H2.", 1.10, 4.81, 4.95, 0.24,
         9.4, "DCE5D6", True)
    rect(slide, 6.83, 2.70, 5.68, 2.88, "F4F6F1", "F4F6F1", True)
    text(slide, "WHAT THE AUDIENCE SHOULD SEE", 7.12, 2.98, 4.95, 0.22, 8.4, PINE, True)
    text(slide, "1. Save and flush an intake event.\n2. Clear the persistence context.\n3. Reload by caregiver, recipient and medication.\n4. Verify intake state, verification state and timestamps.",
         7.12, 3.39, 4.98, 1.62, 10.6, INK, False, valign=MSO_ANCHOR.TOP)
    return slide


def add_postman(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    demo_base(slide, 7, "Live demo 03 · Postman",
              "Exercise the real HTTP contract in Collection Runner.",
              "Use the Postman desktop app and keep the collection folder order unchanged.",
              "Mohamed Hemdan", "1:20", "API testing")
    rect(slide, 0.82, 2.70, 5.70, 2.88, "274F3C", "547564", True)
    text(slide, "EIGHT ORDERED FOLDERS", 1.10, 2.98, 3.50, 0.22, 8.6, CLAY_LIGHT, True)
    text(slide, "Authentication  →  Recipients\nDaily notes  →  Medications\nSafety signals  →  Care plans\nAI / BYOK  →  Security",
         1.10, 3.40, 5.02, 1.37, 11.4, WHITE, True, valign=MSO_ANCHOR.TOP)
    text(slide, "Use a disposable database and synthetic caregivers.",
         1.10, 5.02, 5.02, 0.24, 8.5, "DCE5D6", True)
    rect(slide, 6.83, 2.70, 5.68, 2.88, "F4F6F1", "F4F6F1", True)
    text(slide, "WHAT THE AUDIENCE SHOULD SEE", 7.12, 2.98, 4.95, 0.22, 8.4, PINE, True)
    text(slide, "• A negative test passes when its expected 4xx response matches.\n• Caregiver B cannot fetch caregiver A's resources.\n• The Collection Runner shows the actual pass / fail result.",
         7.12, 3.38, 4.95, 1.47, 10.4, INK, False, valign=MSO_ANCHOR.TOP)
    text(slide, "After the run, show docs/testing/postman/README.md for folder order and safety notes.",
         7.12, 5.02, 4.98, 0.38, 8.2, PINE, True, valign=MSO_ANCHOR.TOP)
    return slide


def add_selenium(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    demo_base(slide, 8, "Live demo 04 · Java Selenium",
              "Retry after lost confirmation — without creating a duplicate.",
              "MT-14 · Run the Arabic compact-viewport retry scenario in demo mode.",
              "Mahmoud Hewidy", "1:20", "Browser testing")
    rect(slide, 0.82, 2.70, 5.72, 2.88, "274F3C", "547564", True)
    text(slide, "RUN FROM docs/testing/selenium", 1.10, 2.98, 4.90, 0.22, 8.4, CLAY_LIGHT, True)
    text(slide, './mvnw "-Dtest=NotesTest#mt14LostConfirmationAndRetry"\n"-Dqa.profiles=ar-320" "-Dqa.demo=true" test',
         1.10, 3.39, 5.08, 1.08, 9.3, WHITE, True, valign=MSO_ANCHOR.TOP,
         font="Consolas")
    text(slide, "Windows: use .\\mvnw.cmd with the same arguments.",
         1.10, 4.91, 5.03, 0.26, 8.4, "DCE5D6", True)
    rect(slide, 6.85, 2.70, 5.66, 2.88, "F4F6F1", "F4F6F1", True)
    text(slide, "SHOW THE EVIDENCE", 7.14, 2.98, 4.95, 0.22, 8.4, PINE, True)
    text(slide, "run.json · 216 / 216 recorded executions passed\n27 scenarios · EN / AR · four viewport widths",
         7.14, 3.43, 4.92, 0.75, 12.0, INK, True, valign=MSO_ANCHOR.TOP)
    text(slide, "Caveat: this saved run is from 2 Dec 2026 on pinned app revision 30b01f08 — not a fresh run of the current branch.",
         7.14, 4.40, 4.94, 0.83, 9.1, MUTED, False, valign=MSO_ANCHOR.TOP)
    text(slide, "Open docs/testing/selenium/evidence/run.json after the browser demo.",
         7.14, 5.23, 4.94, 0.23, 8.0, PINE, True)
    return slide


def add_defect_report(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide)
    header(slide, "Defect report", "A useful defect report makes the problem reproducible.",
           "Use DEF-004 to walk from the original failure to the verified fix.",
           speaker="Mohamed", duration="1:15")
    rect(slide, 0.76, 2.10, 2.38, 3.46, DARK, DARK, True)
    text(slide, "14", 1.02, 2.65, 1.86, 0.88, 44, WHITE, True, PP_ALIGN.CENTER)
    text(slide, "DOCUMENTED\nDEFECTS", 1.04, 3.64, 1.84, 0.60, 10.4, "DCE5D6", True, PP_ALIGN.CENTER)
    pill(slide, "REGISTER", 1.30, 4.66, 1.25, fill="274F3C", fg=CLAY_LIGHT,
         line_color="547564")
    text(slide, "docs/pitch/assets/defect-register.csv",
         0.82, 5.73, 3.80, 0.26, 8.3, PINE, True)

    rect(slide, 3.48, 2.10, 9.10, 3.46, WHITE, BORDER, True)
    pill(slide, "DEF-004  ·  MAJOR  ·  FIXED", 3.77, 2.34, 2.70)
    text(slide, "Typed corrections returned HTTP 500 when a note had fields never recorded.",
         3.78, 2.83, 8.38, 0.46, 12.0, INK, True, valign=MSO_ANCHOR.TOP)
    facts = [
        ("REPRO", "POST a typed correction batch."),
        ("EXPECTED", "201; append events; replay effective observations."),
        ("ACTUAL", "500 from null observation / verification state."),
        ("ROOT CAUSE", "Null columns bypassed the canonical not-recorded defaults."),
        ("FIX + VERIFY", "Map to NOT_RECORDED / NOT_ASSERTED; regression test passes."),
    ]
    yy = 3.44
    for label, value in facts:
        text(slide, label, 3.80, yy, 1.12, 0.20, 7.6, CLAY, True)
        text(slide, value, 4.98, yy - 0.02, 7.14, 0.29, 8.8, MUTED, False,
             valign=MSO_ANCHOR.TOP)
        yy += 0.31
    text(slide, "Open docs/testing/defects/def-004-corrections-npe.md for evidence, root cause, fix and verification.",
         3.80, 5.12, 8.50, 0.24, 8.3, PINE, True)
    text(slide, "DEF-004 was found by backend testing; do not stage the old failure as a manual demo.",
         0.82, 6.14, 11.70, 0.24, 9.0, MUTED, False, PP_ALIGN.CENTER)
    footer(slide, 9, "Defect management")
    return slide


def add_manual_retest(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide)
    header(slide, "Manual retest", "Retest the fix — not the historical failure.",
           "Use one synthetic note with an observation marked Not recorded.",
           speaker="Mohamed", duration="0:45")
    steps = [
        ("01", "OPEN", "Open the synthetic note."),
        ("02", "CORRECT", "Add a typed correction to the unrecorded field."),
        ("03", "SAVE", "Save the correction."),
        ("04", "COMPARE", "Reopen history and compare original vs. event."),
    ]
    for i, (n, title, body) in enumerate(steps):
        x = 0.72 + i * 3.15
        rect(slide, x, 2.34, 2.86, 1.78, WHITE, BORDER, True)
        text(slide, n, x + 0.18, 2.55, 0.42, 0.23, 9, CLAY, True)
        text(slide, title, x + 0.18, 2.92, 2.48, 0.28, 12.0, INK, True)
        text(slide, body, x + 0.18, 3.33, 2.48, 0.53, 9.1, MUTED, False,
             valign=MSO_ANCHOR.TOP)
        if i < 3:
            text(slide, "→", x + 2.90, 3.02, 0.22, 0.30, 16, PINE, True, PP_ALIGN.CENTER)

    rect(slide, 0.78, 4.58, 7.56, 1.08, SOFT, BORDER, True)
    text(slide, "PASS CRITERIA", 1.02, 4.79, 1.35, 0.20, 8.1, PINE, True)
    text(slide, "Correction saves · original stays unchanged · correction appears as a separate traceable event.",
         2.44, 4.74, 5.54, 0.48, 10.2, INK, True, valign=MSO_ANCHOR.TOP)
    rect(slide, 8.63, 4.58, 3.94, 1.08, "FBF3EF", "E8C9BC", True)
    pill(slide, "CURRENT STATUS · NOT RUN", 8.88, 4.77, 2.80,
         fill="F5E5DD", fg="9D5F4E", line_color="E8C9BC")
    text(slide, "Update actual result, evidence and status live in the checklist.",
         8.88, 5.14, 3.35, 0.26, 8.3, MUTED, False, valign=MSO_ANCHOR.TOP)
    text(slide, "File: docs/pitch/assets/manual-test-checklist.csv  ·  Use synthetic data only.",
         0.83, 6.12, 11.70, 0.24, 9.2, PINE, True, PP_ALIGN.CENTER)
    footer(slide, 10, "Manual verification")
    return slide


def add_lessons(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide)
    header(slide, "Lessons learned and limits", "Testing gives evidence — not a guarantee.",
           "Keep the claims proportional to what was actually exercised.",
           speaker="Alaa", duration="0:45")
    items = [
        ("01", "Start with risk", "Prioritise failures that could harm a caregiver's record or expose private data."),
        ("02", "Test the contract", "A negative test passes when the expected error response is correct."),
        ("03", "Close the loop", "Connect reproduction, expected vs. actual, root cause, fix and retest."),
    ]
    for i, (n, title, body) in enumerate(items):
        info_card(slide, 0.75 + i * 4.08, 2.18, 3.74, 1.76, n, title, body,
                  fill=WHITE, title_size=12.6, body_size=9.5)
    rect(slide, 0.78, 4.32, 11.78, 1.40, DARK, DARK, True)
    text(slide, "LIMITS", 1.06, 4.56, 0.95, 0.22, 8.8, CLAY_LIGHT, True)
    text(slide, "No load / performance, penetration or mutation testing yet. The manual retest is still NOT RUN until it is executed. Safety cues are caregiver-review aids, not clinical validation.",
         2.12, 4.49, 10.05, 0.69, 10.0, WHITE, False, valign=MSO_ANCHOR.TOP)
    text(slide, "Every report and demo uses synthetic data.",
         0.86, 6.06, 11.65, 0.24, 9.6, PINE, True, PP_ALIGN.CENTER)
    footer(slide, 11, "Conclusion")
    return slide


def add_close(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide, DARK)
    text(slide, "DEPI SOFTWARE TESTING CAPSTONE", 0.82, 0.70, 5.8, 0.24,
         9.2, CLAY_LIGHT, True)
    text(slide, "Care should never get lost\nin the handover.",
         0.82, 1.35, 6.10, 1.60, 30, WHITE, True, valign=MSO_ANCHOR.TOP)
    text(slide, "Rafeek keeps daily observations clear,\ncorrections traceable, and care teams connected.",
         0.86, 3.24, 5.85, 0.78, 15.0, "DCE5D6", False, valign=MSO_ANCHOR.TOP)
    pill(slide, "THANK YOU", 0.86, 4.48, 1.55,
         fill="274F3C", fg=CLAY_LIGHT, line_color="547564")
    text(slide, "Questions & discussion", 0.86, 5.13, 4.55, 0.38,
         16.5, WHITE, True)
    image_fit(slide, ASSETS / "brand-family-photo-2.png", 7.20, 1.25, 5.42, 4.18)
    footer(slide, 12, "Q&A", dark=True)
    return slide


def build():
    prs = Presentation()
    prs.slide_width = Inches(W)
    prs.slide_height = Inches(H)
    prs.core_properties.title = "Rafeek — DEPI Software Testing Capstone"
    prs.core_properties.subject = "Risk-led test strategy, live test demonstrations and defect evidence"
    prs.core_properties.author = "Rafeek project team"

    add_cover(prs)
    add_architecture(prs)
    add_risks(prs)
    add_strategy(prs)
    add_junit_logic(prs)
    add_junit_integration(prs)
    add_postman(prs)
    add_selenium(prs)
    add_defect_report(prs)
    add_manual_retest(prs)
    add_lessons(prs)
    add_close(prs)

    assert len(prs.slides) == 12, f"Expected 12 slides, got {len(prs.slides)}"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    prs.save(OUT)
    print(f"Saved {OUT} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
