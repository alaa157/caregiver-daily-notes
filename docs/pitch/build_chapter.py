from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
PITCH = ROOT / "docs" / "pitch"
ASSETS = PITCH / "assets"
PPTX = PITCH / "rafeek-pitch-deck.pptx"

PINE="285B45"; DARK="1D4635"; CLAY="C77F68"; CLAY_LIGHT="E0A08C"
INK="213B32"; BG="FAFAF6"; MUTED="59695F"; BORDER="DDE4D8"
SOFT="EEF2E8"; WHITE="FFFFFF"; PALE="F4F6F1"; BLUE="EAF0F5"
FONT="DM Sans"

def rgb(v): return RGBColor.from_string(v)

def clear_old_continuation(prs):
    ids = list(prs.slides._sldIdLst)[6:]
    for item in ids:
        prs.part.drop_rel(item.rId)
        prs.slides._sldIdLst.remove(item)

def bg(slide, color=BG):
    fill=slide.background.fill; fill.solid(); fill.fore_color.rgb=rgb(color)

def rect(slide,x,y,w,h,fill=WHITE,line=BORDER,rounded=True):
    sh=slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE,
        Inches(x), Inches(y), Inches(w), Inches(h))
    sh.fill.solid(); sh.fill.fore_color.rgb=rgb(fill)
    sh.line.color.rgb=rgb(line); sh.line.width=Pt(.8)
    if rounded:
        try: sh.adjustments[0]=.12
        except Exception: pass
    return sh

def rule(slide,x1,y1,x2,y2,color=BORDER,width=1):
    sh=slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,
        Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    sh.line.color.rgb=rgb(color); sh.line.width=Pt(width)
    return sh

def txt(slide,text,x,y,w,h,size=16,color=INK,bold=False,
        align=PP_ALIGN.LEFT,valign=MSO_ANCHOR.MIDDLE):
    sh=slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf=sh.text_frame; tf.clear(); tf.word_wrap=True
    tf.margin_left=Pt(0); tf.margin_right=Pt(0)
    tf.margin_top=Pt(0); tf.margin_bottom=Pt(0)
    tf.vertical_anchor=valign
    for i,line_text in enumerate(text.split("\n")):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph()
        p.alignment=align; p.space_before=Pt(0); p.space_after=Pt(1)
        p.line_spacing=1.0
        r=p.add_run(); r.text=line_text
        r.font.name=FONT; r.font.size=Pt(size)
        r.font.bold=bold; r.font.color.rgb=rgb(color)
    return sh

def header(slide,kicker,title,sub=None):
    rect(slide,.67,.58,.25,.035,CLAY,CLAY,False)
    txt(slide,kicker.upper(),1.04,.47,8.6,.25,9.5,PINE,True)
    txt(slide,title,.67,.88,12.0,.58,25,INK,True,valign=MSO_ANCHOR.TOP)
    if sub: txt(slide,sub,.70,1.51,11.8,.35,11.2,MUTED,False,valign=MSO_ANCHOR.TOP)

def footer(slide,page,section,dark=False):
    line_color = "547564" if dark else BORDER
    label_color = "C3CFC5" if dark else MUTED
    number_color = WHITE if dark else INK
    rule(slide,.66,6.96,12.67,6.96,line_color,.8)
    logo = ASSETS/("logo-white.png" if dark else "logo-horizontal-en.png")
    slide.shapes.add_picture(str(logo), Inches(.67), Inches(7.02), width=Inches(1.34))
    txt(slide,section.upper(),9.25,7.04,2.55,.20,8,label_color,True,PP_ALIGN.RIGHT)
    txt(slide,f"{page:02d} / 19",12.05,7.04,.62,.20,8.3,number_color,True,PP_ALIGN.RIGHT)

def image_fit(slide,path,x,y,w,h):
    path=Path(path)
    with Image.open(path) as im:
        ratio=im.width/im.height
    box_ratio=w/h
    if ratio>box_ratio:
        dw=w; dh=w/ratio; dx=x; dy=y+(h-dh)/2
    else:
        dh=h; dw=h*ratio; dx=x+(w-dw)/2; dy=y
    return slide.shapes.add_picture(str(path), Inches(dx), Inches(dy),
        width=Inches(dw), height=Inches(dh))

def card(slide,x,y,w,h,n,title,body,fill=WHITE):
    rect(slide,x,y,w,h,fill,BORDER,True)
    txt(slide,n,x+.18,y+.14,.42,.22,9.5,CLAY,True)
    txt(slide,title,x+.18,y+.43,w-.36,.34,13,INK,True,valign=MSO_ANCHOR.TOP)
    txt(slide,body,x+.18,y+.86,w-.36,h-.99,9.3,MUTED,False,valign=MSO_ANCHOR.TOP)

def demo_slide(slide,page,title,kicker,subtitle,focus,observe,speaker,section):
    bg(slide,DARK)
    txt(slide,kicker.upper(),.78,.65,4.8,.24,9.5,CLAY_LIGHT,True)
    txt(slide,title,.78,1.18,11.7,.82,31,WHITE,True,valign=MSO_ANCHOR.TOP)
    txt(slide,subtitle,.82,2.08,11.4,.47,14,"DCE5D6",False,valign=MSO_ANCHOR.TOP)
    rect(slide,.82,3.02,5.75,2.30,"274F3C","547564",True)
    txt(slide,"LIVE HANDOFF",1.10,3.26,2.2,.22,9,CLAY_LIGHT,True)
    txt(slide,focus,1.10,3.74,5.08,1.15,16,WHITE,True,valign=MSO_ANCHOR.TOP)
    rect(slide,6.86,3.02,5.64,2.30,"F4F6F1","F4F6F1",True)
    txt(slide,"WHAT THE AUDIENCE SHOULD SEE",7.16,3.28,4.95,.22,8.6,PINE,True)
    txt(slide,observe,7.16,3.76,4.95,1.18,13,INK,False,valign=MSO_ANCHOR.TOP)
    txt(slide,f"Presenter: {speaker}  ·  Leave the deck and run this in the relevant tool.",
        .85,5.83,11.6,.35,10.2,"DCE5D6",False)
    footer(slide,page,section,dark=True)

def add_slides(prs):
    blank=prs.slide_layouts[6]

    # 07 — APPLICATION ARCHITECTURE
    s=prs.slides.add_slide(blank); bg(s)
    header(s,"Application architecture","One connected path. One standalone client.",
           "The live product walkthrough follows the connected web path.")
    rect(s,.72,2.12,7.72,3.58,SOFT,SOFT,True)
    txt(s,"CONNECTED WEB APPLICATION",.98,2.36,4.2,.22,9,PINE,True)
    blocks=[
      (.98,3.04,1.78,1.22,"WEB CLIENT","React 18\nTypeScript"),
      (3.42,3.04,1.78,1.22,"REST API","HTTPS\nJWT"),
      (5.86,3.04,2.12,1.22,"JAVA BACKEND","Spring Boot\nrules + ownership")]
    for x,y,w,h,lab,body in blocks:
        rect(s,x,y,w,h,WHITE,BORDER,True)
        txt(s,lab,x+.12,y+.18,w-.24,.22,8.1,CLAY,True,PP_ALIGN.CENTER)
        txt(s,body,x+.12,y+.49,w-.24,.55,12,INK,True,PP_ALIGN.CENTER)
    txt(s,"→",2.82,3.43,.48,.38,23,CLAY,True,PP_ALIGN.CENTER)
    txt(s,"→",5.27,3.43,.48,.38,23,CLAY,True,PP_ALIGN.CENTER)
    rect(s,5.86,4.73,2.12,.65,DARK,DARK,True)
    txt(s,"POSTGRESQL",6.00,4.87,1.84,.28,11,WHITE,True,PP_ALIGN.CENTER)
    txt(s,"writes + reads",6.00,5.14,1.84,.16,7.4,"DCE5D6",False,PP_ALIGN.CENTER)
    txt(s,"↓",6.70,4.28,.40,.36,19,CLAY,True,PP_ALIGN.CENTER)
    rect(s,8.78,2.12,3.86,3.58,WHITE,BORDER,True)
    txt(s,"STANDALONE ANDROID",9.08,2.40,3.24,.22,9,CLAY,True)
    txt(s,"Kotlin\nJetpack Compose",9.10,3.12,3.10,.68,18,INK,True,PP_ALIGN.CENTER)
    txt(s,"Room · local-first storage",9.12,4.12,3.08,.33,11,MUTED,False,PP_ALIGN.CENTER)
    txt(s,"Independent from the connected web backend.",9.12,4.72,3.08,.52,9.2,MUTED,False,PP_ALIGN.CENTER)
    txt(s,"For this presentation, follow the web → REST → Spring Boot → PostgreSQL path.",
        .84,6.04,11.55,.30,11,PINE,True,PP_ALIGN.CENTER)
    footer(s,7,"Architecture")

    # 08 — CLASS DIAGRAM
    s=prs.slides.add_slide(blank); bg(s)
    header(s,"Java class relationships","The classes behind one daily note.",
           "A simplified view of the backend — explain the relationships, not every method.")
    image_fit(s,ASSETS/"backend-class-diagram.png",.55,1.95,8.55,4.70)
    rect(s,9.35,2.08,3.22,4.42,SOFT,SOFT,True)
    txt(s,"THREE OOP IDEAS",9.62,2.36,2.65,.22,9,PINE,True)
    rows=[
      ("ENCAPSULATION","Entity state stays controlled."),
      ("INHERITANCE","DailyNote reuses observation fields."),
      ("ABSTRACTION","The repository hides persistence details.")]
    for i,(a,b) in enumerate(rows):
        yy=2.94+i*1.05
        txt(s,f"0{i+1}",9.62,yy,.38,.22,9,CLAY,True)
        txt(s,a,10.08,yy,2.22,.22,8.3,INK,True)
        txt(s,b,10.08,yy+.30,2.20,.48,8.7,MUTED,False,valign=MSO_ANCHOR.TOP)
    txt(s,"High level: controller → service → repository → entity.",9.62,6.02,2.62,.36,8.8,PINE,True)
    footer(s,8,"Java / OOP")

    # 09 — DAILYNOTE SERVICE OVERVIEW (no source code on slide)
    s=prs.slides.add_slide(blank); bg(s,SOFT)
    header(s,"One important backend class","DailyNoteService protects the save.",
           "We will leave the deck and inspect the real class in the IDE — this slide is the map.")
    steps=[
      ("01","IDENTITY","Uses the authenticated caregiver."),
      ("02","VALIDATION","Checks the date and request."),
      ("03","SAFE RETRY","Normalises the idempotency key and detects conflicts."),
      ("04","OWNERSHIP","Confirms the recipient belongs to the caregiver and is active."),
      ("05","PERSISTENCE","Saves the note and audit event in one transaction."),
      ("06","RECOVERY","A concurrent duplicate safely replays the committed result.")]
    for i,(n,h,b) in enumerate(steps):
        col=i%3; row=i//3; x=.72+col*4.14; y=2.26+row*1.76
        card(s,x,y,3.78,1.48,n,h,b,WHITE)
    rect(s,.82,6.05,11.70,.43,DARK,DARK,True)
    txt(s,"IDE WALKTHROUGH: create()  ·  recoverCreate()  ·  append()",1.02,6.14,11.28,.22,9.7,WHITE,True,PP_ALIGN.CENTER)
    footer(s,9,"Backend service")

    # 10 — DATABASE OVERVIEW
    s=prs.slides.add_slide(blank); bg(s)
    header(s,"Database overview","PostgreSQL stores the connected application's records.",
           "Think of this as the persistence layer that protects ownership, history and consistency.")
    cards=[
      ("01","POSTGRESQL","Relational storage for caregivers, recipients, notes and related records."),
      ("02","JPA / HIBERNATE","Maps Java entities to relational tables and manages persistence."),
      ("03","FLYWAY","Versioned migrations make schema changes repeatable and reviewable."),
      ("04","DATA INTEGRITY","Foreign keys, uniqueness and transactions protect linked records.")]
    for i,(n,h,b) in enumerate(cards):
        x=.76+(i%2)*6.08; y=2.32+(i//2)*1.72
        card(s,x,y,5.66,1.45,n,h,b,SOFT if i in (0,3) else WHITE)
    rect(s,.82,6.02,11.70,.47,SOFT,SOFT,True)
    txt(s,"The full Flyway schema contains 12 tables. The next slide shows the 9 core tables in the presentation ERD.",
        1.02,6.12,11.28,.25,9.6,PINE,True,PP_ALIGN.CENTER)
    footer(s,10,"Database")

    # 11 — ERD
    s=prs.slides.add_slide(blank); bg(s)
    header(s,"PostgreSQL entity relationships","Nine core tables. One connected data model.",
           "The diagram is a readable overview; supporting tables are intentionally omitted.")
    image_fit(s,ASSETS/"backend-postgresql-erd.png",.50,1.88,9.15,4.88)
    rect(s,9.82,2.14,2.78,4.36,SOFT,SOFT,True)
    txt(s,"FOLLOW THE LINKS",10.08,2.43,2.26,.22,8.6,PINE,True)
    notes=[
      ("CAREGIVER","Owns recipients and their records."),
      ("DAILY NOTES","One note per recipient per date."),
      ("CORRECTIONS","Append-only batches and events preserve history."),
      ("MEDICATIONS","Intake events link back to recipient and caregiver.")]
    for i,(h,b) in enumerate(notes):
        yy=2.98+i*.79
        txt(s,h,10.08,yy,2.26,.19,7.6,CLAY,True)
        txt(s,b,10.08,yy+.22,2.23,.42,8.1,INK,False,valign=MSO_ANCHOR.TOP)
    txt(s,"3 supporting tables are not shown; full schema = 12.",10.08,6.12,2.26,.30,7.8,MUTED,False)
    footer(s,11,"Database ERD")

    # 12 — TESTING APPROACH
    s=prs.slides.add_slide(blank); bg(s,SOFT)
    header(s,"Testing approach","Start with risk. Verify at every layer.",
           "The question is not only whether a feature works — it is whether its important guarantees hold.")
    tests=[
      ("UNIT · JUNIT 5","Deterministic business rules, edge cases and expected outcomes."),
      ("INTEGRATION · JUNIT 5","Spring context, repositories, migrations and persistence."),
      ("API · POSTMAN","Real HTTP contracts, authentication, ownership and validation."),
      ("BROWSER · SELENIUM","Caregiver workflows, language direction and responsive layouts.")]
    for i,(h,b) in enumerate(tests):
        x=.76+i*3.08
        rect(s,x,2.56,2.78,2.18,WHITE,BORDER,True)
        txt(s,f"0{i+1}",x+.20,2.78,.44,.22,10,CLAY,True)
        txt(s,h,x+.20,3.17,2.40,.43,11.3,INK,True,valign=MSO_ANCHOR.TOP)
        txt(s,b,x+.20,3.82,2.40,.72,9.3,MUTED,False,valign=MSO_ANCHOR.TOP)
    rect(s,.82,5.17,11.70,.85,DARK,DARK,True)
    txt(s,"RISK TARGETS",1.05,5.35,1.48,.20,8.2,CLAY_LIGHT,True)
    txt(s,"Silent edits  ·  cross-caregiver access  ·  duplicate writes  ·  unsafe / missing safety cues",
        2.62,5.29,9.50,.42,10.3,WHITE,True,PP_ALIGN.CENTER)
    footer(s,12,"Testing approach")

    # 13 — JACOCO
    s=prs.slides.add_slide(blank); bg(s,DARK)
    txt(s,"QUALITY EVIDENCE",.80,.61,4.0,.24,9.5,CLAY_LIGHT,True)
    txt(s,"Strong backend coverage. Clear evidence dates.",.80,1.03,11.8,.64,27,WHITE,True)
    txt(s,"JaCoCo snapshot · 19 Nov 2026",.84,1.78,5.2,.30,11,"DCE5D6",False)
    measures=[("LINE","93.3%"),("INSTRUCTION","92.6%"),("BRANCH","76.7%"),("METHOD","93.8%"),("CLASS","99.5%")]
    for i,(lab,val) in enumerate(measures):
        y=2.35+i*.64
        txt(s,lab,.92,y,1.72,.23,9.1,"DCE5D6",True)
        rect(s,2.78,y+.03,6.14,.16,"425E4E","425E4E",True)
        width=6.14*float(val.strip("%"))/100
        rect(s,2.78,y+.03,width,.16,CLAY_LIGHT,CLAY_LIGHT,True)
        txt(s,val,9.15,y-.02,1.02,.28,11,WHITE,True,PP_ALIGN.RIGHT)
    rect(s,10.52,2.40,2.05,2.75,"274F3C","547564",True)
    txt(s,"700 / 700",10.70,2.86,1.68,.50,20,WHITE,True,PP_ALIGN.CENTER)
    txt(s,"JUnit tests\npassed",10.70,3.50,1.68,.60,11,"DCE5D6",True,PP_ALIGN.CENTER)
    txt(s,"Execution snapshot\n2 Dec 2026",10.70,4.33,1.68,.42,8.1,CLAY_LIGHT,False,PP_ALIGN.CENTER)
    txt(s,"Different evidence dates: coverage was last verified on 19 Nov; the 700-test execution was recorded on 2 Dec.",
        .88,6.13,11.6,.38,9.3,"DCE5D6",False,PP_ALIGN.CENTER)
    footer(s,13,"JaCoCo",dark=True)

    # 14 — JUNIT LOGIC LIVE
    s=prs.slides.add_slide(blank)
    demo_slide(s,14,"JUnit logic testing","LIVE DEMO 01 · UNIT TESTS",
      "A focused test of deterministic backend rules.",
      "Open the test class in the IDE, run the selected JUnit test, and inspect the assertions.",
      "Threshold boundaries, repeated events on distinct dates, explicit versus missing values, and the pass/fail result.",
      "Mohamed Hemdan","JUnit logic")

    # 15 — JUNIT INTEGRATION LIVE
    s=prs.slides.add_slide(blank)
    demo_slide(s,15,"JUnit database integration","LIVE DEMO 02 · INTEGRATION",
      "Show that the entity and repository persist the right data and relationships.",
      "Run the repository integration test and inspect the Spring test context, Flyway setup and JUnit result.",
      "A saved intake event can be reloaded with its caregiver, recipient, medication, state and timestamps.",
      "Ebrahim Ahmed","JUnit integration")

    # 16 — POSTMAN LIVE
    s=prs.slides.add_slide(blank)
    demo_slide(s,16,"API testing with Postman","LIVE DEMO 03 · API",
      "Run the collection in Postman's Collection Runner — in the desktop UI.",
      "Open Postman, select the Rafeek API collection, set the local base URL, then run the folders in order.",
      "Requests, HTTP status codes, test-script checks and assertions; include authentication and caregiver-isolation cases.",
      "Mohamed Hemdan","Postman API")

    # 17 — SELENIUM LIVE
    s=prs.slides.add_slide(blank)
    demo_slide(s,17,"Browser testing with Selenium","LIVE DEMO 04 · BROWSER",
      "Move from API contracts to the caregiver's real browser experience.",
      "Run the selected Java Selenium scenario and follow the browser as the test drives the workflow.",
      "The user journey, the browser's visible state and the final JUnit/Surefire result. Recorded 216-run evidence is for a pinned earlier revision.",
      "Mahmoud Hewidy","Selenium")

    # 18 — DEFECTS / MANUAL TEST REPORT
    s=prs.slides.add_slide(blank); bg(s)
    header(s,"Defects & manual verification","A test result becomes useful when it is reproducible.",
           "Close the testing section by opening the defect register and walking through one real report.")
    rect(s,.78,2.20,2.45,2.30,DARK,DARK,True)
    txt(s,"14",1.02,2.54,1.96,.72,36,WHITE,True,PP_ALIGN.CENTER)
    txt(s,"documented defects",1.02,3.43,1.96,.42,10.2,"DCE5D6",True,PP_ALIGN.CENTER)
    txt(s,"Current register",1.02,4.03,1.96,.22,8.2,CLAY_LIGHT,False,PP_ALIGN.CENTER)
    rect(s,3.55,2.20,8.97,2.30,SOFT,SOFT,True)
    txt(s,"REPORT WALKTHROUGH · DEF-004",3.88,2.48,7.9,.24,9,CLAY,True)
    txt(s,"Typed correction on a note with never-recorded fields",3.88,2.91,7.9,.36,15,INK,True)
    txt(s,"Expected: correction saved and history replayed.  Earlier result: HTTP 500.  Fix: canonical defaults for null observation states.  Verification: 18/18 focused controller tests and 700/700 backend suite.",
        3.88,3.47,8.00,.82,9.4,MUTED,False,valign=MSO_ANCHOR.TOP)
    labels=[
      ("REPRODUCE","Use a synthetic note with a never-recorded observation."),
      ("COMPARE","Check expected versus actual; capture screen / response evidence."),
      ("RETEST","Repeat the same steps after the fix; confirm original history remains intact.")]
    for i,(h,b) in enumerate(labels):
        x=.82+i*4.00
        card(s,x,4.92,3.66,1.10,f"0{i+1}",h,b,WHITE)
    txt(s,"Open: docs/pitch/assets/defect-register.csv  ·  Full reports: docs/testing/defects/",
        .88,6.22,11.55,.25,8.6,PINE,True,PP_ALIGN.CENTER)
    footer(s,18,"Defects / manual test")

    # 19 — LIVE WEB DEMO
    s=prs.slides.add_slide(blank); bg(s,DARK)
    txt(s,"FINAL LIVE DEMO",.82,.64,4.0,.24,9.5,CLAY_LIGHT,True)
    txt(s,"See the record move through the real application.",.82,1.10,11.8,.76,27,WHITE,True)
    txt(s,"Web client → REST API → Java backend → PostgreSQL",.86,1.96,11.3,.36,13,"DCE5D6",False)
    flow=[
      ("01","SIGN IN"),("02","SELECT\nRECIPIENT"),("03","CREATE\nNOTE"),
      ("04","SAVE &\nRETRIEVE"),("05","ADD A\nCORRECTION"),("06","REVIEW\nHISTORY")]
    for i,(n,label) in enumerate(flow):
        x=.82+i*2.05
        rect(s,x,3.00,1.74,1.40,"274F3C","547564",True)
        txt(s,n,x+.16,3.20,.42,.22,9,CLAY_LIGHT,True)
        txt(s,label,x+.16,3.61,1.42,.55,11.2,WHITE,True,PP_ALIGN.CENTER)
        if i<5: txt(s,"→",x+1.76,3.49,.28,.30,17,CLAY_LIGHT,True,PP_ALIGN.CENTER)
    rect(s,.88,5.05,11.55,.82,"F4F6F1","F4F6F1",True)
    txt(s,"THE PROOF",1.15,5.25,1.28,.22,8.5,PINE,True)
    txt(s,"The original note remains intact. The correction is separate, visible and traceable.",
        2.62,5.18,9.35,.36,12,INK,True,PP_ALIGN.CENTER)
    txt(s,"Use prepared synthetic accounts and data only. Close: Care, recorded. Continuity, protected.",
        .88,6.23,11.5,.30,9.4,"DCE5D6",False,PP_ALIGN.CENTER)
    footer(s,19,"Live application demo",dark=True)

def build():
    prs=Presentation(str(PPTX))
    if len(prs.slides)<6:
        raise RuntimeError("Expected the existing deck with the approved six-slide opening.")
    clear_old_continuation(prs)
    add_slides(prs)
    # Slide 1–6 are unchanged apart from the accurate total-slide suffix.
    for opening in list(prs.slides)[:6]:
        for shape in opening.shapes:
            if getattr(shape, "has_text_frame", False):
                for paragraph in shape.text_frame.paragraphs:
                    for run in paragraph.runs:
                        run.text = run.text.replace(" / 15", " / 19")
    if len(prs.slides)!=19:
        raise RuntimeError(f"Expected 19 slides after chapter build; found {len(prs.slides)}")
    prs.save(str(PPTX))
    print(f"Updated {PPTX} — slides 1–6 preserved; continuation rebuilt as slides 7–19.")

if __name__=="__main__":
    build()
