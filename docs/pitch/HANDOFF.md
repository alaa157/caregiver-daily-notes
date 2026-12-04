# Rafeek DEPI Presentation — First Restructure Handoff

**Working deck:** 17 slides · 16:9 · 27:15 planned runtime
**Base:** historical 20-slide presentation at commit 644f3059f61acd081fb3f93e016e500b0f077d3a
**Working branch:** docs/depi-20-slide-revision

## Deliverables

| File | Purpose |
|---|---|
| docs/pitch/rafeek-pitch-deck.pptx | Editable PowerPoint, 17 slides |
| docs/pitch/rafeek-pitch-deck.pdf | 17-page PDF export |
| docs/pitch/rafeek-pitch-deck-compressed.pdf | Compressed 17-page PDF |
| docs/pitch/rafeek-pitch-deck.html | Browser slideshow matching the PDF render |
| docs/pitch/speaking-script.md | 17-slide script and timings |
| docs/pitch/presenter-notes.md | 17-slide run of show and detailed demo cues |
| docs/pitch/restructure_first_pass.py | Rebuilds the 17-slide deck from the historical 20-slide source commit |
| docs/pitch/build_revised_html.py | Generates the HTML slideshow from the current PDF |

## Requested first-pass structure

- Slides 1–2: retained from the previous 20-slide deck. The visual and textual content is unchanged; the footer denominator is updated to 17.
- Slide 3: original problem slide retained.
- Slide 4: combines the old solution and capability slides. The four-stage RECORD → PRESERVE → RETRIEVE → HAND OVER process is retained, and the six capabilities are grouped into Daily Record, Bilingual Care, and History & Safety.
- Slide 5: combines the old technology-stack and application-architecture slides. It shows the React web client → REST API / JWT → Java 21 / Spring Boot → PostgreSQL / Flyway path, the main backend libraries, and the separate Kotlin / Compose / Room application.
- Slides 6–10: previous slides 8–12 retained in order.
- Previous slide 13 (aggregate quality results with 700 / JaCoCo) removed, matching the earlier direction.
- Slides 11–17: previous slides 14–20 retained in order.

## Timing

| # | Slide | Presenter | Time |
|---:|---|---|---:|
| 1 | Cover | Alaa | 0:30 |
| 2 | Team & supervision | Alaa | 1:15 |
| 3 | Problem | Alaa | 1:00 |
| 4 | Solution & capabilities | Alaa | 1:30 |
| 5 | Tech stack & architecture | Mahmoud | 1:15 |
| 6 | Testing approach | Mahmoud | 1:15 |
| 7 | Java class diagram | Ebrahim | 1:30 |
| 8 | Daily-note workflow | Ebrahim | 2:30 |
| 9 | Database overview | Mohamed | 0:45 |
| 10 | PostgreSQL ERD | Mohamed | 1:15 |
| 11 | JUnit logic | Mohamed | 1:45 |
| 12 | JUnit integration | Ebrahim | 1:45 |
| 13 | Postman | Alaa | 2:15 |
| 14 | Selenium | Mahmoud | 2:00 |
| 15 | Defects | Mahmoud | 2:00 |
| 16 | Live web app | Alaa | 4:15 |
| 17 | Closing | Alaa | 0:30 |
| | **Total** | | **27:15** |

Q&A is not included in the planned runtime.

## Evidence / presentation integrity

- The aggregate quality-results slide has been removed. Do not reintroduce the 700 total or JaCoCo coverage figures in this revision.
- The technology slide retains Java 21, Spring Boot 3.3.4, Spring Security/JWT, Spring Data JPA/Hibernate, PostgreSQL/Flyway, Maven and JUnit 5. JaCoCo is not shown.
- The saved Selenium 216-pass result is tied to a pinned earlier revision. Do not call it a fresh current-branch run.
- DEF-004 is a historical fixed defect. Explain it; do not stage the old HTTP 500.
- Use synthetic data only.
- Android remains a standalone local-first Kotlin / Jetpack Compose / Room application, not an online client to Spring Boot.

## Rebuild

Run from the repository root on this branch:

    python3 docs/pitch/restructure_first_pass.py
    soffice --headless --convert-to pdf --outdir docs/pitch docs/pitch/rafeek-pitch-deck.pptx
    python3 docs/pitch/build_revised_html.py

The deck builder reads the original 20-slide deck directly from the branch's historical Git commit, applies the merge/removal rules and refreshes page counters. The HTML slideshow renders the current PDF pages as images for a faithful browser display.

## Next editing stage

This is an initial structural pass. The rest of the deck after slide 5 remains in its old order and style. Continue by reviewing slides 6–17 and applying the remaining evidence/demo changes deliberately; do not replace the old visual system with a new template.
