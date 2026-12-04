from pathlib import Path
from base64 import b64encode
from xml.sax.saxutils import escape
from pptx import Presentation
from pptx.util import Inches
import cairosvg

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
ASSETS = ROOT / "assets"
W, H = 1920, 1080
FONT = "DejaVu Sans, Arial, sans-serif"
C = {
    "bg": "#F5F7F4", "white": "#FFFFFF", "ink": "#1D302C",
    "muted": "#65746E", "line": "#DCE5DE", "green": "#245443",
    "teal": "#24766D", "blue": "#4A6F9B", "clay": "#B4775C",
    "pale": "#EFF5F0", "pale_blue": "#F0F4F8", "pale_clay": "#F7F0EB",
}

def data_uri(path):
    return "data:image/png;base64," + b64encode(Path(path).read_bytes()).decode("ascii")

parts = []
def add(s): parts.append(s)
def rect(x, y, w, h, r=14, fill=C["white"], stroke="none", sw=0):
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def text(x, y, value, size=16, color=None, weight=400, anchor="start", spacing=0):
    add(f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" fill="{color or C["ink"]}" text-anchor="{anchor}" letter-spacing="{spacing}">{escape(str(value))}</text>')
def line(x1, y1, x2, y2, color=None, width=2, arrow=False):
    extra = ' marker-end="url(#arrow)"' if arrow else ""
    add(f'<path d="M{x1} {y1} L{x2} {y2}" fill="none" stroke="{color or C["line"]}" stroke-width="{width}" stroke-linecap="round"{extra}/>')
def section(x, y, label):
    text(x, y, label.upper(), 13, C["muted"], 800, spacing=1.6)
def pill(x, y, label, fill, color, stroke):
    w = len(label)*7.1 + 26
    rect(x, y, w, 28, 14, fill, stroke, 1)
    text(x+w/2, y+19, label, 11.5, color, 750, "middle")
    return w

add(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
add('<defs><marker id="arrow" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0 0 L6 3 L0 6" fill="none" stroke="#91A69A" stroke-width="1.5"/></marker></defs>')
rect(0, 0, W, H, 0, C["bg"])

# Header: two official marks, one title and a restrained optional-AI note.
add(f'<image xlink:href="{data_uri(ASSETS / "rafeek-logo.png")}" x="58" y="28" width="185" height="62" preserveAspectRatio="xMidYMid meet"/>')
text(280, 42, "DEPI  /  SOFTWARE TESTING CAPSTONE", 11.5, C["teal"], 800, spacing=1.6)
text(278, 84, "System architecture & project timeline", 37, C["ink"], 800)
text(280, 116, "A bilingual caregiver workspace with a standalone Android app", 16, C["muted"], 500)
pill(1453, 67, "OPTIONAL AI  ·  BYOK", C["pale_clay"], C["clay"], "#EBDDD3")
rect(1740, 22, 126, 92, 16, C["white"], C["line"], 1)
add(f'<image xlink:href="{data_uri(ASSETS / "depi-logo.png")}" x="1753" y="27" width="100" height="82" preserveAspectRatio="xMidYMid meet"/>')

# Care workflow: four simple stages with no busy iconography.
section(60, 160, "Care workflow")
flow = [
    ("01", "CAPTURE", "Daily notes and observations", C["teal"], C["pale"]),
    ("02", "VALIDATE", "Identity, ownership and input", C["blue"], C["pale_blue"]),
    ("03", "PRESERVE", "Original notes and corrections", C["green"], C["pale"]),
    ("04", "REVIEW", "History, trends and care plans", C["clay"], C["pale_clay"]),
]
fx, fw, fg, fy, fh = 55, 435, 21, 180, 91
for i,(num,title,desc,accent,tint) in enumerate(flow):
    x = fx + i*(fw+fg)
    rect(x, fy, fw, fh, 13, C["white"], C["line"], 1)
    rect(x, fy, 5, fh, 2, accent)
    text(x+25, fy+34, num, 13, accent, 800, spacing=.7)
    text(x+72, fy+35, title, 18, accent, 800, spacing=.5)
    text(x+72, fy+64, desc, 13, C["muted"], 550)
    if i < len(flow)-1:
        line(x+fw+3, fy+46, x+fw+fg-4, fy+46, "#91A69A", 2, True)

# Architecture panel: one connected web path and a visually separate Android lane.
rect(55, 300, 1810, 247, 18, C["white"], C["line"], 1)
section(82, 331, "System architecture")
text(1836, 331, "WEB APPLICATION", 10.5, C["muted"], 800, "end", 1.2)

nodes = [
    (100, 365, 250, "CAREGIVER", "Browser session", C["green"], C["pale"]),
    (500, 365, 285, "WEB CLIENT", "React 18 · TypeScript", C["teal"], C["pale"]),
    (935, 365, 350, "BACKEND", "Java 21 · Spring Boot 3.3 REST API", C["blue"], C["pale_blue"]),
    (1435, 365, 300, "DATABASE", "PostgreSQL", C["green"], C["pale"]),
]
for x,y,w,kicker,title,accent,tint in nodes:
    rect(x, y, w, 78, 12, tint, "#E0E8E1", 1)
    text(x+18, y+25, kicker, 10, C["muted"], 800, spacing=1.25)
    text(x+18, y+54, title, 16.2, accent, 750)
for a,b in [(350,500),(785,935),(1285,1435)]:
    line(a+7, 404, b-9, 404, "#91A69A", 2.5, True)

# Standalone Android lane.
rect(100, 466, 1635, 55, 11, "#F7F9F7", "#E5EBE6", 1)
pill(116, 479, "ANDROID", C["pale_blue"], C["blue"], "#DCE5EE")
text(300, 500, "Kotlin 2.0  ·  Jetpack Compose", 14.2, C["blue"], 750)
line(620, 493, 675, 493, "#91A69A", 2, True)
text(700, 500, "Room  ·  DataStore  ·  on-device account data", 13.2, C["muted"], 600)
text(1705, 500, "LOCAL-FIRST", 10.5, C["green"], 800, "end", 1.0)

# Technology stack: four compact and aligned columns, plain text instead of pill clutter.
section(60, 595, "Technology stack")
tech = [
    ("BACKEND", C["green"], [
        "Java 21 · Spring Boot 3.3.4",
        "Spring Security · JWT",
        "Spring Data JPA · Hibernate",
        "Flyway · Maven",
    ]),
    ("WEB", C["teal"], [
        "React 18.3 · TypeScript 5.6",
        "Vite 5.4 · React Router 6",
        "English / Arabic interface",
        "RTL · mixed-direction text",
    ]),
    ("ANDROID", C["blue"], [
        "Kotlin 2.0.21 · Jetpack Compose",
        "Room · DataStore · Retrofit",
        "kotlinx.serialization",
        "Gradle · Android SDK",
    ]),
    ("DATA & TESTING", C["clay"], [
        "PostgreSQL · Supabase · Docker",
        "JUnit 5 · Spring Boot Test",
        "JaCoCo · Postman · Selenium",
        "Compose UI tests",
    ]),
]
tx, tw, tg, ty, th = 55, 435, 21, 615, 166
for i,(heading,accent,items) in enumerate(tech):
    x = tx+i*(tw+tg)
    rect(x, ty, tw, th, 13, C["white"], C["line"], 1)
    rect(x, ty, tw, 4, 2, accent)
    text(x+22, ty+35, heading, 13, accent, 800, spacing=1.25)
    for j,item in enumerate(items):
        text(x+22, ty+69+j*25, item, 13.2, C["ink"], 550)

# Real milestones from committed project history (not the previous hand-written changelog dates).
rect(55, 815, 1810, 190, 18, C["white"], C["line"], 1)
section(82, 846, "Project timeline  /  verified from commit history")
milestones = [
    ("06–18 OCT 2026", "CORE FOUNDATION", "Architecture, backend, web,\nauth and daily notes", C["green"]),
    ("23–27 OCT 2026", "CARE WORKFLOWS", "History, summaries and\ncare-plan features", C["teal"]),
    ("17–19 NOV 2026", "ANDROID & BRAND", "Standalone Android import\nand Rafeek identity", C["blue"]),
    ("02–03 DEC 2026", "TEST EVIDENCE", "Regression suite, coverage\nand defect reports", C["clay"]),
]
mx = [285, 735, 1185, 1635]
line(180, 879, 1740, 879, "#C9D8CE", 2)
for i,(date,title,desc,accent) in enumerate(milestones):
    x = mx[i]
    add(f'<circle cx="{x}" cy="879" r="7" fill="{accent}"/>')
    text(x, 869, date, 11.5, accent, 800, "middle", .7)
    text(x, 913, title, 14, C["ink"], 800, "middle", .6)
    lines = desc.split("\n")
    text(x, 940, lines[0], 11.8, C["muted"], 500, "middle")
    text(x, 959, lines[1], 11.8, C["muted"], 500, "middle")

# Quiet footer, one safety statement only.
line(60, 1032, 1860, 1032, "#D9E3DB", 1)
text(60, 1058, "DEPI SOFTWARE TESTING CAPSTONE", 10, C["muted"], 750, spacing=1.0)
text(1860, 1058, "Care-support documentation — not a diagnostic or medical-monitoring system.", 10.4, C["muted"], 600, "end")
add("</svg>")

svg_text = "".join(parts)
svg_path = ROOT / "rafeek-system-roadmap.svg"
svg_path.write_text(svg_text, encoding="utf-8")
png_path = ROOT / "rafeek-system-roadmap.png"
pdf_path = ROOT / "rafeek-system-roadmap.pdf"
cairosvg.svg2png(bytestring=svg_text.encode(), write_to=str(png_path), output_width=3840, output_height=2160)
cairosvg.svg2pdf(bytestring=svg_text.encode(), write_to=str(pdf_path), output_width=960, output_height=540)

rafeek_logo = data_uri(ASSETS / "rafeek-logo.png")
depi_logo = data_uri(ASSETS / "depi-logo.png")
html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="Rafeek system architecture and project timeline — DEPI Software Testing capstone.">
<title>Rafeek — System Architecture &amp; Project Timeline</title>
<style>
* {{ box-sizing:border-box; }}
html,body {{ margin:0; min-height:100%; background:#e9efea; color:#1d302c; font-family:Inter,ui-sans-serif,system-ui,-apple-system,"Segoe UI",Arial,sans-serif; }}
.toolbar {{ position:sticky; top:0; z-index:2; display:flex; align-items:center; justify-content:space-between; gap:1rem; padding:11px clamp(16px,3vw,40px); background:rgba(247,249,247,.96); border-bottom:1px solid #dce5de; }}
.brand {{ display:flex; align-items:center; gap:14px; min-width:0; }}
.brand img {{ width:100px; height:36px; object-fit:contain; }}
.brand span {{ font-size:13px; font-weight:650; color:#52635e; }}
.actions button {{ border:1px solid #245443; border-radius:999px; background:#245443; color:white; padding:9px 15px; font:inherit; font-size:12px; font-weight:700; cursor:pointer; }}
main {{ padding:clamp(10px,2vw,28px); display:flex; justify-content:center; }}
.sheet {{ width:min(100%,1800px); background:#f5f7f4; border:1px solid #dbe5dd; box-shadow:0 16px 48px rgba(23,59,52,.10); }}
.sheet svg {{ display:block; width:100%; height:auto; }}
@media(max-width:700px) {{ .toolbar {{ padding:9px 12px; }} .brand img {{ width:76px; }} .brand span {{ font-size:11px; }} main {{ padding:6px; }} }}
@media print {{ @page {{ size:landscape; margin:0; }} html,body {{ background:#fff; }} .toolbar {{ display:none; }} main {{ padding:0; display:block; }} .sheet {{ width:100vw; border:0; box-shadow:none; }} }}
</style></head>
<body>
<header class="toolbar"><div class="brand"><img src="{rafeek_logo}" alt="Rafeek"><span>System architecture &amp; project timeline</span></div><div class="actions"><button onclick="window.print()">Print / Save PDF</button></div></header>
<main><div class="sheet" role="img" aria-label="Rafeek workflow, architecture, technology stack and timeline">{svg_text}</div></main>
</body></html>'''
html_path = ROOT / "rafeek-system-roadmap.html"
html_path.write_text(html, encoding="utf-8")

prs = Presentation()
prs.slide_width = Inches(13.333333)
prs.slide_height = Inches(7.5)
slide = prs.slides.add_slide(prs.slide_layouts[6])
slide.shapes.add_picture(str(png_path), 0, 0, width=prs.slide_width, height=prs.slide_height)
prs.save(ROOT / "rafeek-system-roadmap.pptx")
print("Built simplified Rafeek roadmap: HTML, SVG, 4K PNG, PDF, PPTX")
