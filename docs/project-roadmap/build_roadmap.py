from pathlib import Path
from base64 import b64encode
from xml.sax.saxutils import escape
from pptx import Presentation
from pptx.util import Inches
import cairosvg

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
ASSET_DIR = ROOT / "assets"
ASSET_DIR.mkdir(parents=True, exist_ok=True)
W, H = 1920, 1080

# The Rafeek wordmark matches the cover of the formal test-case report.
# The DEPI logo is the mark embedded on that same report cover page.
RAFEek_SRC = REPO / "docs/pitch/assets/logo-horizontal-en.png"
DEPI_SRC = REPO / "docs/pitch/assets/depi-logo.png"
RAFEek_PATH = ASSET_DIR / "rafeek-logo.png"
DEPI_PATH = ASSET_DIR / "depi-logo.png"
RAFEek_PATH.write_bytes(RAFEek_SRC.read_bytes())
DEPI_PATH.write_bytes(DEPI_SRC.read_bytes())

def data_uri(path):
    return "data:image/png;base64," + b64encode(Path(path).read_bytes()).decode("ascii")

P = {
    "bg": "#F7F6F3", "paper": "#FFFFFF", "ink": "#1F2A2E",
    "muted": "#5B6B70", "line": "#DCE3E2", "softline": "#E8ECEA",
    "pine": "#285B45", "teal": "#0E6B66", "clay": "#C77F68",
    "palegreen": "#DCE5D6", "paleblue": "#E8F0F9",
    "blue": "#24507E", "sand": "#FBF0D9", "soft": "#F0F4F0",
    "deep": "#153C32", "white": "#FFFFFF"
}
FONT = "DejaVu Sans, Arial, sans-serif"

parts = []
def add(s): parts.append(s)
def txt(x, y, s, size=18, color=None, weight=400, anchor="start", spacing=0, opacity=1):
    color = color or P["ink"]
    add(f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}" letter-spacing="{spacing}" opacity="{opacity}">{escape(str(s))}</text>')
def rect(x,y,w,h,rx=18,fill=None,stroke="none",sw=0,extra=""):
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill or P["paper"]}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')
def line(x1,y1,x2,y2,color=None,width=2,dash=None,marker=None):
    dashattr = f' stroke-dasharray="{dash}"' if dash else ""
    markerattr = f' marker-end="url(#{marker})"' if marker else ""
    add(f'<path d="M{x1} {y1} L{x2} {y2}" fill="none" stroke="{color or P["line"]}" stroke-width="{width}" stroke-linecap="round"{dashattr}{markerattr}/>')
def circle(cx,cy,r,fill,stroke="none",sw=0):
    add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def chip(x,y,label,fill="#F0F4F0",color=None,stroke="none",font=14,padx=11,h=27):
    color = color or P["pine"]
    w = max(48, len(label)*font*0.565 + padx*2)
    rect(x,y,w,h,h/2,fill,stroke,1 if stroke!="none" else 0)
    txt(x+w/2,y+h/2+font*0.34,label,font,color,650,"middle")
    return w
def icon(kind,x,y,color=None,scale=1):
    color = color or P["teal"]
    p = []
    def path(d): p.append(f'<path d="{d}"/>')
    def circ(cx,cy,r): p.append(f'<circle cx="{cx}" cy="{cy}" r="{r}"/>')
    if kind=="capture":
        path("M10 5 H27 L36 14 V40 H10 Z M27 5 V14 H36 M16 22 H30 M16 29 H30 M16 36 H26")
    elif kind=="validate":
        path("M24 4 L38 10 V21 C38 31 32 37 24 42 C16 37 10 31 10 21 V10 Z M17 23 L22 28 L32 17")
    elif kind=="preserve":
        path("M24 5 L39 13 L24 21 L9 13 Z M9 22 L24 30 L39 22 M9 31 L24 39 L39 31")
    elif kind=="enrich":
        circ(24,24,7); path("M24 4 V12 M24 36 V44 M4 24 H12 M36 24 H44 M10 10 L15 15 M33 33 L38 38 M38 10 L33 15 M15 33 L10 38")
    elif kind=="review":
        circ(20,20,13); path("M20 12 V20 L26 24 M30 30 L41 41")
    elif kind=="person":
        circ(24,15,7); path("M9 40 C11 30 17 26 24 26 C31 26 37 30 39 40")
    elif kind=="web":
        path("M5 9 H43 V38 H5 Z M5 16 H43 M12 12 H13 M18 12 H19 M24 12 H25 M13 23 H34 M13 29 H30")
    elif kind=="api":
        path("M8 13 H40 V35 H8 Z M16 20 H32 M16 26 H32 M16 32 H27 M3 24 H8 M40 24 H45")
    elif kind=="server":
        path("M8 8 H40 V18 H8 Z M8 22 H40 V32 H8 Z M13 13 H15 M13 27 H15 M21 13 H35 M21 27 H35")
    elif kind=="database":
        path("M8 10 C8 3 40 3 40 10 V36 C40 43 8 43 8 36 Z M8 10 C8 17 40 17 40 10 M8 23 C8 30 40 30 40 23")
    elif kind=="cloud":
        path("M14 34 H35 C43 34 44 22 35 20 C33 10 19 9 15 19 C6 18 4 33 14 34 Z")
    elif kind=="phone":
        path("M15 4 H33 V44 H15 Z M21 9 H27 M22 39 H26")
    elif kind=="brain":
        path("M24 7 C14 2 8 12 13 18 C5 22 9 34 17 34 C18 42 29 44 32 36 C41 36 43 25 36 21 C40 11 30 5 24 10 Z M24 8 V39 M14 17 C19 18 19 23 17 25 M34 18 C29 18 29 23 31 26 M18 33 C22 29 25 30 27 34")
    elif kind=="trend":
        path("M7 39 V8 M7 39 H42 M12 32 L21 24 L28 29 L39 13 M33 13 H39 V19")
    elif kind=="shield":
        path("M24 4 L38 10 V21 C38 31 32 37 24 42 C16 37 10 31 10 21 V10 Z M17 23 L22 28 L32 17")
    elif kind=="plan":
        path("M12 7 H36 V41 H12 Z M18 15 H30 M18 22 H30 M18 29 H25 M28 30 L31 33 L37 25")
    add(f'<g transform="translate({x} {y}) scale({scale})" fill="none" stroke="{color}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">{"".join(p)}</g>')
def section_label(x,y,label):
    txt(x,y,label.upper(),14,P["muted"],750,spacing=2.0)
def badge_row(x,y,labels,font=14,gap=8,h=26):
    cur=x
    for label in labels:
        ww=chip(cur,y,label,"#F2F5F2",P["ink"],"#E1E8E3",font,10,h)
        cur += ww+gap
    return cur

# Canvas and visual system
add(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
add('<defs>')
add(f'<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{P["bg"]}"/><stop offset="1" stop-color="#EFF4F0"/></linearGradient>')
add('<linearGradient id="hero" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#F4F8F4"/></linearGradient>')
add('<filter id="shadow" x="-20%" y="-30%" width="140%" height="170%"><feGaussianBlur in="SourceAlpha" stdDeviation="10"/><feOffset dy="4"/><feComponentTransfer><feFuncA type="linear" slope="0.10"/></feComponentTransfer><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>')
add('<marker id="arrow" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0 0 L6 3 L0 6" fill="none" stroke="#8FA39A" stroke-width="1.5"/></marker>')
add('</defs>')
rect(0,0,W,H,0,"url(#bg)")
circle(1860,120,210,"#EAF1EA")
circle(30,1060,210,"#EAF0F2")

# Header: official Rafeek and DEPI marks
add(f'<image xlink:href="{data_uri(RAFEek_PATH)}" x="62" y="26" width="232" height="58" preserveAspectRatio="xMidYMid meet"/>')
txt(330,41,"RAfEEK  /  PROJECT MAP",13,P["teal"],750,spacing=2.1)
txt(330,88,"System Architecture & Delivery Roadmap",42,P["ink"],750)
txt(332,118,"From daily observations to a traceable family-care record",19,P["muted"],450)
rect(1744,16,126,112,20,"#FFFFFF","#E5EBE6",1,'filter="url(#shadow)"')
add(f'<image xlink:href="{data_uri(DEPI_PATH)}" x="1754" y="20" width="106" height="100" preserveAspectRatio="xMidYMid meet"/>')

# Workflow roadmap
section_label(62,158,"Care workflow")
cards=[
    ("capture","CAPTURE","daily notes  •  care details  •  medications",P["teal"],"#EAF3EF"),
    ("validate","VALIDATE","JWT identity  •  owner checks  •  input rules",P["blue"],"#EDF2F8"),
    ("preserve","PRESERVE","append-only notes  •  corrections  •  audit",P["pine"],"#EFF5EF"),
    ("enrich","ENRICH","safety cues  •  trends  •  AI summaries",P["clay"],"#F7EFEB"),
    ("review","REVIEW","history  •  intake events  •  care plans",P["teal"],"#EAF3F3"),
]
x0=55; cw=346; gap=24; cy=174; ch=126
for i,(ic,title,keywords,accent,tint) in enumerate(cards):
    x=x0+i*(cw+gap)
    rect(x,cy,cw,ch,20,P["paper"],"#E2E9E4",1,'filter="url(#shadow)"')
    rect(x,cy,6,ch,3,accent)
    circle(x+48,cy+45,27,tint)
    icon(ic,x+27,cy+24,accent,.88)
    txt(x+88,cy+43,title,22,accent,750)
    words=keywords.split("  •  ")
    if len(words)>2:
        txt(x+88,cy+75,words[0]+"  •  "+words[1],14,P["muted"],500)
        txt(x+88,cy+97,words[2],14,P["muted"],500)
    else:
        txt(x+88,cy+84,keywords,14,P["muted"],500)
    if i<4:
        line(x+cw+3,cy+63,x+cw+gap-4,cy+63,"#94AAA0",2.5,marker="arrow")

# Actual split architecture: web backend and standalone Android lane
rect(45,322,1830,304,26,"#FFFFFF","#DDE7E0",1,'filter="url(#shadow)"')
section_label(72,350,"System architecture")
rect(67,372,112,103,15,P["deep"],P["deep"])
txt(123,412,"WEB",17,P["white"],800,"middle",1.5)
txt(123,437,"CONNECTED",11,"#D5E5DC",700,"middle",1.2)
def node(x,y,w,h,kicker,title,sub,accent=P["teal"],tint="#F7FAF7",kind=None):
    rect(x,y,w,h,16,tint,"#DCE7E0",1)
    if kind:
        circle(x+30,y+29,17,"#FFFFFF")
        icon(kind,x+14,y+13,accent,.66)
        tx=x+56
    else:
        tx=x+15
    txt(tx,y+25,kicker.upper(),10,P["muted"],750,spacing=1.15)
    txt(tx,y+50,title,18,accent,750)
    if sub:
        txt(tx,y+72,sub,12.2,P["muted"],500)
node(198,374,150,88,"ACTOR","Caregiver","Browser session",P["pine"],"#F7FAF7","person")
node(376,374,194,88,"FRONTEND","React 18","TypeScript • i18n • RTL",P["teal"],"#F1F7F4","web")
node(598,374,150,88,"EDGE","REST API","HTTPS • JSON",P["blue"],"#F2F6FA","api")
rect(776,374,382,88,16,"#EFF5F0","#D7E5DA",1)
icon("server",793,391,P["pine"],.80)
txt(846,399,"BACKEND",10,P["muted"],750,spacing=1.2)
txt(846,423,"Java 21 • Spring Boot 3.3",18,P["pine"],750)
txt(846,446,"JWT • validation • idempotency • notes + audit",12.5,P["muted"],550)
node(1184,374,228,88,"PERSISTENCE","PostgreSQL","JPA / Hibernate • Flyway",P["blue"],"#F2F6FA","database")
node(1438,374,396,88,"MODEL PROVIDERS","OpenAI • Gemini • xAI • OpenRouter","Backend AI proxy • BYOK request",P["clay"],"#FBF4F0","cloud")
for a,b in [(348,376),(570,598),(748,776),(1158,1184)]:
    line(a,418,b-4,418,"#8FA59A",2.7,marker="arrow")
add(f'<path d="M967 374 V359 H1636 V374" fill="none" stroke="{P["clay"]}" stroke-width="1.8" stroke-dasharray="6 5" marker-end="url(#arrow)"/>')
txt(1296,354,"BACKEND AI PROXY",9.5,P["clay"],750,"middle",1.1)
txt(198,485,"Caregiver identity comes from the verified JWT; recipient ownership is checked by the backend.",13,P["muted"],500)

line(67,499,1848,499,"#E6EBE7",1.2,"5 7")
rect(67,520,112,86,15,"#EFF2F7","#E0E6ED",1)
txt(123,551,"ANDROID",15,P["blue"],800,"middle",.9)
txt(123,574,"LOCAL-FIRST",10,"#5B6B70",750,"middle",.9)
node(198,516,280,74,"NATIVE CLIENT","Kotlin 2.0","Jetpack Compose • standalone",P["blue"],"#F4F6FA","phone")
node(516,516,280,74,"LOCAL DATA","Room database","accounts.db • per-account notes DB",P["pine"],"#F1F6F1","database")
node(834,516,260,74,"KEY STORAGE","Android Keystore","Provider key stays on device",P["clay"],"#FBF4F0","shield")
node(1132,516,340,74,"DIRECT BYOK","Provider APIs","Anthropic • OpenAI • Gemini • xAI • OpenRouter",P["clay"],"#FBF4F0","cloud")
line(478,553,516,553,"#8FA59A",2.4,marker="arrow")
line(796,553,834,553,"#8FA59A",2.4,marker="arrow")
line(1094,553,1132,553,P["clay"],2.4,marker="arrow")
rect(1515,516,319,74,14,"#F7F8F6","#DDE5E0",1)
txt(1674,544,"SEPARATE FROM WEB API",13,P["pine"],800,"middle",.8)
txt(1674,567,"No Spring Boot connection",13,P["muted"],500,"middle")

# AI capabilities
section_label(62,665,"AI & decision support")
ai_cards=[
    (70,680,400,"shield","DETERMINISTIC SAFETY","falls • pain • missed medication • appetite",P["pine"],"#EFF5EF"),
    (493,680,330,"trend","BACKEND TRENDS","calculated server-side",P["blue"],"#F1F5FA"),
    (846,680,330,"brain","AI SUMMARIES","evidence-grounded summaries",P["teal"],"#EFF6F5"),
    (1199,680,650,"plan","SUGGESTED CARE PLANS","fixed action catalog • medication hard lock",P["clay"],"#FAF2EE"),
]
for x,y,w,ic,title,sub,accent,tint in ai_cards:
    rect(x,y,w,74,15,tint,"#E0E8E2",1)
    icon(ic,x+17,y+15,accent,.78)
    txt(x+64,y+30,title,15,accent,800)
    txt(x+64,y+53,sub,12.5,P["muted"],500)
txt(70,776,"BYOK: provider keys are supplied per request, never stored server-side; models may escalate but cannot suppress deterministic safety flags.",12.5,P["muted"],500)

# Technology badges: only documented technologies
section_label(62,815,"Technology stack")
txt(62,844,"BACKEND",11,P["muted"],800,spacing=1.1)
badge_row(170,823,["Java 21","Spring Boot 3.3","Spring Security","JWT","Spring Data JPA","Hibernate","Flyway","PostgreSQL","Maven"],13,7,26)
txt(62,879,"CLIENTS",11,P["muted"],800,spacing=1.1)
badge_row(170,858,["React 18","TypeScript 5","Kotlin 2.0","Jetpack Compose","Room","DataStore","Retrofit"],13,7,26)
txt(62,914,"QUALITY / CI",11,P["muted"],800,spacing=1.1)
badge_row(170,893,["JUnit 5","JaCoCo","Playwright","Postman","Selenium","Docker","GitHub Actions"],13,7,26)

# Timeline and deliverables
rect(45,936,895,117,20,"#FFFFFF","#E1E8E2",1)
rect(960,936,915,117,20,"#FFFFFF","#E1E8E2",1)
section_label(69,961,"Development timeline")
line(103,990,864,990,"#CAD8D0",2)
milestones=[
    (112,"17 NOV 2026","API HARDENING","Android demo release line",P["pine"]),
    (405,"18 NOV 2026","ANDROID DEMO","Standalone • local-first • BYOK",P["teal"]),
    (704,"19 NOV 2026","REBRAND + QA","Test audit • defect fixes",P["clay"]),
]
for x,date,title,sub,accent in milestones:
    circle(x,990,6,accent)
    txt(x,982,date,11,accent,800,"middle")
    txt(x,1018,title,14,P["ink"],800,"middle")
    txt(x,1038,sub,11.3,P["muted"],500,"middle")

section_label(984,961,"Project outcomes")
outcomes=["Bilingual Web App","Standalone Android","REST API","PostgreSQL Model",
          "Automated Tests","Test + Defect Reports","UML / Tech Docs","Source Code"]
ox=984; oy=975
for i,label in enumerate(outcomes):
    ww=chip(ox,oy,label,"#F0F5F1",P["pine"],"#DFE8E1",11.5,8,24)
    ox += ww+7
    if i==3:
        ox=984; oy=1008
txt(70,1072,"Rafeek is a care-support documentation tool — not a diagnostic or medical-monitoring system.",10.5,P["muted"],700,spacing=.8)
txt(1850,1072,"DEPI • SOFTWARE TESTING CAPSTONE • 2026",10.5,P["muted"],700,"end",.7)
add("</svg>")

svg = ROOT / "rafeek-system-roadmap.svg"
svg.write_text("".join(parts), encoding="utf-8")
png = ROOT / "rafeek-system-roadmap.png"
pdf = ROOT / "rafeek-system-roadmap.pdf"
cairosvg.svg2png(bytestring=svg.read_bytes(), write_to=str(png), output_width=2880, output_height=1620)
cairosvg.svg2pdf(bytestring=svg.read_bytes(), write_to=str(pdf), output_width=960, output_height=540)

# One-slide PowerPoint export; the SVG remains the editable vector source.
prs = Presentation()
prs.slide_width = Inches(13.333333)
prs.slide_height = Inches(7.5)
slide = prs.slides.add_slide(prs.slide_layouts[6])
slide.shapes.add_picture(str(png), 0, 0, width=prs.slide_width, height=prs.slide_height)
pptx = ROOT / "rafeek-system-roadmap.pptx"
prs.save(pptx)
print("Created", svg)
print("Created", png)
print("Created", pdf)
print("Created", pptx)
