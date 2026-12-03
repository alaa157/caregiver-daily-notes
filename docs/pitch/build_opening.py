from pathlib import Path
import cairosvg
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

ROOT = Path(__file__).resolve().parents[2]
PITCH = ROOT / "docs" / "pitch"
ASSETS = PITCH / "assets"
PPTX = PITCH / "rafeek-pitch-deck.pptx"

PINE="285B45"; DARK="1D4635"; CLAY="C77F68"; CLAY_LIGHT="E0A08C"
INK="213B32"; BG="FAFAF6"; MUTED="59695F"; BORDER="DDE4D8"
SOFT="EEF2E8"; WHITE="FFFFFF"; PALE="F4F6F1"
FONT="DM Sans"

def rgb(v): return RGBColor.from_string(v)
def make_assets():
    for name,width in [("logo-white.svg",900),("logo-horizontal-en.svg",760),("symbol.svg",240)]:
        src=ROOT/"docs"/"brand"/"the-gather"/name
        cairosvg.svg2png(url=str(src),write_to=str(ASSETS/name.replace(".svg",".png")),output_width=width)

def clear_slide(slide):
    for shape in list(slide.shapes): slide.shapes._spTree.remove(shape._element)
def set_bg(slide,color):
    f=slide.background.fill; f.solid(); f.fore_color.rgb=rgb(color)
def box(slide,x,y,w,h,fill=WHITE,line=BORDER,round=True):
    shape=slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if round else MSO_SHAPE.RECTANGLE,
        Inches(x),Inches(y),Inches(w),Inches(h))
    shape.fill.solid(); shape.fill.fore_color.rgb=rgb(fill)
    shape.line.color.rgb=rgb(line); shape.line.width=Pt(.8)
    if round:
        try: shape.adjustments[0]=.12
        except Exception: pass
    return shape
def line(slide,x1,y1,x2,y2,color=BORDER,width=1):
    sh=slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,Inches(x1),Inches(y1),Inches(x2),Inches(y2))
    sh.line.color.rgb=rgb(color); sh.line.width=Pt(width); return sh
def txt(slide,text,x,y,w,h,size=16,color=INK,bold=False,align=PP_ALIGN.LEFT,
        valign=MSO_ANCHOR.MIDDLE,font=FONT):
    sh=slide.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h))
    tf=sh.text_frame; tf.clear(); tf.word_wrap=True
    tf.margin_left=Pt(0); tf.margin_right=Pt(0); tf.margin_top=Pt(0); tf.margin_bottom=Pt(0)
    tf.vertical_anchor=valign
    for i,part in enumerate(text.split("\n")):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph()
        p.alignment=align; p.space_before=Pt(0); p.space_after=Pt(0); p.line_spacing=1.0
        r=p.add_run(); r.text=part; r.font.name=font; r.font.size=Pt(size)
        r.font.bold=bold; r.font.color.rgb=rgb(color)
    return sh
def pic(slide,path,x,y,w=None,h=None):
    kw={}
    if w is not None: kw["width"]=Inches(w)
    if h is not None: kw["height"]=Inches(h)
    return slide.shapes.add_picture(str(path),Inches(x),Inches(y),**kw)
def header(slide,kicker,title,sub=None):
    box(slide,.67,.66,.25,.025,CLAY,CLAY,False)
    txt(slide,kicker.upper(),1.04,.54,7.8,.28,11,PINE,True)
    txt(slide,title,.67,.95,11.95,.72,28,INK,True)
    if sub: txt(slide,sub,.70,1.70,11.8,.40,13,MUTED)
def footer(slide,page,section):
    line(slide,.66,6.96,12.67,6.96,BORDER,.9)
    pic(slide,ASSETS/"logo-horizontal-en.png",.67,7.06,w=1.34)
    txt(slide,section.upper(),9.45,7.05,2.45,.22,8.2,MUTED,True,PP_ALIGN.RIGHT)
    txt(slide,f"{page:02d} / 19",12.03,7.05,.62,.22,8.5,INK,True,PP_ALIGN.RIGHT)
def card(slide,x,y,w,h,n,heading,body):
    box(slide,x,y,w,h,WHITE,BORDER,True)
    txt(slide,n,x+.20,y+.16,.48,.25,10,CLAY,True)
    txt(slide,heading,x+.20,y+.48,w-.40,.34,15.5,INK,True)
    txt(slide,body,x+.20,y+.88,w-.40,h-1.02,11,MUTED,False,valign=MSO_ANCHOR.TOP)

def build():
    make_assets()
    prs=Presentation(str(PPTX)); slides=list(prs.slides)
    if len(slides)<6: raise RuntimeError("Expected the existing presentation with at least six slides")
    for s in slides[:6]: clear_slide(s)

    # 01 COVER
    s=slides[0]; set_bg(s,DARK)
    pic(s,ASSETS/"logo-white.png",.76,.62,w=4.35)
    txt(s,"A companion in every\nmoment of care.",.80,2.10,7.25,1.48,35,WHITE,True,valign=MSO_ANCHOR.TOP)
    txt(s,"A bilingual daily-care documentation and continuity platform.",.84,3.88,7.1,.60,16,"DCE5D6",False,valign=MSO_ANCHOR.TOP)
    box(s,.82,4.82,5.30,.42,"315D48","547564",True)
    txt(s,"DEPI SOFTWARE TESTING TRACK   ·   CAPSTONE 2026",.99,4.88,4.96,.28,9.2,PALE,True,PP_ALIGN.CENTER)
    txt(s,"Project presentation",.85,5.55,3.3,.30,12,CLAY_LIGHT,True)
    box(s,10.87,.55,1.80,1.78,WHITE,WHITE,True)
    pic(s,ASSETS/"depi-logo.png",11.19,.64,w=1.16)
    txt(s,"DIGITAL EGYPT PIONEERS\nINITIATIVE",10.99,1.79,1.56,.36,6.6,PINE,True,PP_ALIGN.CENTER)
    line(s,.82,6.65,12.65,6.65,"547564",.9)
    txt(s,"Alaa Shehata  ·  Project Lead",.85,6.80,5.0,.28,10.2,PALE,True)
    txt(s,"Rafeek  ·  رفيق",10.2,6.80,2.45,.28,10,"C3CFC5",False,PP_ALIGN.RIGHT)
    txt(s,"01 / 19",11.98,7.12,.67,.18,8,"C3CFC5",True,PP_ALIGN.RIGHT)

    # 02 TEAM & SUPERVISION
    s=slides[1]; set_bg(s,BG)
    header(s,"Team & supervision","Four contributors. One tested system.",
      "A four-person DEPI Software Testing capstone, with responsibilities grounded in the delivered project.")
    team=[
      ("01","Alaa Shehata","PROJECT LEAD & MAINTAINER","Architecture, backend services, Android, testing strategy and release engineering."),
      ("02","Ebrahim Ahmed","BACKEND ENGINEERING","Daily-notes API, validation, record history and structured-signal contracts."),
      ("03","Mahmoud Hewidy","FRONTEND ENGINEERING","React / TypeScript workflows, accessibility and Arabic RTL experience."),
      ("04","Mohamed Hemdan","BACKEND & SECURITY","Authentication, JWT security, care plans and append-only audit logging.")]
    coords=[(.68,2.28),(6.83,2.28),(.68,4.02),(6.83,4.02)]
    for (n,name,role,desc),(x,y) in zip(team,coords):
        box(s,x,y,5.83,1.45,WHITE,BORDER,True)
        txt(s,n,x+.22,y+.20,.48,.22,10,CLAY,True)
        txt(s,name,x+.77,y+.12,4.75,.34,17,INK,True)
        txt(s,role,x+.77,y+.49,4.82,.20,8.8,PINE,True)
        txt(s,desc,x+.77,y+.78,4.76,.47,10.6,MUTED,False,valign=MSO_ANCHOR.TOP)
    box(s,.68,5.78,11.98,.73,SOFT,SOFT,True)
    txt(s,"SUPERVISOR",.90,5.90,1.18,.16,7.5,CLAY,True)
    txt(s,"Mina Yonan",.90,6.10,1.72,.22,11,INK,True)
    line(s,3.18,5.92,3.18,6.37,BORDER,1)
    txt(s,"TRAINING PARTNER",3.46,5.90,1.90,.16,7.5,CLAY,True)
    txt(s,"GlobalKnowledge",3.46,6.10,2.20,.22,11,INK,True)
    line(s,6.03,5.92,6.03,6.37,BORDER,1)
    txt(s,"GROUP CODE",6.31,5.90,1.35,.16,7.5,CLAY,True)
    txt(s,"To be confirmed",6.31,6.10,2.10,.22,11,MUTED,True)
    txt(s,"DEPI · Software Testing Track · 2026",9.03,6.06,3.30,.25,9.5,PINE,True,PP_ALIGN.RIGHT)
    footer(s,2,"Team")

    # 03 PROBLEM
    s=slides[2]; set_bg(s,SOFT)
    header(s,"The problem","Care is continuous. Documentation is often fragmented.",
      "The challenge is preserving context from one day, caregiver or handover to the next.")
    card(s,.70,2.72,3.78,2.55,"01","Scattered observations",
      "Important details are spread across notebooks, messages and memory — rather than one consistent record.")
    card(s,4.80,2.72,3.78,2.55,"02","Incomplete handovers",
      "The next caregiver may receive only part of what was observed earlier in the day or week.")
    card(s,8.90,2.72,3.78,2.55,"03","Hard-to-reconstruct history",
      "Inconsistent entries and overwritten changes make it difficult to review what happened over time.")
    box(s,.70,5.63,11.98,.62,WHITE,BORDER,True)
    txt(s,"The gap is not a lack of care — it is the lack of one consistent, reviewable record.",
        .97,5.77,11.45,.30,14,INK,True,PP_ALIGN.CENTER)
    footer(s,3,"Problem")

    # 04 SOLUTION
    s=slides[3]; set_bg(s,BG)
    header(s,"The solution","One structured record for every care day.",
      "Rafeek brings observations together and keeps their history available for caregiver review.")
    steps=[
      ("01","RECORD","Capture structured observations and the caregiver's own words."),
      ("02","PRESERVE","Keep the original note; append corrections instead of overwriting it."),
      ("03","RETRIEVE","Search and filter a recipient's history by date and record type."),
      ("04","HAND OVER","Share a clearer, bilingual record of what was observed and changed.")]
    xs=[.68,3.75,6.82,9.89]
    for (n,h,b),x in zip(steps,xs):
        box(s,x,2.75,2.75,2.12,WHITE,BORDER,True)
        txt(s,n,x+.20,2.96,.50,.25,10,CLAY,True)
        txt(s,h,x+.20,3.38,2.30,.30,15,PINE,True)
        txt(s,b,x+.20,3.83,2.30,.80,10.4,MUTED,False,valign=MSO_ANCHOR.TOP)
    for x in [3.48,6.55,9.62]: txt(s,"›",x,3.55,.23,.34,24,CLAY,True,PP_ALIGN.CENTER)
    box(s,.68,5.38,11.98,.88,SOFT,SOFT,True)
    txt(s,"CARE-SUPPORT DOCUMENTATION",.92,5.55,2.63,.18,8.1,PINE,True)
    txt(s,"Rafeek supports recording and reviewing care — it is not a diagnostic system or medical advice.",
        3.68,5.50,8.65,.42,11,INK,False)
    footer(s,4,"Solution")

    # 05 CORE CAPABILITIES
    s=slides[4]; set_bg(s,SOFT)
    header(s,"What the system offers","A caregiver workspace built around the daily record.",
      "The core features follow the life of a care entry — from capture to review.")
    features=[
      ("01","Daily observations","Mood, appetite, sleep, mobility, medication status, pain, falls and free text."),
      ("02","Arabic & English","RTL / LTR layouts and mixed-language text in the same record."),
      ("03","Recipient history","A searchable, filterable timeline organised by recipient and date."),
      ("04","Traceable corrections","Original notes stay intact; addenda and typed corrections remain visible."),
      ("05","Medication tracking","Recipient medication records and per-dose intake events."),
      ("06","Deterministic safety cues","Reproducible backend rules surface signals for caregiver review.")]
    for i,(n,h,b) in enumerate(features):
        col=i%3; row=i//3; x=.68+col*4.10; y=2.36+row*1.80
        box(s,x,y,3.78,1.50,WHITE,BORDER,True)
        txt(s,n,x+.18,y+.17,.42,.20,9.2,CLAY,True)
        txt(s,h,x+.18,y+.48,3.38,.27,13.1,INK,True)
        txt(s,b,x+.18,y+.84,3.38,.49,9.5,MUTED,False,valign=MSO_ANCHOR.TOP)
    txt(s,"Synthetic data only · care-support documentation · caregivers remain responsible for review and decisions.",
        .78,6.13,11.78,.22,9.2,MUTED,False,PP_ALIGN.CENTER)
    footer(s,5,"Capabilities")

    # 06 TECHNOLOGY STACK
    s=slides[5]; set_bg(s,BG)
    header(s,"Technology stack","Java is the foundation of the connected backend.",
      "The backend is the focus here — clients provide the caregiver experience around it.")
    box(s,.68,2.25,7.12,3.63,DARK,DARK,True)
    txt(s,"BACKEND · PRIMARY FOCUS",.98,2.52,3.10,.22,9.5,CLAY_LIGHT,True)
    txt(s,"JAVA 21",.98,2.92,3.65,.62,34,WHITE,True)
    txt(s,"Spring Boot 3.3.4",4.12,3.04,3.25,.37,19,"DCE5D6",True)
    line(s,.98,3.78,7.48,3.78,"547564",1)
    rows=[
      ("SECURITY","Spring Security · JWT"),
      ("PERSISTENCE","Spring Data JPA · Hibernate"),
      ("DATABASE","PostgreSQL · Flyway migrations"),
      ("BUILD & TEST","Maven · JUnit 5 · JaCoCo")]
    for i,(lab,val) in enumerate(rows):
        y=4.00+i*.43
        txt(s,lab,1.00,y,1.42,.20,8.0,CLAY_LIGHT,True)
        txt(s,val,2.52,y-.01,4.78,.23,11,WHITE,False)
    box(s,8.02,2.25,4.65,3.63,SOFT,SOFT,True)
    txt(s,"CLIENT APPLICATIONS",8.32,2.52,3.90,.22,9.3,PINE,True)
    txt(s,"WEB",8.35,3.04,.72,.22,9,CLAY,True)
    txt(s,"React 18 · TypeScript",9.18,2.98,3.15,.31,13,INK,True)
    txt(s,"Connected client · REST API",9.18,3.34,3.10,.25,9.5,MUTED,False)
    line(s,8.34,3.82,12.33,3.82,BORDER,1)
    txt(s,"ANDROID",8.35,4.16,.80,.22,9,CLAY,True)
    txt(s,"Kotlin · Jetpack Compose",9.18,4.10,3.18,.31,12.4,INK,True)
    txt(s,"Room database · local-first standalone app",9.18,4.46,3.10,.48,9.2,MUTED,False,valign=MSO_ANCHOR.TOP)
    box(s,.68,6.08,11.99,.50,WHITE,BORDER,True)
    txt(s,"WEB",.90,6.20,.56,.17,8,PINE,True)
    txt(s,"→ REST API → JAVA BACKEND → POSTGRESQL",1.58,6.15,5.95,.24,10.2,INK,True)
    txt(s,"Android runs independently with Room.",8.05,6.16,4.34,.20,9.3,MUTED,False,PP_ALIGN.RIGHT)
    footer(s,6,"Technology")

    prs.save(str(PPTX))
    print("Updated editable PowerPoint:",PPTX)

if __name__=="__main__": build()
