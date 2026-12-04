# Rafeek DEPI Presentation — 15-Slide Revision

**Working deck:** 15 slides · 16:9 · 25:00 slide timings
**Working branch:** docs/depi-20-slide-revision

## Deliverables

| File | Purpose |
|---|---|
| docs/pitch/rafeek-pitch-deck.pptx | Editable 15-slide PowerPoint |
| docs/pitch/rafeek-pitch-deck.pdf | 15-page PDF export |
| docs/pitch/rafeek-pitch-deck-compressed.pdf | Compressed 15-page PDF |
| docs/pitch/rafeek-pitch-deck.html | Browser slideshow |
| docs/pitch/speaking-script-egyptian-arabic-final.md | Master script in natural Egyptian Arabic; includes full run-of-show, spoken lines, transitions and screen actions |
| docs/pitch/presenter-scripts/alaa.md | Alaa's script and screen-operator runbook |
| docs/pitch/presenter-scripts/mahmoud.md | Mahmoud's individual script |
| docs/pitch/presenter-scripts/ebrahim.md | Ebrahim's individual script |
| docs/pitch/presenter-scripts/mohamed.md | Mohamed's individual script |
| docs/pitch/presenter-notes.md | Technical notes and supporting cues |
| docs/pitch/restructure_first_pass.py | Rebuilds the 15-slide deck from the historical 20-slide source |
| docs/pitch/build_revised_html.py | Generates the HTML slideshow from the current PDF |

## Current structure

- Slides 1–2: original cover and team slides retained; team members introduce their responsibilities briefly on slide 2.
- Slide 3: problem.
- Slide 4: solution workflow and capability summary; Alaa gives a short web-app preview here.
- Slide 5: technology stack and application architecture.
- Slide 6: combined OOP design and six-step daily-note workflow, with the Java class diagram inset. Full-size diagram remains ready for Q&A.
- Slide 7: PostgreSQL ERD.
- Slide 8: testing approach.
- Before slide 9: open the formal test-case report, show its cover and TC-KEY-006 on PDF page 6 (printed footer Page 5 of 61).
- Slide 9: representative JUnit logic method for pain-threshold boundary values. The terminal command runs the containing JUnit test class.
- Slide 10: simpler JUnit persistence example, CaregiverRepositoryTest.saveAndFindRoundtrip(). It saves a caregiver, clears the persistence context, retrieves by normalized email and confirms the same ID. The command runs the containing test class.
- Slide 11: three Postman requests: registration, recipient creation and rejection of a blank recipient name.
- Slide 12: Selenium MT-14 safe-retry scenario against the pinned Task 9 application revision; its recorded 216-run evidence is historical.
- Slide 13: 14-item defect register; show DEF-004 on page 3 of the defects PDF. Mahmoud introduces the report and Mohamed explains the backend fix.
- Slide 14: full web-app walkthrough; Alaa operates the screen and Mahmoud narrates.
- Slide 15: closing.

## Roles and screen control

- Alaa: presentation lead and **only screen operator**; slides 1–4, Postman (11), closing (15), opens every external window and drives the final web-app demo.
- Mahmoud: technology (5), testing approach (8), Selenium (12), defect-report walkthrough (13), web-app demo narration (14).
- Ebrahim: OOP/workflow (6), simple database integration test (10).
- Mohamed: ERD (7), JUnit logic test (9), technical explanation of DEF-004 (13).
- All four introduce their role briefly on slide 2. No teammate switches windows or shares a separate screen.

## Runtime and screen sequence

The PowerPoint slide timings total 25:00. The GitHub tour and formal test-case PDF add about 1:30; short window switches bring the expected presentation to about 27:00, before Q&A. The product preview is included in slide 4; the defects PDF walkthrough is included in slide 13.

The exact sequence is: PowerPoint slides 1–2 → GitHub repository → slides 3–4 → short web-app preview → slides 5–8 → test-case PDF → slides 9–10 with Terminal runs → slide 11 Postman → slide 12 Selenium → slide 13 with defects PDF → slide 14 full web-app demo → slide 15.

## Evidence and demo safety

- The deck intentionally contains no aggregate 700-test total or JaCoCo coverage percentages. Do not reintroduce those claims in speech.
- Use synthetic caregivers, recipients and records only. Never show real care-recipient data, passwords, JWT tokens or provider keys.
- Run Postman only against a disposable database; set baseUrl to the backend origin without /api.
- JUnit slides show one representative method each. Their Maven commands run the containing test classes.
- Selenium MT-14 and the recorded 216-run report use a pinned earlier Task 9 application revision, not the current connected web app. Keep this distinction explicit.
- DEF-004 is a historical fixed defect. Explain the original failure and verified fix; do not stage the old HTTP 500.
- Keep safety cues framed as caregiver-review signals, not diagnosis or clinical validation.
- Android remains a standalone local-first Kotlin / Jetpack Compose / Room application, not an online client to Spring Boot.

## Rebuild

Run from the repository root on this branch:

    python3 docs/pitch/restructure_first_pass.py
    soffice --headless --convert-to pdf --outdir docs/pitch docs/pitch/rafeek-pitch-deck.pptx
    python3 docs/pitch/build_revised_html.py

The deck builder reads the original 20-slide deck from the historical Git commit, applies the merge/removal rules and refreshes page counters. The HTML slideshow renders the current PDF pages as images for a faithful browser display.
