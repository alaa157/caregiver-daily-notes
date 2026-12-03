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
    txt(slide,f"{page:02d} / 20",12.05,7.04,.62,.20,8.3,number_color,True,PP_ALIGN.RIGHT)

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

    # 08 — TESTING APPROACH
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
    footer(s,8,"Testing approach")

    # 09 — JAVA CLASS DIAGRAM AND OOP OVERVIEW (no IDE/source-code walkthrough)
    s=prs.slides.add_slide(blank); bg(s)
    header(s,"Java class diagram","The classes behind one daily note.",
           "A high-level map of responsibilities, relationships and object-oriented design.")
    image_fit(s,ASSETS/"backend-class-diagram.png",.42,1.92,8.15,4.83)
    rect(s,8.78,2.02,3.84,4.68,SOFT,SOFT,True)
    txt(s,"FOLLOW ONE REQUEST",9.02,2.26,3.30,.22,8.8,PINE,True)
    roles=[
      ("CONTROLLER","Receives the REST request."),
      ("SERVICE","Applies identity, validation and ownership rules."),
      ("REPOSITORY","Reads and saves the note."),
      ("AUDIT SERVICE","Records the event with the successful change.")
    ]
    for i,(h,b) in enumerate(roles):
        yy=2.65+i*.56
        txt(s,h,9.02,yy,3.25,.18,7.5,CLAY,True)
        txt(s,b,9.02,yy+.19,3.28,.30,8.0,INK,False,valign=MSO_ANCHOR.TOP)
    rule(s,9.02,4.98,12.36,4.98,BORDER,.8)
    txt(s,"THREE OOP IDEAS",9.02,5.10,3.25,.22,8.8,PINE,True)
    oop=[
      ("ENCAPSULATION","Entity state stays controlled."),
      ("INHERITANCE","DailyNote reuses shared observation fields."),
      ("ABSTRACTION","The repository interface hides database details.")
    ]
    for i,(h,b) in enumerate(oop):
        yy=5.39+i*.38
        txt(s,h,9.02,yy,1.23,.18,7.1,CLAY,True)
        txt(s,b,10.28,yy,2.08,.27,7.35,INK,False,valign=MSO_ANCHOR.TOP)
    footer(s,9,"Java class diagram")

    # 10 — END-TO-END DAILY NOTE FLOW (conceptual overview; no code display)
    s=prs.slides.add_slide(blank); bg(s,SOFT)
    header(s,"How the system protects a daily note","From caregiver action to a reliable record.",
           "The full path connects the web client, backend responsibilities, database and audit history.")
    stages=[
      ("01","WEB REQUEST","React sends the caregiver's note through the REST API."),
      ("02","IDENTITY","The signed-in caregiver is established by authentication."),
      ("03","VALIDATION & OWNERSHIP","The request and recipient relationship are checked."),
      ("04","SAVE & AUDIT","The note and its audit event are committed together."),
      ("05","SAFE RETRY","A matching retry returns the saved result, not a duplicate."),
      ("06","TRACEABLE CORRECTION","A later correction is separate; the original remains intact.")
    ]
    for i,(n,h,b) in enumerate(stages):
        col=i%3; row=i//3
        x=.72+col*4.14; y=2.26+row*1.60
        card(s,x,y,3.78,1.34,n,h,b,WHITE if i in (0,3,5) else PALE)
    rect(s,.82,5.76,11.70,.58,DARK,DARK,True)
    txt(s,"WEB: React → REST API → Java / Spring Boot → PostgreSQL  ·  ANDROID: standalone Kotlin / Room app",
        1.02,5.91,11.28,.24,9.0,WHITE,True,PP_ALIGN.CENTER)
    footer(s,10,"System workflow")

    # 11 — DATABASE OVERVIEW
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
    footer(s,11,"Database")

    # 12 — ERD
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
    footer(s,12,"Database ERD")

    # 13 — QUALITY RESULTS (2x2 evidence grid; no visible run dates or progress bars)
    s=prs.slides.add_slide(blank); bg(s,DARK)
    txt(s,"QUALITY · EVIDENCE",.80,.58,4.2,.24,9.5,CLAY_LIGHT,True)
    txt(s,"Measured quality. Documented evidence.",.80,.98,11.8,.54,25.5,WHITE,True)
    txt(s,"Executed test results and measured backend coverage.",.84,1.55,11.5,.25,10.2,"DCE5D6",False)

    panels=[(.72,1.94,5.88,1.82),(6.78,1.94,5.84,1.82),
            (.72,3.94,5.88,1.82),(6.78,3.94,5.84,1.82)]
    for x,y,w,h in panels:
        rect(s,x,y,w,h,"274F3C","547564",True)

    # Backend JUnit result
    txt(s,"BACKEND · JUNIT",.96,2.13,2.72,.23,9.1,CLAY_LIGHT,True)
    rect(s,4.77,2.10,1.48,.29,"425E4E","425E4E",True)
    txt(s,"EXECUTED · PASSING",4.83,2.14,1.36,.20,6.8,CLAY_LIGHT,True,PP_ALIGN.CENTER)
    txt(s,"700 / 700",.96,2.46,3.35,.60,31,WHITE,True)
    txt(s,"JUnit tests passed",.99,3.09,2.36,.24,10.2,"DCE5D6",True)
    txt(s,"0 failures · 0 errors · JUnit 5 + Spring Boot Test",.99,3.42,5.30,.20,8.3,"C3CFC5",False)

    # JaCoCo coverage — typographic metrics, no instruction / branch bars
    txt(s,"JaCoCo · BACKEND COVERAGE",7.02,2.13,3.30,.23,9.1,CLAY_LIGHT,True)
    txt(s,"93.2%",7.02,2.43,1.85,.61,30,WHITE,True)
    txt(s,"LINE COVERAGE",8.84,2.72,1.40,.18,7.8,"DCE5D6",True)
    txt(s,"INSTRUCTION  92.5%",7.05,3.20,2.35,.19,8.8,"DCE5D6",False)
    txt(s,"BRANCH  76.5%",9.74,3.20,2.53,.19,8.8,"DCE5D6",False)
    txt(s,"METHOD  93.8%",7.05,3.48,2.35,.19,8.8,"DCE5D6",False)
    txt(s,"CLASS  99.5%",9.74,3.48,2.53,.19,8.8,"DCE5D6",False)

    # Postman API result
    txt(s,"API · POSTMAN",.96,4.13,2.72,.23,9.1,CLAY_LIGHT,True)
    rect(s,4.77,4.10,1.48,.29,"425E4E","425E4E",True)
    txt(s,"EXECUTED · PASSING",4.83,4.14,1.36,.20,6.8,CLAY_LIGHT,True,PP_ALIGN.CENTER)
    txt(s,"95 / 95",.96,4.46,3.05,.60,31,WHITE,True)
    txt(s,"API requests passed",.99,5.09,2.55,.24,10.2,"DCE5D6",True)
    txt(s,"95 test scripts · 129 assertions · 0 failures",.99,5.42,5.30,.20,8.3,"C3CFC5",False)

    # Selenium — preserve the pinned-revision qualification
    txt(s,"BROWSER · SELENIUM",7.02,4.13,3.30,.23,9.1,CLAY_LIGHT,True)
    rect(s,10.58,4.10,1.72,.29,"425E4E","425E4E",True)
    txt(s,"PINNED REVISION",10.64,4.14,1.60,.20,6.9,CLAY_LIGHT,True,PP_ALIGN.CENTER)
    txt(s,"216",7.02,4.46,1.60,.60,31,WHITE,True)
    txt(s,"passed · 8 profiles",8.56,4.78,2.05,.23,10.0,"DCE5D6",True)
    txt(s,"Historical Task 9 run on a pinned earlier revision — not current-branch evidence.",
        7.05,5.25,5.24,.34,8.1,"C3CFC5",False,valign=MSO_ANCHOR.TOP)

    txt(s,"EVIDENCE SCOPE  ·  JUnit and Postman are passing snapshots; JaCoCo is a separate coverage report; Selenium remains tied to a pinned earlier revision.",
        .84,6.02,11.78,.42,8.1,"DCE5D6",False,PP_ALIGN.CENTER)
    footer(s,13,"Quality evidence",dark=True)

    # 14 — JUNIT LOGIC LIVE
    s=prs.slides.add_slide(blank)
    demo_slide(s,14,"JUnit logic testing","LIVE DEMO 01 · UNIT TESTS",
      "A focused check of configured rules and boundary cases.",
      "Run the prepared JUnit scenario and show the execution summary; keep source files closed.",
      "Below / at / above the configured threshold, distinct missed-medication dates, explicit versus missing values, and the passing result.",
      "Mohamed Hemdan","JUnit logic")

    # 15 — JUNIT INTEGRATION LIVE
    s=prs.slides.add_slide(blank)
    demo_slide(s,15,"JUnit database integration","LIVE DEMO 02 · INTEGRATION",
      "Show that saved medication details remain correct when retrieved.",
      "Run the prepared integration scenario and show only the execution summary and result.",
      "The saved event retains the correct caregiver, recipient, medication, intake status, verification status and time.",
      "Ebrahim Ahmed","JUnit integration")

    # 16 — POSTMAN LIVE
    s=prs.slides.add_slide(blank)
    demo_slide(s,16,"API testing with Postman","LIVE DEMO 03 · API",
      "Run the collection in Postman's Collection Runner — in the desktop UI.",
      "Open Postman, select the Rafeek API collection, set the local base URL, then run the folders in order.",
      "Requests, HTTP status codes, test-script checks and assertions; include authentication and caregiver-isolation cases.",
      "Alaa Shehata","Postman API")

    # 17 — SELENIUM LIVE
    s=prs.slides.add_slide(blank)
    demo_slide(s,17,"Browser testing with Selenium","LIVE DEMO 04 · BROWSER",
      "Move from API contracts to the caregiver's real browser experience.",
      "Run the selected Java Selenium scenario and follow the browser as the test drives the workflow.",
      "The user journey, the browser's visible state and the final JUnit/Surefire result. Recorded 216-run evidence is for a pinned earlier revision.",
      "Mahmoud Hewidy","Selenium")

    # 18 — DEFECTS / MANUAL TEST REPORT
    s=prs.slides.add_slide(blank); bg(s)
    header(s,"Defect register & report","Make every finding traceable.",
           "Use the formal report to show how issues were recorded, fixed and verified.")
    rect(s,.78,2.18,2.45,2.20,DARK,DARK,True)
    txt(s,"14",1.02,2.48,1.96,.72,36,WHITE,True,PP_ALIGN.CENTER)
    txt(s,"documented defects",1.02,3.36,1.96,.40,10.2,"DCE5D6",True,PP_ALIGN.CENTER)
    txt(s,"Current register",1.02,3.94,1.96,.22,8.2,CLAY_LIGHT,False,PP_ALIGN.CENTER)
    rect(s,3.55,2.18,8.97,2.20,SOFT,SOFT,True)
    txt(s,"REPORT WALKTHROUGH · DEF-004",3.88,2.44,7.90,.23,9,CLAY,True)
    txt(s,"Typed correction on a note with never-recorded fields",3.88,2.83,7.98,.38,14.2,INK,True)
    txt(s,"Historic issue: HTTP 500 when correcting a note with a Not recorded observation. Fixed with canonical defaults for null observation states; verified by 18/18 focused controller tests and the 700/700 backend suite.",
        3.88,3.36,8.02,.72,9.3,MUTED,False,valign=MSO_ANCHOR.TOP)

    process=[
      ("01","DOCUMENT","Record the environment, severity, component and clear reproduction steps."),
      ("02","CAPTURE","Keep expected versus actual behaviour and supporting evidence together."),
      ("03","TRACK","Record the root cause, fix, verification and honest status.")]
    for i,(n,h,b) in enumerate(process):
        x=.76+i*4.02
        rect(s,x,4.66,3.82,1.28,WHITE,BORDER,True)
        txt(s,n,x+.20,4.80,.40,.20,9.2,CLAY,True)
        txt(s,h,x+.20,5.08,3.40,.23,10.8,INK,True)
        txt(s,b,x+.20,5.42,3.40,.40,8.5,MUTED,False,valign=MSO_ANCHOR.TOP)
    txt(s,"Formal PDF: docs/testing/rafeek-defects-report.pdf  ·  Register: docs/pitch/assets/defect-register.csv",
        .70,6.16,11.95,.22,8.0,PINE,True,PP_ALIGN.CENTER)
    txt(s,"Presenter: Mahmoud Hewidy",9.0,6.66,3.4,.20,8.5,MUTED,True,PP_ALIGN.RIGHT)
    footer(s,18,"Defect report")

    # 19 — LIVE WEB DEMO
    s=prs.slides.add_slide(blank); bg(s,DARK)
    txt(s,"FINAL LIVE DEMO",.82,.64,4.0,.24,9.5,CLAY_LIGHT,True)
    txt(s,"See the record move through the real application.",.82,1.10,11.72,.76,27,WHITE,True)
    txt(s,"Web client → REST API → Java backend → PostgreSQL",.86,1.96,11.50,.36,13,"DCE5D6",False)
    flow=[
      ("01","SIGN IN"),("02","SELECT\nRECIPIENT"),("03","CREATE\nNOTE"),
      ("04","SAVE &\nRETRIEVE"),("05","ADD A\nCORRECTION"),("06","REVIEW\nHISTORY")]
    for i,(n,label) in enumerate(flow):
        x=.84+i*1.99
        rect(s,x,3.00,1.70,1.42,"274F3C","547564",True)
        txt(s,n,x+.15,3.19,.42,.22,9,CLAY_LIGHT,True)
        txt(s,label,x+.13,3.60,1.44,.58,10.7,WHITE,True,PP_ALIGN.CENTER)
        if i<5: txt(s,"→",x+1.73,3.52,.23,.30,16,CLAY_LIGHT,True,PP_ALIGN.CENTER)
    rect(s,.84,5.05,11.66,.84,"F4F6F1","F4F6F1",True)
    txt(s,"THE PROOF",1.10,5.29,1.24,.22,8.5,PINE,True)
    txt(s,"The original note remains intact. The correction is separate, visible and traceable.",
        2.50,5.20,9.70,.38,11.4,INK,True,PP_ALIGN.CENTER)
    txt(s,"Use prepared synthetic accounts and data only. No external provider calls.",
        .88,6.23,11.50,.30,9.4,"DCE5D6",False,PP_ALIGN.CENTER)
    footer(s,19,"Live application demo",dark=True)

    # 20 — DEDICATED CLOSING SLIDE
    # A real ending, visually distinct from the live demo that now remains on slide 19.
    hero_src = ASSETS / "brand-family-photo-2.png"
    hero_crop = ASSETS / "closing-hero.png"
    with Image.open(hero_src) as source:
        crop_w = int(source.height * (6.13 / 7.5))
        left = 650
        hero = source.crop((left, 0, left + crop_w, source.height))
        hero.save(hero_crop)

    s=prs.slides.add_slide(blank); bg(s,DARK)
    image_fit(s,hero_crop,7.20,0,6.13,7.5)
    rect(s,7.08,0,.12,7.5,CLAY,CLAY,False)
    # Wordmark and editorial statement on the quiet side of the photograph.
    s.shapes.add_picture(str(ASSETS / "logo-white.png"), Inches(.82), Inches(.62), width=Inches(2.05))
    txt(s,"DEPI · SOFTWARE TESTING CAPSTONE",.86,1.55,5.65,.25,8.8,CLAY_LIGHT,True)
    txt(s,"Care should never",.84,2.22,5.92,.58,28,WHITE,True,valign=MSO_ANCHOR.TOP)
    txt(s,"get lost in the handover.",.84,2.88,5.98,.63,27,CLAY_LIGHT,True,valign=MSO_ANCHOR.TOP)
    txt(s,"Rafeek keeps daily observations clear,\ncorrections traceable, and care teams\nconnected through a shared record.",
        .87,3.80,5.35,1.05,13.2,"DCE5D6",False,valign=MSO_ANCHOR.TOP)
    rule(s,.87,5.22,6.30,5.22,"547564",1)
    txt(s,"THANK YOU",.87,5.54,2.60,.32,15,CLAY_LIGHT,True)
    txt(s,"Questions & discussion",.87,5.99,4.30,.35,12.6,WHITE,False)
    txt(s,"RA FEEK  ·  رفيق",.87,6.82,2.50,.22,8.7,"C3CFC5",True)
    txt(s,"20 / 20",5.72,6.82,.52,.22,8.4,"C3CFC5",True,PP_ALIGN.RIGHT)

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
                        run.text = run.text.replace(" / 15", " / 20").replace(" / 19", " / 20")
    if len(prs.slides)!=20:
        raise RuntimeError(f"Expected 20 slides after chapter build; found {len(prs.slides)}")
    prs.save(str(PPTX))
    print(f"Updated {PPTX} — slides 1–6 preserved; continuation rebuilt as slides 7–20.")

if __name__=="__main__":
    build()
