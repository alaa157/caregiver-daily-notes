# Rafeek DEPI Presentation — Maintainer Handoff

**Last verified:** 3 December 2026
**Repository:** alaa157/caregiver-daily-notes
**Working directory used for this handoff:** `/root/workspace/wt-script`
**Branch:** docs/script-v2
**Current branch HEAD:** run `git log -1` and `git ls-remote origin refs/heads/docs/script-v2` to confirm the latest tip; do not rely on a hardcoded SHA.
**Previous merged presentation PR:** [#1131 — docs(pitch): add dedicated closing slide](https://github.com/alaa157/caregiver-daily-notes/pull/1131). The current script revision has no PR unless one is opened separately.

> This document replaces the earlier handoff. It describes the current 20-slide deck and its sources, not the original 15-slide deck or the former plan to add a continuation.

---

## 1. Current state at handoff

The repository contains a **20-slide DEPI Software Testing capstone presentation** for Rafeek (رفيق). The presentation now has a **30-minute, four-speaker run of show** that includes the live testing demonstrations and connected web application demo.

The current working branch for this revision is `docs/script-v2`. Slide 9 restores the Java class diagram and OOP overview, slide 10 gives the end-to-end system workflow, and the IDE/source-code walkthrough is removed. Final speaker split: Alaa 1–5, 13, 16, 19–20; Mahmoud 6–8, 17–18; Ebrahim 9–10, 15; Mohamed 11–12, 14.

### Current presentation flow

- **Slides 1–5 — Alaa:** opening, team and GitHub collaboration, problem/solution and core capabilities.
- **Slides 6–8 — Mahmoud Hewidy:** technology stack, connected application architecture and risk-led testing strategy.
- **Slides 9–10 — Ebrahim Ahmed:** Java class diagram and OOP overview, followed by the complete daily-note system workflow. Explain controller/service/repository/audit responsibilities, encapsulation, inheritance and abstraction. No IDE or source-code walkthrough.
- **Slides 11–12 — Mohamed Hemdan:** PostgreSQL database overview and ERD.
- **Slide 13 — Alaa:** quality evidence and the test-first/TDD approach.
- **Slides 14–15 — Mohamed / Ebrahim:** JUnit logic demo, then database integration demo.
- **Slide 16 — Alaa:** Postman desktop Collection Runner.
- **Slides 17–18 — Mahmoud:** Selenium browser demo and formal defects PDF walkthrough.
- **Slides 19–20 — Alaa:** connected web application demo and close.

The speaker split and slide timing are identical across the HTML deck, PowerPoint, presenter notes and English/Egyptian Arabic scripts. Total time remains 30:00.

### Important build/export state

The **HTML presentation, English and Egyptian Arabic scripts, and presenter notes are updated**. The PowerPoint was rebuilt from the current slide sources, and fresh full-size and compressed PDFs were exported. Both PDFs contain 20 pages. Slides 9–10 and 14–15 were rendered and visually checked after the code-walkthrough removal. A complete pixel-by-pixel review of every slide is still recommended before the event.

### GitHub / previous PR status

- PR #1128 — presentation opening: merged on 3 December 2026.
- PR #1131 — dedicated closing slide: merged on 3 December 2026.
- Current follow-up: `docs/script-v2`; no PR created for this revision yet.

Useful links:
- [Current class-diagram and system-overview presentation revision](https://github.com/alaa157/caregiver-daily-notes/tree/docs/script-v2)
- [Merged PR #1128 — presentation opening](https://github.com/alaa157/caregiver-daily-notes/pull/1128)
- [Merged PR #1131 — dedicated closing slide](https://github.com/alaa157/caregiver-daily-notes/pull/1131)
- [Main branch](https://github.com/alaa157/caregiver-daily-notes/tree/main)

## 2. Deliverables and source files

### Presentation outputs

| File | Purpose |
|---|---|
| docs/pitch/rafeek-pitch-deck.pptx | Editable 20-slide PowerPoint; primary presentation file |
| docs/pitch/rafeek-pitch-deck.pdf | Full-size 20-page PDF export |
| docs/pitch/rafeek-pitch-deck-compressed.pdf | Compressed 20-page PDF export |
| docs/pitch/rafeek-pitch-deck.html | Browser presentation with keyboard navigation and presenter-note overlay |
| docs/pitch/presenter-notes.md | Run of show, slide explanations, demo preparation and speaker guidance |
| docs/pitch/speaking-script.md | 30-minute spoken script for all 20 slides and four speakers |
| docs/pitch/HANDOFF.md | This maintainer handoff |

### Build/update sources

| File | Responsibility |
|---|---|
| docs/pitch/build_opening.py | Rebuilds PowerPoint slides 1–6 only; preserves later slides |
| docs/pitch/update_opening_html.py | Updates the first six HTML slides while preserving slides 7–20 |
| docs/pitch/build_chapter.py | Rebuilds PowerPoint slides 7–20; preserves the existing first six slides |
| docs/pitch/update_chapter_html.py | Replaces the HTML continuation slides 7–20; preserves the opening |
| docs/pitch/update_chapter_docs.py | Regenerates continuation presenter notes and speaking-script content for slides 7–20 |

**Source-of-truth rule:** make changes in the build/update scripts and the corresponding editable sources, then regenerate the deliverables. Do not hand-edit a generated PDF. If you make manual edits to generated notes or script sections, remember that rerunning update_chapter_docs.py can overwrite continuation sections; update its template as well.

### Assets and evidence files

| Path | Purpose |
|---|---|
| docs/pitch/assets/backend-class-diagram.puml | Editable PlantUML source for the simplified Java class diagram |
| docs/pitch/assets/backend-class-diagram.svg | Vector class diagram |
| docs/pitch/assets/backend-class-diagram.png | Retained engineering reference; not shown or explained in the presentation |
| docs/pitch/assets/backend-postgresql-erd.puml | Editable PlantUML source for the backend PostgreSQL ERD |
| docs/pitch/assets/backend-postgresql-erd.svg | Vector PostgreSQL ERD |
| docs/pitch/assets/backend-postgresql-erd.png | PowerPoint/HTML image used on slide 11 |
| docs/pitch/assets/closing-hero.png | Cropped slide-20 photo generated by build_chapter.py from brand-family-photo-2.png |
| docs/pitch/assets/defect-register.csv | 14-row defect register used on slide 18 |
| docs/pitch/assets/manual-test-checklist.csv | Manual regression test record; currently NOT RUN |
| docs/pitch/assets/depi-logo.png | Small DEPI logo used on the cover |
| docs/pitch/assets/logo-horizontal-en.png | Light-slide footer logo |
| docs/pitch/assets/logo-white.png | Dark-slide footer logo |
| docs/pitch/assets/symbol.png | Rafeek symbol asset |
| docs/pitch/assets/web-home.png | Web application screenshot asset |
| docs/pitch/assets/android-home.png | Android application screenshot asset |
| docs/pitch/assets/android-note-editor.png | Android application screenshot asset |
| docs/pitch/assets/brand-family-photo.png and brand-family-photo-2.png | Existing opening-slide image assets |

The HTML deck uses relative brand paths under **docs/brand/the-gather/** and presentation assets under **docs/pitch/assets/**. Preserve these relative paths.

---

## 3. Presentation story and audience

This is an **academic / technical DEPI Software Testing capstone presentation**, not an investor or startup pitch. The presentation introduces Rafeek, explains the architecture and database, then focuses on the project's testing approach, evidence, defects and a connected web workflow.

The main technical path to demonstrate is:

~~~text
React / TypeScript web client
        ↓
REST API
        ↓
Java 21 / Spring Boot backend
        ↓
PostgreSQL
~~~

The Android application is a separate, standalone, local-first Kotlin / Jetpack Compose application using Room. Do not depict it as another online client connected to the Spring backend in this presentation.

### Approved product framing

Describe Rafeek as a bilingual daily-care documentation and continuity platform. It helps caregivers capture daily observations, preserve original notes, append traceable corrections, retrieve recipient history and hand information over more clearly.

Do not describe Rafeek as a medical device, diagnosis system, treatment recommendation engine, clinically validated monitoring system or substitute for professional judgement. Deterministic safety cues are for caregiver review and are not diagnoses.

Use synthetic data only in slides, screenshots, sample records and live demonstrations. Do not put real caregiver, patient or care-recipient data in the deck, a test database or a screen recording.

---

## 4. Visual system and editing rules

The design follows the Rafeek “The Gather” brand: restrained editorial layouts, generous space, off-white surfaces and dark-green emphasis. Keep the new slides recognisably consistent with the existing opening.

### Palette

| Token | Hex | Use |
|---|---|---|
| Pine | #285B45 | Accent, section labels, key emphasis |
| Dark green | #1D4635 | Cover and dark slides |
| Clay | #C77F68 | Small highlights, numbers and accent rules |
| Light clay | #E0A08C | Accents on dark backgrounds |
| Ink | #213B32 | Main headings and primary text |
| Off-white | #FAFAF6 | Main light background |
| Muted | #59695F | Supporting text |
| Border | #DDE4D8 | Fine borders and dividers |
| Soft sage | #EEF2E8 | Alternate backgrounds and panels |
| White | #FFFFFF | Cards and contrast surfaces |

Typeface: **DM Sans** for the Latin presentation; Arabic should continue to use the existing compatible treatment. The slide canvas is 16:9.

### Layout rules

1. Keep one small uppercase kicker above a clear headline.
2. Use one central idea per slide; move explanation into presenter notes.
3. Maintain generous margins and consistent alignment.
4. Use cards only to group related information. Avoid dense paragraphs and tiny text.
5. Reserve dark green for intentional emphasis; most technical slides remain light.
6. Use clay sparingly for accents; do not turn it into a large text colour.
7. Keep the footer consistent: thin divider, Rafeek mark, section label and slide number.
8. Prefer diagrams simplified for a projector. Explain the relationships that matter, not every field.
9. Avoid decorative gradients, excessive iconography, new colours or unrelated stock imagery.
10. Review text wrapping and alignment at presentation size. Do not assume a text box that looks correct in source coordinates will render correctly in PowerPoint and PDF.

### Slides that are not to be casually redesigned

- Slides 1–6 are the approved opening. Do not replace or restyle them without a direct request.
- Slide 13 should preserve the new 2×2 evidence-grid concept. The user specifically rejected the old branch/instruction/method progress bars and visible dates.
- Slides 18–19 received deliberate alignment fixes. Review the rendered output before changing their geometry again.
- The Postman demonstration is in the Postman desktop UI, not a Newman terminal demonstration.

---

## 5. Thirty-minute slide-by-slide run of show

The planned **30:00** includes speaker handoffs and live tool interaction. Q&A should follow the timed presentation unless the event organiser has included it in the same slot.

| # | Slide | Speaker | Time | Purpose |
|---:|---|---|---:|---|
| 1 | Cover & introduction | Alaa Shehata | 0:30 | Introduce Rafeek and the DEPI capstone |
| 2 | Team, responsibilities & GitHub collaboration | Alaa Shehata | 1:15 | Credit the team and explain the shared GitHub workflow |
| 3 | The problem | Alaa Shehata | 1:00 | Fragmented observations and incomplete handovers |
| 4 | The solution | Alaa Shehata | 1:00 | Record, preserve, retrieve and hand over |
| 5 | Core capabilities | Alaa Shehata | 1:00 | Daily observations, bilingual support, history, corrections and medication tracking |
| 6 | Technology stack | Alaa Shehata | 1:00 | Connected web stack and standalone Android architecture |
| 7 | Application architecture | Alaa Shehata | 1:00 | Connected web path versus separate local-first Android app |
| 8 | Testing strategy | Alaa Shehata | 1:15 | Risk-led testing across JUnit, Postman and Selenium |
| 9 | Daily-note guarantees | Ebrahim Ahmed | 1:30 | Correct ownership, no duplicate saves and traceable history |
| 10 | End-to-end system workflow | Ebrahim Ahmed | 2:30 | Lost confirmation, safe retry, one saved note and separate correction |
| 11 | Database overview | Mohamed Hemdan | 0:45 | PostgreSQL, JPA/Hibernate, Flyway and integrity |
| 12 | PostgreSQL ERD | Mohamed Hemdan | 1:15 | Nine core tables and important ownership/history relationships |
| 13 | Quality results & TDD approach | Alaa Shehata | 1:30 | 700 backend tests, coverage and the test-first approach |
| 14 | JUnit logic live demo | Mohamed Hemdan | 1:45 | Run SafetySignalEvaluatorTest |
| 15 | JUnit database integration live demo | Ebrahim Ahmed | 1:45 | Run MedicationIntakeEventRepositoryTest |
| 16 | API live demo — Postman desktop | Alaa Shehata | 2:15 | Run the collection in desktop Collection Runner |
| 17 | Selenium live demo | Mahmoud Hewidy | 2:00 | Run the Java Selenium MT-14 scenario |
| 18 | Defect register & formal PDF report | Mahmoud Hewidy | 2:00 | Walk through the 14-finding defect report PDF |
| 19 | Connected web application demo | Alaa Shehata | 4:15 | Show note creation, history and separately traceable correction |
| 20 | Closing | Alaa Shehata | 0:30 | Deliver the product close and invite questions |

**Speaker allocation:** Alaa 13:15 · Mahmoud Hewidy 7:15 · Ebrahim Ahmed 5:45 · Mohamed Hemdan 3:45.

## 6. Slide content and presenter handoffs

### Slides 1–5 — Alaa: opening and project framing

**1. Cover & introduction**
Introduce Rafeek (رفيق) as a bilingual daily-care documentation and continuity platform.

**2. Team, responsibilities & GitHub collaboration**
Credit the four contributors:
- Alaa Shehata — Project Lead & Maintainer; architecture, integration, backend services, Android, testing strategy and release coordination.
- Ebrahim Ahmed — Backend Engineering; daily-notes API, validation, persistence and record-history behaviour.
- Mahmoud Hewidy — Frontend Engineering; React/TypeScript caregiver workflows, accessibility, Arabic RTL and browser testing.
- Mohamed Hemdan — Backend & Security; authentication, authorisation, care plans and audit logging.

Mention supervisor Mina Yonan, training partner GlobalKnowledge and official DEPI group code **ONL5_SWD6_S2**. Explain that GitHub was the shared development workspace: branches, pull requests, issues and reviews helped the team coordinate, track changes and stay on the same page.

**3. The problem**
Scattered observations, incomplete handovers and difficulty reconstructing a consistent history. Do not add invented prevalence statistics.

**4. The solution**
Record → preserve → retrieve → hand over. Original notes stay intact; corrections are traceable.

**5. Core capabilities**
Daily observations, Arabic and English, recipient history, traceable corrections, medication tracking and deterministic safety cues for caregiver review. Do not describe cues as diagnoses.

**6. Technology stack**
Java 21 / Spring Boot backend, Spring Security / JWT, JPA/Hibernate, PostgreSQL, Flyway, Maven, JUnit and JaCoCo. React/TypeScript is the connected web client. Kotlin/Jetpack Compose with Room is the separate local-first Android app.

### Slides 6–8 — Mahmoud Hewidy: technology, architecture and testing strategy

**6. Technology stack**
Explain Java/Spring Boot, Spring Security/JWT, JPA/Hibernate, PostgreSQL/Flyway, Maven/JUnit/JaCoCo, React/TypeScript and the standalone Kotlin/Room Android app.

**7. Application architecture**
Show React → REST API → Spring Boot → PostgreSQL. Android remains separate and local-first; do not depict it as a second connected client to the Spring backend.

**8. Testing strategy**
Mahmoud explains the risks that drove test selection: cross-caregiver access, duplicate writes, silent edits, persistence failures, deterministic signal behaviour and bilingual/responsive browser workflows. Map the risks to JUnit logic, JUnit integration, Postman API and Selenium browser tests. Hand over to Ebrahim.

### Slides 9–10 — Ebrahim Ahmed: class diagram, OOP and end-to-end system

**9. Java class diagram and OOP overview**
Use docs/pitch/assets/backend-class-diagram.png. Explain NoteController → DailyNoteService → DailyNoteRepository, plus AuditService/AuditEvent. Describe Caregiver, CareRecipient and DailyNote ownership relationships. Explain encapsulation (controlled entity state), inheritance (DailyNote reuses ObservationColumns) and abstraction (repository interface hides persistence details). This is a conceptual diagram overview; no IDE or source-code walkthrough.

**10. End-to-end system workflow**
Follow React → REST API → authentication/controller → DailyNoteService → DailyNoteRepository → PostgreSQL. Explain identity, validation, recipient ownership, transactional note+audit persistence, safe retry and separate traceable corrections. Android remains a standalone local-first Kotlin/Room app.

### Slides 11–12 — Mohamed Hemdan: database and ERD

**11. Database overview**
Explain PostgreSQL as the relational store, JPA/Hibernate as the mapping layer, Flyway as versioned migrations, and foreign keys, uniqueness constraints and transactions as integrity controls. The full backend schema has twelve tables.

**12. PostgreSQL ERD**
Use `docs/pitch/assets/backend-postgresql-erd.png` and its PlantUML source. Follow caregiver → recipient → daily notes, care-plan versions, medication records and intake events. Corrections use append-only batches/events. The diagram shows nine core tables; audit_events, safety_acknowledgements and recipient_create_requests are omitted for readability.

### Slide 13 — Alaa: quality evidence and TDD

Explain the distinct evidence panels:
- Backend JUnit: 700/700 passed, zero failures and zero errors.
- JaCoCo: 93.2% line, 92.5% instruction, 76.5% branch, 93.8% method and 99.5% class coverage.
- Postman: the expanded 3 December CI collection passed 95 requests, 95 scripts and 129 assertions with zero failures.
- Selenium: 216 executions across eight profiles, recorded against pinned earlier revision 30b01f08…; not current-branch evidence.

Connect the 700-test count to the test-first mindset introduced during the DEPI initiative classes: define expected behaviour, express it in a test, implement or adjust the code, then keep the test as a regression check. Describe 700 as the accumulated backend regression suite; the logic and integration tests demonstrated live are already included in it. Do not double-count them.

### Slide 14 — Mohamed Hemdan: JUnit logic live demo

Run from the repository root:

```bash
mvn -f backend/pom.xml -Dtest=SafetySignalEvaluatorTest test
```

Run the prepared JUnit logic scenario and show only the passing execution summary. Explain the below/at/above threshold cases, distinct missed-medication dates and explicit-versus-missing inputs; do not open source files. Distinct dates count; duplicate reports on one date do not. Do not call thresholds clinically validated.

### Slide 15 — Ebrahim: JUnit database integration live demo

Run from the repository root:

```bash
mvn -f backend/pom.xml -Dtest=MedicationIntakeEventRepositoryTest test
```

Explain only the result: after a medication event is saved and retrieved, its caregiver, recipient, medication, intake status, verification status and time remain correct. Use an isolated test database.

### Slide 16 — Alaa: API live demo with Postman

The live demonstration is **Postman desktop Collection Runner**, not Newman. Import `docs/testing/postman/rafeek-api.postman_collection.json`, set `baseUrl` to the local backend origin (do not append `/api`), and run the eight folders in order. Use a disposable database and synthetic accounts. Explain that expected 401/404/409/422 responses can be passing contract assertions. Distinguish the 3 December CI result from the live result produced in the room.

### Slide 17 — Mahmoud Hewidy: Selenium live demo

The Java Selenium suite contains 27 scenarios across English and Arabic and four viewport widths: 1280, 768, 390 and 320 CSS pixels. Run the documented MT-14 lost-confirmation-and-retry scenario. The 216-pass historical result belongs to pinned revision 30b01f08…, not the current presentation branch.

### Slide 18 — Mahmoud Hewidy: defect register and PDF

Open **`docs/testing/rafeek-defects-report.pdf`**. It contains fourteen findings: twelve fixed and verified, two closed with remaining limitations recorded. Use DEF-004 as a historical example: a typed correction on a note with a Not recorded observation previously returned HTTP 500. The fix canonicalised null observation states and was verified by 18/18 focused controller tests and the 700/700 backend suite.

Explain the report structure: severity, component, environment, reproduction, expected/actual behaviour, evidence, root cause, fix and verification. Do not stage the historical failure. This is a PDF report walkthrough, not a manual retest; keep the manual checklist NOT RUN until a person actually executes it.

### Slide 19 — Alaa: connected web application demo

Use the connected web client and prepared synthetic caregiver/recipient:
1. Sign in.
2. Select the prepared recipient.
3. Create a short daily note with synthetic observations.
4. Save and retrieve it from recipient history.
5. Add a correction.
6. Reopen the original and show it remains intact while the correction appears separately and traceably.

Avoid external AI-provider calls. Keep the browser session and prepared account ready. If the live environment fails, state that plainly and use prepared synthetic screenshots; do not imply the live demo succeeded.

### Slide 20 — Alaa: closing

Return to the dedicated closing slide. Deliver: “Care should never get lost in the handover. Rafeek keeps daily observations clear, corrections traceable, and care teams connected through a shared record.” Thank the supervisor, training partner and team, then invite questions.

## 7. Technical and diagram references

### Architecture and implementation

- Main service: backend/src/main/java/com/caregiver/notes/DailyNoteService.java
- Flyway migrations: backend/src/main/resources/db/migration/
- Backend testing overview: docs/testing/README.md
- Postman guide: docs/testing/postman/README.md
- Postman collection: docs/testing/postman/rafeek-api.postman_collection.json
- Selenium guide: docs/testing/selenium/README.md
- Selenium Maven project: docs/testing/selenium/pom.xml
- Selenium pinned-revision evidence: docs/testing/selenium/evidence/run.json

### Presentation diagrams

- Class diagram: docs/pitch/assets/backend-class-diagram.puml, .svg, .png
- PostgreSQL ERD: docs/pitch/assets/backend-postgresql-erd.puml, .svg, .png

The PostgreSQL ERD remains part of the presentation. The Java class diagram is shown and explained at overview level on slide 9; no IDE/source-code walkthrough is included. Do not introduce AI components or AI tables into the ERD.

### Defect documentation

- Defect index: docs/testing/defects/README.md
- Full report files: docs/testing/defects/def-001-*.md through def-014-*.md
- Presentation register: docs/pitch/assets/defect-register.csv
- Manual regression checklist: docs/pitch/assets/manual-test-checklist.csv

The 14-row register is the slide 18 source. DEF-008 and DEF-012 are “closed”, not “fixed”: DEF-008’s root cause was never isolated and DEF-012 had only a first palette pass, so do not describe them as fixed. DEF-013 and DEF-014 are verified by the CI run on PR #1125 (run 46664296761). Check the individual report if discussing a defect beyond DEF-004.

---

## 8. Testing results and evidence provenance

Keep executed results, coverage metrics and historical pinned-revision results distinct.

| Evidence | Current verified result | Provenance / qualification |
|---|---:|---|
| Backend JUnit suite | 700/700 passed; 0 failures; 0 errors | CI run 47100843456, backend job 144233868301, 3 Dec 2026 |
| Postman API collection | 95/95 requests; 95 test scripts; 129 assertions; 0 failures | Dedicated Postman job 144233867878 in run 47100843456, 3 Dec 2026. This is Newman CI evidence, not the desktop live run. |
| JaCoCo line coverage | 93.2% (3,419 / 3,670) | Measured 3 Dec 2026 |
| JaCoCo instruction coverage | 92.5% (17,782 / 19,228) | Measured 3 Dec 2026 |
| JaCoCo branch coverage | 76.5% (1,556 / 2,034) | Measured 3 Dec 2026 |
| JaCoCo method coverage | 93.8% (830 / 885) | Report measured 19 Nov 2026 |
| JaCoCo class coverage | 99.5% (212 / 213) | Report measured 19 Nov 2026 |
| Selenium | 216 passed across 8 profiles | Recorded 2 Dec 2026 against pinned revision 30b01f08…; not current-branch evidence |

The 3 December workflow's backend and Postman jobs succeeded. A separate frontend browser-test job was cancelled, so do not describe the overall workflow as fully green. The Postman job itself completed successfully and recorded 95 requests, 95 test scripts, 129 assertions and zero failures.

### Interpretation rules

- The 700 backend JUnit tests include the logic and repository/integration tests demonstrated on slides 14 and 15. Do not add those examples to 700.
- JaCoCo is a coverage measurement, not a test-pass count.
- The line, instruction and branch measurements are from 3 Dec; method and class figures are from 19 Nov. Keep provenance dates in presenter notes, not on slide 13.
- The Selenium 216-pass result belongs to the pinned earlier Task 9 revision. Do not claim it is evidence for the current presentation branch.
- A Postman request can pass when the expected response is an error such as 400, 401, 404, 409 or 422. Assertions validate the API contract, not simply that every request returns HTTP 200.
- A coverage percentage does not establish correctness, clinical validity or absence of defects.
- The test-first/TDD explanation is based on the team's experience in the DEPI initiative classes. Do not claim every historical test in the repository was written before implementation; describe the 700 as the accumulated backend regression suite.

### Related test inventory

The wider project also contains web, Android and AI-evaluation tests. Those are outside the four live test demonstrations in this 30-minute presentation. Keep slide 13 focused on the four evidence panels in the deck.

## 9. Build and export workflow

Run commands from the repository root unless stated otherwise.

### Environment used for the last successful rebuild

- Python 3.12.3
- LibreOffice 24.2.7.2
- Ghostscript 10.02.1
- pdftoppm and pdfinfo
- Python packages used by the build scripts: python-pptx, Pillow and CairoSVG

build_chapter.py requires python-pptx and Pillow. build_opening.py also uses CairoSVG to create raster logos from the SVG brand assets. Keep the generated PNGs under docs/pitch/assets/.

### Rebuild the approved opening (slides 1–6)

~~~bash
python3 docs/pitch/build_opening.py
python3 docs/pitch/update_opening_html.py
~~~

build_opening.py opens the existing PowerPoint and rebuilds slides 1–6. It needs the current deck and its required assets; it is not a standalone empty-deck generator. It preserves the continuation slides and keeps the 20-slide footer total.

### Rebuild the continuation (slides 7–20)

~~~bash
python3 docs/pitch/build_chapter.py
python3 docs/pitch/update_chapter_html.py
python3 docs/pitch/update_chapter_docs.py
~~~

- build_chapter.py removes existing slides after slide 6 and rebuilds slides 7–20. It preserves slides 1–6.
- update_chapter_html.py replaces HTML frames 7–20 and preserves the first six frames.
- update_chapter_docs.py regenerates continuation notes and the spoken script from its templates. Review its result before committing; manual changes to continuation wording should be made in the template too.

### Safe full rebuild order

If both opening and continuation are being changed, run the opening builder first, then the continuation builder:

~~~bash
python3 docs/pitch/build_opening.py
python3 docs/pitch/update_opening_html.py
python3 docs/pitch/build_chapter.py
python3 docs/pitch/update_chapter_html.py
python3 docs/pitch/update_chapter_docs.py
~~~

### Export the PDFs

After the PowerPoint has been rebuilt and reviewed, export a fresh PDF. Remove an older PDF first to avoid an overwrite prompt:

~~~bash
rm -f docs/pitch/rafeek-pitch-deck.pdf
libreoffice --headless --convert-to pdf --outdir docs/pitch docs/pitch/rafeek-pitch-deck.pptx
~~~

Create the compressed export:

~~~bash
gs -sDEVICE=pdfwrite -dCompatibilityLevel=1.7 -dPDFSETTINGS=/ebook \
  -dNOPAUSE -dBATCH -dQUIET \
  -sOutputFile=docs/pitch/rafeek-pitch-deck-compressed.pdf \
  docs/pitch/rafeek-pitch-deck.pdf
~~~

### Render slides for visual inspection

Example for selected slides 13, 18, 19 and 20:

~~~bash
mkdir -p /tmp/deck-review
pdftoppm -png -r 140 -f 13 -l 13 docs/pitch/rafeek-pitch-deck.pdf /tmp/deck-review/slide13
pdftoppm -png -r 140 -f 18 -l 20 docs/pitch/rafeek-pitch-deck.pdf /tmp/deck-review/slide
~~~

Use pdfinfo to verify both PDFs have 20 pages. Inspect the actual rendered pages, not only the source coordinates.

---

## 10. Validation state for the 30-minute revision

### Completed in this branch

- The speaking script and presenter notes have been rewritten for a 30:00 run of show and the requested four-speaker sequence.
- The browser deck follows the 20-slide sequence: Alaa 1–5, 13, 16, 19–20; Mahmoud 6–8, 17–18; Ebrahim 9–10, 15; Mohamed 11–12, 14.
- The browser deck and HTML update source carry the new speaker assignments and slide timings.
- Slide 13 browser/source evidence now shows 95/95 Postman requests and 129 assertions.
- Slide 18 browser/source wording points to docs/testing/rafeek-defects-report.pdf and no longer presents a manual retest.
- The PowerPoint builder source has been reordered and updated for the revised slide 13 and slide 18 content.
- The GitHub collaboration talk track is included on slide 2's speaking script, presenter notes and HTML presenter-note overlay.
- The document generator templates were updated so a later run does not restore the old speaker sequence or 16:10 timing.

### Not yet completed

- The PowerPoint and both PDF exports have been rebuilt. They contain 20 slides/pages. Slides 9–10 and 14–15 have been rendered and visually reviewed after the revision.
- A complete visual review of every slide is still recommended before the event.

### Required final validation

Confirm 20 PowerPoint slides, 20 browser frames and 20 pages in both PDFs. Recheck remaining slides at presentation size before the event. Python compile checks for build_chapter.py, update_chapter_html.py, update_chapter_docs.py and update_opening_html.py passed; git diff --check passed.

## 11. Browser presentation controls

Open docs/pitch/rafeek-pitch-deck.html in a modern browser. Keep its relative image paths intact.

Known keyboard controls:
- Right Arrow, Space or Page Down — next slide.
- Left Arrow or Page Up — previous slide.
- N — toggle presenter notes.
- Escape — close the presenter-note overlay.

The browser deck includes a slide counter, progress indicator, presenter/speaker metadata and note overlay. Press N during rehearsal to view the talk track without putting that text on the projected slide.

---

## 12. Known follow-ups and 30-minute rehearsal checklist

### Timing

The new planned presentation runtime is **30:00**, including live demos and speaker handoffs. Q&A follows the 30-minute slot unless the organiser explicitly includes it. Per-speaker allocation: Alaa 13:15, Mahmoud Hewidy 7:15, Ebrahim Ahmed 5:45, Mohamed Hemdan 3:45.

### Rehearsal checklist

- [ ] Start with git status --short --branch; do not overwrite uncommitted user changes.
- [ ] If slide content changes again, rebuild the PowerPoint using build_chapter.py; keep the Java class diagram/OOP overview on slide 9 and the whole-system flow on slide 10, with no IDE/source-code walkthrough.
- [ ] Run update_chapter_html.py and update_chapter_docs.py; keep the generated outputs aligned with the sources.
- [ ] Verify slide 13 shows 700/700 JUnit and 95/95 Postman with 129 assertions; dates remain in presenter notes, not on the slide.
- [ ] Review slide 18 and confirm it points to docs/testing/rafeek-defects-report.pdf; do not claim a manual retest was executed.
- [ ] The current full-size and compressed PDFs are already exported; regenerate them only after a later PPTX change.
- [ ] Verify 20 PPTX slides / 20 HTML frames / 20 PDF pages after any later rebuild; complete the recommended visual review of remaining slides.
- [ ] Run Python compile checks and git diff --check.
- [ ] Rehearse the handoffs and keep the total to 30:00.
- [ ] Prepare JUnit test-runner configurations (no IDE walkthrough), Postman desktop, Selenium environment, defects PDF, disposable database and synthetic web account before presenting.
- [ ] Use only synthetic data; no real care-recipient records, credentials, tokens or provider keys.
- [ ] Keep the Selenium pinned-revision caveat and distinguish Postman desktop from Newman CI.
- [ ] Leave the manual checklist as NOT RUN until a person executes the manual regression and records evidence.
- [ ] Do not merge or open a PR for this branch without the user's direction.

## 13. Non-negotiable accuracy and privacy guardrails

- Synthetic data only. Never display actual patient, caregiver or recipient records.
- Never expose passwords, JWTs, session tokens, provider API keys or other secrets on screen or in repository files.
- Use a disposable database for Postman, live HTTP or manual test demonstrations. Never point the collection at production.
- The Postman collection mutates data; its request order is significant because later requests reuse generated tokens and resource IDs.
- The live API demonstration is Postman desktop Collection Runner. CI may use Newman, but that is not the requested live presentation interface.
- Do not stage or claim the historical DEF-004 HTTP 500 is still present. It is fixed; perform the manual regression.
- Do not mark the manual checklist PASS unless someone has executed the test and recorded actual evidence.
- Do not claim all 216 Selenium executions passed on the current branch; the recorded run belongs to a pinned earlier revision.
- Do not claim that JaCoCo percentages and the 700 JUnit count came from the same execution snapshot.
- Do not add logic and integration test counts to 700; they are represented within the overall backend suite.
- Do not describe deterministic safety signals as diagnosis or clinically validated thresholds.
- The Java class diagram is part of slide 9 and must remain in the presentation. Explain its class responsibilities and OOP concepts at overview level; do not turn it into an IDE/source-code walkthrough. Keep AI components out of the PostgreSQL ERD.
- The official group code ONL5_SWD6_S2 is already in the build scripts, deck, HTML, PDFs and spoken notes. Keep it that way on rebuild.
- Do not invent customers, adoption, market size, revenue, clinical outcomes or performance claims.

**Presentation principle:** explain the complete system, architecture, class responsibilities, OOP concepts and test evidence at presentation level. Do not display or walk through source code in an IDE. Keep every claim traceable, every demo reproducible and every record synthetic.
