# Rafeek DEPI Presentation — 14-Slide Revision

**Working deck:** 14 slides · 16:9 · 23:15 slide timings
**Working branch:** main

## Deliverables

| File | Purpose |
|---|---|
| docs/pitch/rafeek-pitch-deck.pptx | Editable 14-slide PowerPoint |
| docs/pitch/rafeek-pitch-deck.pdf | 14-page PDF export |
| docs/pitch/rafeek-pitch-deck-compressed.pdf | Compressed 14-page PDF |
| docs/pitch/rafeek-pitch-deck.html | Browser slideshow |
| docs/pitch/speaking-script-egyptian-arabic-final.md | Master script in natural Egyptian Arabic; includes full run-of-show, spoken lines, transitions and screen actions |
| docs/pitch/presenter-scripts/alaa.md | Alaa's script and screen-operator runbook |
| docs/pitch/presenter-scripts/mahmoud.md | Mahmoud's individual script |
| docs/pitch/presenter-scripts/ebrahim.md | Ebrahim's individual script |
| docs/pitch/presenter-scripts/mohamed.md | Mohamed's individual script |
| docs/pitch/presenter-notes.md | Technical notes and supporting cues |
| docs/pitch/restructure_first_pass.py | Rebuilds the 14-slide deck from the historical 20-slide source and omits the JUnit database-integration demo |
| docs/pitch/build_revised_html.py | Generates 14 HTML slides and JPG assets from the current 14-page PDF |

**Legacy files:** `build_chapter.py`, `build_opening.py`, `update_chapter_docs.py`, `update_chapter_html.py`, `update_opening_html.py`, and the older speaking-script variants are retained for historical reference only. Do not run them or treat them as the current presentation source.

## Current structure

- Slides 1–2: original cover and team slides retained; Alaa is the only speaker on slide 2 and introduces all four team members and their responsibilities.
- Slide 3: problem.
- Slide 4: solution workflow and capability summary; Mahmoud narrates while Alaa operates a short web-app preview.
- Slide 5: technology stack and application architecture.
- Slide 6: combined OOP design and six-step daily-note workflow, with the Java class diagram inset. Full-size diagram remains ready for Q&A.
- Slide 7: PostgreSQL ERD.
- Slide 8: testing approach.
- Before slide 9: open the formal test-case report, show its cover and TC-KEY-006 on PDF page 6 (printed footer Page 5 of 61).
- Slide 9: representative JUnit logic method for pain-threshold boundary values. The terminal command runs the containing JUnit test class.
- Slide 10: three Postman requests: registration, recipient creation and rejection of a blank recipient name.
- Slide 11: current-app Java Selenium cases TC-AUTH-003 and TC-AUTH-004 — create a synthetic caregiver account and verify HTTP 201 / workspace access, then resubmit the same email and verify HTTP 422 DUPLICATE_EMAIL plus the user-facing sign-in guidance. The slide screenshot is from the passing duplicate-rejection run.
- Slide 12: 14-item defect register; show DEF-004 on page 3 of the defects PDF. Mohamed is the sole speaker for the entire slide, covering the report, DEF-004 root cause, fix and verification.
- Slide 13: full web-app walkthrough; Alaa is the sole speaker and operates the screen.
- Slide 14: closing.

## Roles and screen control

- Alaa: presentation lead and **only screen operator**; Slides 1–2, GitHub tour, OOP/workflow (6), ERD (7), Postman (10), full web-app narration and operation (13), and closing (14).
- Mahmoud: problem (3), solution / preview (4), testing approach (8), Selenium (11).
- Ebrahim: technology and architecture (5) and Key Test Cases PDF narration.
- Mohamed: JUnit logic (9), entire defect-report slide including DEF-004 (12).
- Slide 2 has Alaa as its only speaker; he introduces the whole team in one continuous turn. Slide 12 has Mohamed as its only speaker. No slide is shared by multiple narrators.
- No teammate switches windows or shares a separate screen.

## Runtime and screen sequence

The PowerPoint slide timings total 23:15. The GitHub tour and formal test-case PDF add about 1:30; short window switches bring the expected presentation to about 25:15, before Q&A. The product preview is included in slide 4; the defects PDF walkthrough is included in slide 12.

The exact sequence is: PowerPoint slides 1–2 (Alaa speaks throughout) → GitHub repository → Slide 3 (Mahmoud) → Slide 4 and short web-app preview (Mahmoud narrates, Alaa operates) → Slide 5 (Ebrahim) → Slides 6–7 (Alaa) → Slide 8 (Mahmoud) → test-case PDF (Ebrahim) → Slide 9 (Mohamed) → Slide 10 Postman (Alaa) → Slide 11 Selenium (Mahmoud) → Slide 12 with defects PDF (Mohamed alone) → Slide 13 full web-app demo (Alaa narrates and operates) → Slide 14 (Alaa).

## Evidence and demo safety

- The deck intentionally contains no aggregate 700-test total or JaCoCo coverage percentages. Do not reintroduce those claims in speech.
- Use synthetic caregivers, recipients and records only. Never show real care-recipient data, passwords, JWT tokens or provider keys.
- Run Postman only against a disposable database; set baseUrl to the backend origin without /api.
- The JUnit slide shows one representative method. Its Maven command runs the containing test class.
- Slide 12 demonstrates both successful signup (TC-AUTH-003) and duplicate-email rejection (TC-AUTH-004) in the current web app using Java Selenium + Maven/JUnit. It creates synthetic accounts in the preview's in-memory H2 database. The separate Java/Maven MT-14 suite and its 216-run report remain historical evidence from the pinned Task 9 revision; do not present that number as a current-app result.
- DEF-004 is a historical fixed defect. Explain the original failure and verified fix; do not stage the old HTTP 500.
- Keep safety cues framed as caregiver-review signals, not diagnosis or clinical validation.
- Android remains a standalone local-first Kotlin / Jetpack Compose / Room application, not an online client to Spring Boot.

## Rebuild

The committed PowerPoint is authoritative. The `Rebuild pitch exports` GitHub Actions workflow runs whenever the PPTX or HTML export builder changes. It validates 14 slides, regenerates both PDF variants, then generates the 14-slide HTML slideshow and JPGs under `docs/pitch/assets/slideshow-14/`.

Run from the repository root on this branch:

    python3 docs/pitch/restructure_first_pass.py
    rm -f docs/pitch/rafeek-pitch-deck.pdf
    soffice --headless --convert-to pdf --outdir docs/pitch docs/pitch/rafeek-pitch-deck.pptx
    gs -sDEVICE=pdfwrite -dCompatibilityLevel=1.5 -dPDFSETTINGS=/ebook -dNOPAUSE -dQUIET -dBATCH -sOutputFile=docs/pitch/rafeek-pitch-deck-compressed.pdf docs/pitch/rafeek-pitch-deck.pdf
    python3 docs/pitch/build_revised_html.py

The deck builder reads the original 20-slide deck from the historical Git commit, applies the merge/removal rules and refreshes page counters. The HTML slideshow renders the current PDF pages as images for a faithful browser display.

**Export rule:** the editable PowerPoint is the source of truth. Regenerate both PDFs and the browser slideshow from the 14-slide PowerPoint after every slide change.
