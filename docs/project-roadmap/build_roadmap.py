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

PALETTE = {
    "bg": "#F2F5F1", "paper": "#FFFFFF", "ink": "#192C2A",
    "muted": "#60716D", "line": "#DCE5DE", "line2": "#E9EEEA",
    "forest": "#204E40", "teal": "#1D7068", "blue": "#456A96",
    "clay": "#B96F53", "gold": "#A47B3C", "pale": "#EEF4EF",
    "pale_blue": "#EFF3F8", "pale_clay": "#F8F0EB", "deep": "#173B34",
}

def data_uri(path):
    raw = Path(path).read_bytes()
    return "data:image/png;base64," + b64encode(raw).decode("ascii")

parts = []
def add(s): parts.append(s)
def rect(x, y, w, h, r=16, fill="#FFFFFF", stroke="none", sw=0, extra=""):
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')
def txt(x, y, value, size=16, color=None, weight=400, anchor="start", spacing=0, opacity=1):
    color = color or PALETTE["ink"]
    add(f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}" letter-spacing="{spacing}" opacity="{opacity}">{escape(str(value))}</text>')
def path(d, color=None, width=2.3, fill="none", extra=""):
    add(f'<path d="{d}" fill="{fill}" stroke="{color or PALETTE["teal"]}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round" {extra}/>')
def circle(x, y, r, fill, stroke="none", sw=0):
    add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def rule(x1, y1, x2, y2, color=None, width=2, dash=None, arrow=False):
    d = f'M{x1} {y1} L{x2} {y2}'
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    extra += ' marker-end="url(#arrow)"' if arrow else ""
    path(d, color or PALETTE["line"], width, extra=extra)
def section(x, y, value):
    txt(x, y, value.upper(), 13, PALETTE["muted"], 800, spacing=1.8)
def pill(x, y, value, fill="#EEF4EF", color=PALETTE["forest"], stroke="#DDE7E0", fs=12.2, h=25, pad=10):
    width = max(50, len(value) * fs * 0.555 + pad * 2)
    rect(x, y, width, h, h/2, fill, stroke, 1)
    txt(x + width/2, y + h/2 + fs*0.34, value, fs, color, 650, "middle")
    return width
def wrapped_pills(x, y, max_width, labels, fs=12, h=25, gap_x=7, gap_y=7, pad=9):
    cx, cy = x, y
    for value in labels:
        width = max(49, len(value) * fs * 0.555 + pad * 2)
        if cx != x and cx + width > x + max_width:
            cx, cy = x, cy + h + gap_y
        pill(cx, cy, value, "#F1F5F1", PALETTE["ink"], "#E1E9E2", fs, h, pad)
        cx += width + gap_x

def icon(kind, x, y, color=None, scale=1):
    color = color or PALETTE["teal"]
    shapes = {
        "capture": 'M10 5 H27 L36 14 V41 H10 Z M27 5 V14 H36 M16 22 H30 M16 29 H30 M16 36 H26',
        "validate": 'M24 4 L39 10 V21 C39 31 32 38 24 43 C16 38 9 31 9 21 V10 Z M16 23 L22 29 L33 17',
        "preserve": 'M8 13 L24 5 L40 13 L24 21 Z M8 22 L24 30 L40 22 M8 31 L24 39 L40 31',
        "insight": 'M24 5 V13 M24 35 V43 M5 24 H13 M35 24 H43 M10 10 L16 16 M32 32 L38 38 M38 10 L32 16 M16 32 L10 38 M17 24 A7 7 0 1 0 31 24 A7 7 0 1 0 17 24',
        "review": 'M20 7 A13 13 0 1 0 20 33 A13 13 0 1 0 20 7 M20 13 V20 L26 24 M30 30 L41 41',
        "person": 'M24 7 A7 7 0 1 0 24 21 A7 7 0 1 0 24 7 M9 41 C11 30 17 26 24 26 C31 26 37 30 39 41',
        "web": 'M5 9 H43 V39 H5 Z M5 16 H43 M12 12 H13 M19 12 H20 M26 12 H27 M13 24 H35 M13 31 H29',
        "api": 'M8 12 H40 V36 H8 Z M15 19 H33 M15 26 H33 M15 32 H27 M3 24 H8 M40 24 H45',
        "server": 'M8 7 H40 V18 H8 Z M8 23 H40 V34 H8 Z M13 12 H15 M13 28 H15 M21 12 H35 M21 28 H35',
        "database": 'M8 10 C8 3 40 3 40 10 V36 C40 43 8 43 8 36 Z M8 10 C8 17 40 17 40 10 M8 23 C8 30 40 30 40 23',
        "phone": 'M15 4 H33 V44 H15 Z M21 9 H27 M22 39 H26',
        "shield": 'M24 4 L39 10 V21 C39 31 32 38 24 43 C16 38 9 31 9 21 V10 Z M16 23 L22 29 L33 17',
        "history": 'M8 12 H35 M8 12 L15 5 M8 12 L15 19 M40 24 A16 16 0 1 1 36 13 M24 15 V25 L31 29',
        "key": 'M28 9 A10 10 0 1 0 28 29 A10 10 0 1 0 28 9 M36 24 L44 32 L39 37 L35 33 L31 37',
        "lock": 'M12 21 H36 V42 H12 Z M17 21 V15 A7 7 0 0 1 31 15 V21 M24 29 V34',
        "layers": 'M24 5 L42 15 L24 25 L6 15 Z M6 24 L24 34 L42 24 M6 33 L24 43 L42 33',
    }
    add(f'<g transform="translate({x} {y}) scale({scale})" fill="none" stroke="{color}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="{shapes[kind]}"/></g>')

def node(x, y, w, kicker, title, subtitle, kind, accent, tint):
    rect(x, y, w, 76, 14, tint, "#DCE6DF", 1)
    circle(x+29, y+28, 17, "#FFFFFF")
    icon(kind, x+13, y+12, accent, .66)
    txt(x+55, y+23, kicker.upper(), 9.5, PALETTE["muted"], 800, spacing=1.1)
    txt(x+55, y+47, title, 17.2, accent, 760)
    txt(x+55, y+65, subtitle, 10.8, PALETTE["muted"], 550)

def principle(x, y, num, title, sub, accent):
    circle(x+13, y+8, 12, accent)
    txt(x+13, y+12, num, 9.5, "#FFFFFF", 800, "middle")
    txt(x+34, y+12, title, 13.4, PALETTE["ink"], 760)
    txt(x+34, y+34, sub, 11.4, PALETTE["muted"], 500)

add(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
add('<defs>')
add(f'<linearGradient id="background" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{PALETTE["bg"]}"/><stop offset="1" stop-color="#EAF0EB"/></linearGradient>')
add('<linearGradient id="hero" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#F4F8F4"/></linearGradient>')
add('<filter id="shadow" x="-15%" y="-20%" width="130%" height="150%"><feGaussianBlur in="SourceAlpha" stdDeviation="8"/><feOffset dy="3"/><feComponentTransfer><feFuncA type="linear" slope=".085"/></feComponentTransfer><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>')
add('<marker id="arrow" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0 0 L6 3 L0 6" fill="none" stroke="#8EA69B" stroke-width="1.5"/></marker>')
add('</defs>')
rect(0, 0, W, H, 0, "url(#background)")
circle(1875, 90, 210, "#E5EDE6")
circle(25, 1045, 190, "#E7EDF1")

# Header
add(f'<image xlink:href="{data_uri(ASSETS / "rafeek-logo.png")}" x="56" y="27" width="198" height="68" preserveAspectRatio="xMidYMid meet"/>')
txt(292, 35, "DEPI  /  SOFTWARE TESTING CAPSTONE", 12, PALETTE["teal"], 800, spacing=1.8)
txt(290, 76, "System architecture & project roadmap", 35, PALETTE["ink"], 800)
txt(292, 104, "From daily observations to a clear, traceable care history", 16.5, PALETTE["muted"], 500)
pill(1450, 50, "OPTIONAL AI  •  BYOK", "#F8F0EB", PALETTE["clay"], "#EEDDD2", 12.5, 29, 13)
rect(1740, 20, 126, 92, 17, "#FFFFFF", "#DFE7E0", 1, 'filter="url(#shadow)"')
add(f'<image xlink:href="{data_uri(ASSETS / "depi-logo.png")}" x="1754" y="27" width="98" height="78" preserveAspectRatio="xMidYMid meet"/>')

# Workflow
section(58, 145, "Care workflow")
txt(1862, 145, "ONE RECORD  /  FIVE CLEAR STEPS", 11, PALETTE["muted"], 750, "end", 1.1)
workflow = [
    ("capture", "01", "CAPTURE", "Notes · mood · sleep · medication", PALETTE["teal"], "#EDF5F1"),
    ("validate", "02", "VALIDATE", "Identity · ownership · input rules", PALETTE["blue"], "#F0F4F9"),
    ("preserve", "03", "PRESERVE", "Original note · addenda · corrections", PALETTE["forest"], "#EFF5F0"),
    ("insight", "04", "UNDERSTAND", "Trends · safety cues · care context", PALETTE["clay"], "#F8F1EC"),
    ("review", "05", "REVIEW", "History · dose events · plan decisions", PALETTE["teal"], "#EEF5F4"),
]
x0, card_w, card_y, card_h, gap = 55, 340, 164, 111, 25
for i, (ic, num, title, desc, accent, tint) in enumerate(workflow):
    x = x0 + i*(card_w+gap)
    rect(x, card_y, card_w, card_h, 17, "#FFFFFF", "#E0E8E1", 1, 'filter="url(#shadow)"')
    rect(x, card_y, 5, card_h, 2.5, accent)
    circle(x+43, card_y+43, 25, tint)
    icon(ic, x+23, card_y+23, accent, .83)
    txt(x+82, card_y+36, f"{num}  /  {title}", 18, accent, 800)
    txt(x+82, card_y+67, desc, 12.1, PALETTE["muted"], 550)
    txt(x+82, card_y+88, ["Capture what happened", "Check before saving", "Keep the full history", "Surface review signals", "Support caregiver action"][i], 10.8, PALETTE["muted"], 450)
    if i < 4:
        rule(x+card_w+4, card_y+56, x+card_w+gap-5, card_y+56, "#8EA69B", 2.4, arrow=True)

# Architecture: two deliberately separate client paths
rect(45, 293, 1830, 265, 23, "#FFFFFF", "#DCE6DE", 1, 'filter="url(#shadow)"')
section(72, 321, "System architecture")
txt(1846, 321, "WEB = API-BACKED  •  ANDROID = STANDALONE LOCAL-FIRST", 10.8, PALETTE["muted"], 750, "end", .75)

# Web lane
node(80, 345, 155, "ACTOR", "Caregiver", "Browser session", "person", PALETTE["forest"], "#F3F7F3")
node(255, 345, 190, "WEB CLIENT", "React 18", "EN/AR · RTL UI", "web", PALETTE["teal"], "#EFF6F2")
node(465, 345, 155, "INTERFACE", "REST API", "HTTPS · JSON", "api", PALETTE["blue"], "#F1F5FA")
node(640, 345, 320, "APPLICATION", "Spring Boot 3.3", "Java 21 · security · domain services", "server", PALETTE["forest"], "#EFF5F0")
node(980, 345, 300, "PERSISTENCE", "PostgreSQL", "Spring Data JPA · Flyway", "database", PALETTE["blue"], "#F1F5FA")
for a, b in [(235,255),(445,465),(620,640),(960,980)]:
    rule(a+3, 383, b-5, 383, "#8EA69B", 2.3, arrow=True)

# Android lane (separate)
rect(80, 443, 1200, 83, 14, "#F5F7FA", "#E1E7EE", 1)
pill(96, 455, "ANDROID  /  LOCAL-FIRST", "#E9EFF6", PALETTE["blue"], "#D8E2ED", 10.5, 24, 9)
txt(98, 507, "STANDALONE APP", 10.2, PALETTE["muted"], 800, spacing=1.0)
rect(305, 455, 263, 59, 11, "#FFFFFF", "#DFE6ED", 1)
icon("phone", 318, 462, PALETTE["blue"], .55)
txt(354, 478, "Kotlin 2.0", 15, PALETTE["blue"], 760)
txt(354, 498, "Jetpack Compose", 11.2, PALETTE["muted"], 500)
rule(571, 484, 600, 484, "#8EA1B7", 2.1, arrow=True)
rect(606, 455, 250, 59, 11, "#FFFFFF", "#DFE6ED", 1)
icon("database", 620, 462, PALETTE["forest"], .55)
txt(657, 478, "Room database", 14.5, PALETTE["forest"], 760)
txt(657, 498, "On-device · per-account", 11.2, PALETTE["muted"], 500)
txt(882, 480, "Separate application — no Spring Boot web API dependency", 12.2, PALETTE["muted"], 650)
txt(882, 501, "Accounts, notes and plans stay in local device storage", 11.2, PALETTE["muted"], 450)

# Trust and integrity panel
rect(1310, 343, 530, 183, 16, "#F8FAF8", "#E3EAE4", 1)
section(1332, 368, "Trust & data integrity")
trust = [
    ("key", "JWT-derived identity", "Caregiver ownership is enforced by the backend", PALETTE["teal"]),
    ("lock", "Retry-safe writes", "Idempotency keys prevent duplicate submissions", PALETTE["blue"]),
    ("history", "Append-only records", "Corrections remain traceable audit events", PALETTE["forest"]),
]
for i, (ic, title, desc, accent) in enumerate(trust):
    yy = 397 + i*43
    icon(ic, 1332, yy-12, accent, .48)
    txt(1364, yy+2, title, 12.6, PALETTE["ink"], 760)
    txt(1364, yy+19, desc, 10.3, PALETTE["muted"], 500)

# Technology stack
section(58, 587, "Technology stack")
txt(1862, 587, "THE IMPLEMENTATION TOOLKIT", 10.8, PALETTE["muted"], 750, "end", .9)
tech_cards = [
    {
        "x":55, "title":"BACKEND & DOMAIN", "accent":PALETTE["forest"], "icon":"server",
        "sub":"Secure REST services and persistence",
        "chips":["Java 21","Spring Boot 3.3.4","Spring Security","JWT / JJWT","Spring Data JPA","Hibernate","Flyway","Maven","REST / JSON"]
    },
    {
        "x":510, "title":"WEB EXPERIENCE", "accent":PALETTE["teal"], "icon":"web",
        "sub":"Bilingual browser application",
        "chips":["React 18.3","TypeScript 5.6","Vite 5.4","React Router 6","Vitest 2.1","Testing Library","axe-core","English + Arabic","RTL + bidi"]
    },
    {
        "x":965, "title":"ANDROID NATIVE", "accent":PALETTE["blue"], "icon":"phone",
        "sub":"Local-first Kotlin application",
        "chips":["Kotlin 2.0.21","Jetpack Compose","Room","DataStore","Retrofit","kotlinx.serialization","Gradle","AGP 8.7.3","Android Keystore"]
    },
    {
        "x":1420, "title":"DATA & VERIFICATION", "accent":PALETTE["clay"], "icon":"layers",
        "sub":"Storage, test frameworks and API checks",
        "chips":["PostgreSQL","Supabase","Docker","JUnit 5","Spring Boot Test","JaCoCo","Postman","Selenium","Compose UI tests"]
    },
]
for c in tech_cards:
    x = c["x"]
    rect(x, 605, 445, 185, 17, "#FFFFFF", "#DEE7E0", 1, 'filter="url(#shadow)"')
    rect(x, 605, 445, 5, 2.5, c["accent"])
    circle(x+34, 641, 18, "#F1F5F1")
    icon(c["icon"], x+20, 627, c["accent"], .58)
    txt(x+64, 639, c["title"], 14.2, c["accent"], 820, spacing=.85)
    txt(x+22, 666, c["sub"], 11.7, PALETTE["muted"], 500)
    wrapped_pills(x+22, 680, 401, c["chips"], fs=11.4, h=25, gap_x=6, gap_y=6, pad=8)

# Engineering principles, timeline and outcomes
rect(55, 810, 900, 214, 18, "#FFFFFF", "#DEE7E0", 1)
section(78, 840, "Engineering principles")
pill(778, 820, "SAFETY BY DESIGN", "#EFF5F0", PALETTE["forest"], "#E0E9E1", 9.8, 22, 8)
principles = [
    ("01","Append-only history","Original notes are never silently overwritten",PALETTE["forest"]),
    ("02","Verified ownership","JWT identity scopes every caregiver resource",PALETTE["teal"]),
    ("03","Retry-safe writes","Idempotency protects repeated submissions",PALETTE["blue"]),
    ("04","Bilingual by design","English + Arabic, RTL and mixed-direction text",PALETTE["clay"]),
    ("05","Deterministic safety","Backend signals remain authoritative",PALETTE["gold"]),
    ("06","Local data isolation","Android keeps data in per-account stores",PALETTE["teal"]),
]
positions = [(80,866),(365,866),(650,866),(80,940),(365,940),(650,940)]
for (num,title,sub,accent),(x,y) in zip(principles, positions):
    principle(x, y, num, title, sub, accent)

rect(975, 810, 505, 214, 18, "#FFFFFF", "#DEE7E0", 1)
section(999, 840, "Delivery milestones")
milestones = [
    ("17 NOV 2026","API hardening","Android demo release line",PALETTE["forest"]),
    ("18 NOV 2026","Android demo","Standalone · local-first",PALETTE["teal"]),
    ("19 NOV 2026","Rebrand + test audit","Defect fixes and project docs",PALETTE["clay"]),
]
for i,(date,title,sub,accent) in enumerate(milestones):
    y = 870 + i*48
    circle(1008, y-3, 5, accent)
    txt(1024, y, date, 10.4, accent, 800, spacing=.45)
    txt(1166, y, title, 12.2, PALETTE["ink"], 760)
    txt(1166, y+17, sub, 10.3, PALETTE["muted"], 500)
    if i < 2:
        rule(1008, y+7, 1008, y+38, "#DCE5DE", 1.3)

rect(1500, 810, 365, 214, 18, "#FFFFFF", "#DEE7E0", 1)
section(1524, 840, "Project outcomes")
outcomes = ["Web application","Android APK","REST API + schema","Test-case report","Defect report","UML + tech docs"]
for i, value in enumerate(outcomes):
    col = i % 2
    row = i // 2
    x = 1524 + col*164
    y = 864 + row*43
    pill(x, y, value, "#F1F5F1", PALETTE["forest"], "#E0E9E1", 10.1, 27, 8)

# Footer
rule(58, 1042, 1862, 1042, "#D7E1D9", 1.2)
txt(60, 1065, "DEPI SOFTWARE TESTING CAPSTONE  •  2026", 9.7, PALETTE["muted"], 750, spacing=.85)
txt(1860, 1065, "Care-support documentation — not a diagnostic or medical-monitoring system.", 10, PALETTE["muted"], 650, "end")
add("</svg>")

svg_text = "".join(parts)
svg_path = ROOT / "rafeek-system-roadmap.svg"
svg_path.write_text(svg_text, encoding="utf-8")
png_path = ROOT / "rafeek-system-roadmap.png"
pdf_path = ROOT / "rafeek-system-roadmap.pdf"
cairosvg.svg2png(bytestring=svg_text.encode(), write_to=str(png_path), output_width=3840, output_height=2160)
cairosvg.svg2pdf(bytestring=svg_text.encode(), write_to=str(pdf_path), output_width=960, output_height=540)

# Self-contained HTML: vector remains crisp at any screen size and prints as a landscape sheet.
rafeek_logo = data_uri(ASSETS / "rafeek-logo.png")
depi_logo = data_uri(ASSETS / "depi-logo.png")
html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="Rafeek system architecture and project roadmap — DEPI Software Testing capstone.">
<title>Rafeek — System Architecture & Project Roadmap</title>
<style>
:root {{ color-scheme: light; --ink:#192c2a; --muted:#60716d; --green:#204e40; }}
* {{ box-sizing:border-box; }}
html,body {{ margin:0; min-height:100%; background:#e9efea; color:var(--ink); font-family:Inter,ui-sans-serif,system-ui,-apple-system,"Segoe UI",Arial,sans-serif; }}
.toolbar {{ position:sticky; top:0; z-index:2; display:flex; align-items:center; justify-content:space-between; gap:1rem; padding:12px clamp(16px,3vw,40px); background:rgba(247,249,247,.94); border-bottom:1px solid #dce5de; backdrop-filter:blur(12px); }}
.brand {{ display:flex; align-items:center; gap:14px; min-width:0; }}
.brand img {{ width:104px; height:36px; object-fit:contain; }}
.brand span {{ font-size:13px; font-weight:650; letter-spacing:.02em; color:#52635e; }}
.actions {{ display:flex; gap:8px; }}
.actions a,.actions button {{ appearance:none; border:1px solid #d8e2da; background:#fff; color:#24483b; border-radius:999px; padding:9px 14px; font:inherit; font-size:12px; font-weight:650; text-decoration:none; cursor:pointer; }}
.actions button {{ background:#204e40; color:#fff; border-color:#204e40; }}
main {{ padding:clamp(12px,2.5vw,36px); display:flex; justify-content:center; }}
.sheet {{ width:min(100%,1800px); background:#f2f5f1; box-shadow:0 22px 70px rgba(23,59,52,.14); border:1px solid #dbe5dd; }}
.sheet svg {{ display:block; width:100%; height:auto; }}
@media(max-width:700px) {{ .toolbar {{ padding:10px 12px; }} .brand img {{ width:78px; }} .brand span {{ font-size:11px; }} .actions a {{ display:none; }} main {{ padding:8px; }} }}
@media print {{
 @page {{ size:landscape; margin:0; }}
 html,body {{ width:100%; height:100%; background:#fff; }}
 .toolbar {{ display:none !important; }}
 main {{ padding:0; display:block; }}
 .sheet {{ width:100vw; height:56.25vw; max-height:100vh; border:0; box-shadow:none; }}
 .sheet svg {{ width:100%; height:100%; }}
}}
</style>
</head>
<body>
<header class="toolbar">
 <div class="brand"><img src="{rafeek_logo}" alt="Rafeek"><span>System architecture &amp; project roadmap</span></div>
 <nav class="actions" aria-label="Document actions">
  <a href="rafeek-system-roadmap.svg" download>Vector source</a>
  <button type="button" onclick="window.print()">Print / Save PDF</button>
 </nav>
</header>
<main>
 <div class="sheet" role="img" aria-label="Rafeek architecture, workflow, technology stack, engineering principles, milestones and project outcomes">
 {svg_text}
 </div>
</main>
</body>
</html>
'''
html_path = ROOT / "rafeek-system-roadmap.html"
html_path.write_text(html, encoding="utf-8")

# Single-slide 16:9 PowerPoint export; use the 4K raster for dependable rendering.
prs = Presentation()
prs.slide_width = Inches(13.333333)
prs.slide_height = Inches(7.5)
slide = prs.slides.add_slide(prs.slide_layouts[6])
slide.shapes.add_picture(str(png_path), 0, 0, width=prs.slide_width, height=prs.slide_height)
pptx_path = ROOT / "rafeek-system-roadmap.pptx"
prs.save(pptx_path)

print("Created", html_path)
print("Created", svg_path)
print("Created", png_path)
print("Created", pdf_path)
print("Created", pptx_path)
