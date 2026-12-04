# Rafeek DEPI Presentation — 15-Slide Revision

**Working deck:** 15 slides · 16:9 · 25:00 planned runtime
**Base:** historical 20-slide presentation at commit 644f3059f61acd081fb3f93e016e500b0f077d3a
**Working branch:** docs/depi-20-slide-revision

## Deliverables

| File | Purpose |
|---|---|
| docs/pitch/rafeek-pitch-deck.pptx | Editable 15-slide PowerPoint |
| docs/pitch/rafeek-pitch-deck.pdf | 15-page PDF export |
| docs/pitch/rafeek-pitch-deck-compressed.pdf | Compressed 15-page PDF |
| docs/pitch/rafeek-pitch-deck.html | Browser slideshow matching the PDF render |
| docs/pitch/speaking-script.md | 15-slide script and timings |
| docs/pitch/presenter-notes.md | 15-slide run of show and detailed demo cues |
| docs/pitch/restructure_first_pass.py | Rebuilds the 15-slide deck from the historical 20-slide source |
| docs/pitch/build_revised_html.py | Generates the HTML slideshow from the current PDF |

## Current structure

- Slides 1–2: original cover and team slides retained; only page counters now end in /15.
- Slide 3: problem.
- Slide 4: combines solution workflow and core capabilities.
- Slide 5: combines technology stack and application architecture.
- Slide 6: combines the six-step daily-note workflow with the Java class diagram inset; covers encapsulation, inheritance, abstraction, controller/service/repository/audit responsibilities, safe retry and traceable correction. The full-size [class diagram backup](assets/backend-class-diagram.png) is ready for Q&A.
- Slide 7: PostgreSQL ERD. The former database-overview slide is removed. The ERD focuses on the core ownership, correction and medication relationships.
- Slide 8: testing approach, moved to sit directly before the live demos.
- Slides 9–10 show one representative JUnit test unit each (boundary-value logic and persist/reload integration), not full test files. Alaa drives the shared screen; Mohamed and Ebrahim narrate. The live Maven commands run the containing JUnit 5 test classes.
- Slide 13: defect register and report walkthrough.
- Slide 14: connected web application demo.
- Slide 15: closing.
- The old aggregate quality-results slide (700 / JaCoCo) remains omitted.

## Timing

| # | Slide | Presenter | Time |
|---:|---|---|---:|
| 1 | Cover | Alaa | 0:30 |
| 2 | Team & supervision | Alaa | 1:15 |
| 3 | Problem | Alaa | 1:00 |
| 4 | Solution & capabilities | Alaa | 1:30 |
| 5 | Tech stack & architecture | Mahmoud | 1:15 |
| 6 | OOP design & daily-note workflow | Ebrahim | 2:30 |
| 7 | PostgreSQL ERD | Mohamed | 1:15 |
| 8 | Testing approach | Mahmoud | 1:15 |
| 9 | JUnit logic | Mohamed | 1:45 |
| 10 | JUnit integration | Ebrahim | 1:45 |
| 11 | Postman | Alaa | 2:15 |
| 12 | Selenium | Mahmoud | 2:00 |
| 13 | Defects | Mahmoud | 2:00 |
| 14 | Live web app | Alaa | 4:15 |
| 15 | Closing | Alaa | 0:30 |
| | **Total** | | **25:00** |

Q&A is not included in the planned runtime. The speaker transition is Mahmoud → Ebrahim → Mohamed → Mahmoud across slides 5–8.

## Evidence and demo safety

- The deck intentionally contains no 700-test total or JaCoCo coverage percentages.
- The saved Selenium 216-pass result belongs to a pinned earlier revision; do not call it a fresh current-branch run.
- DEF-004 is a historical fixed defect. Explain it; do not stage the old HTTP 500.
- Use synthetic data only. Never show real care-recipient data, passwords, JWT tokens or provider keys.
- Keep safety cues framed as caregiver-review signals, not diagnosis or clinical validation.
- Android remains a standalone local-first Kotlin / Jetpack Compose / Room application, not an online client to Spring Boot.

## Rebuild

Run from the repository root on this branch:

    python3 docs/pitch/restructure_first_pass.py
    soffice --headless --convert-to pdf --outdir docs/pitch docs/pitch/rafeek-pitch-deck.pptx
    python3 docs/pitch/build_revised_html.py

The deck builder reads the original 20-slide deck from the historical Git commit, applies the merge/removal rules and refreshes page counters. The HTML slideshow renders the current PDF pages as images for a faithful browser display.

## Next editing stage

This is still an editable working revision. Continue applying the remaining requested corrections to this branch; the original 20-slide source remains preserved in Git history.
