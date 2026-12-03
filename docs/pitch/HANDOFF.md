# Rafeek DEPI Presentation — Maintainer Handoff

**Last verified:** 3 December 2026
**Repository:** alaa157/caregiver-daily-notes
**Working directory used for this handoff:** `/tmp/pr-wt` (local worktree for the closing-slide PR)
**Branch:** docs/depi-presentation-closing
**Current branch HEAD:** run `git log -1` and `git ls-remote origin refs/heads/docs/depi-presentation-closing` to confirm the latest tip; do not rely on a hardcoded SHA.
**Pull request:** [#1131 — docs(pitch): add dedicated closing slide](https://github.com/alaa157/caregiver-daily-notes/pull/1131)

> This document replaces the earlier handoff. It describes the current 20-slide deck and its sources, not the original 15-slide deck or the former plan to add a continuation.

---

## 1. Current state at handoff

The repository contains a **20-slide DEPI Software Testing capstone presentation** for Rafeek (رفيق). The presentation now has a **30-minute, four-speaker run of show** that includes the live testing demonstrations and connected web application demo.

The current working branch is `docs/depi-presentation-script`, created from the latest `main` after PR #1128 (opening) and PR #1131 (dedicated closing slide) were merged on 3 December 2026. No PR has been opened for this 30-minute script/reordering pass. Compare the branch with current `main` before any further branch action; do not reset, force-push, merge or open a PR without the user's direction.

### Current presentation flow

- **Slides 1–8 — Alaa:** opening, team and GitHub collaboration, product problem/solution, capabilities, stack, architecture and testing strategy.
- **Slides 9–10 — Ebrahim:** Java class diagram, then live DailyNoteService IDE walkthrough.
- **Slides 11–12 — Mohamed Hemdan:** database overview and PostgreSQL ERD.
- **Slide 13 — Alaa:** quality evidence and the test-first/TDD approach introduced in DEPI initiative classes.
- **Slides 14–18 — live evidence:** Hemdan runs JUnit logic; Ebrahim runs the database integration test; Alaa runs Postman desktop Collection Runner; Mahmoud runs Selenium and presents the formal defects PDF.
- **Slides 19–20 — Alaa:** connected web application demo and close.

The browser presentation and the source build/update scripts have been reordered to match this sequence. Slide 13's browser version now shows the latest Postman CI result, and slide 18 directs the presenter to the formal defects PDF rather than a manual-retest demonstration.

### Important build/export state

The **HTML presentation and script sources have been updated** on this branch. The PowerPoint builder source is also updated, but **the PowerPoint, full PDF and compressed PDF have not yet been rebuilt from the new order**. Until that rebuild is completed, the current PowerPoint/PDF exports may still show the previous slide order and older slide 13 / slide 18 content. Do not present the old exports as the final 30-minute deck.

### GitHub / previous PR status

- PR #1128 — presentation opening: merged on 3 December 2026.
- PR #1131 — dedicated closing slide: merged on 3 December 2026.
- Current work: `docs/depi-presentation-script`; no PR created yet.

Useful links:
- [Current 30-minute presentation branch](https://github.com/alaa157/caregiver-daily-notes/tree/docs/depi-presentation-script)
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
| docs/pitch/assets/backend-class-diagram.png | PowerPoint/HTML image used on slide 8 |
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
| 9 | Java class diagram | Ebrahim Ahmed | 1:30 | Controller/service/repository/entity relationships and OOP concepts |
| 10 | DailyNoteService live IDE walkthrough | Ebrahim Ahmed | 2:30 | Identity, validation, ownership, idempotency, transaction and append |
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

**Speaker allocation:** Alaa 16:30 · Ebrahim 5:45 · Mohamed Hemdan 3:45 · Mahmoud Hewidy 4:00.

## 6. Slide content and presenter handoffs

### Slides 1–6 — Alaa: opening and project framing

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

### Slides 7–8 — Alaa: architecture and testing strategy

**7. Application architecture**  
Show React → REST API → Spring Boot → PostgreSQL. Android remains separate and local-first; do not depict it as a second connected client to the Spring backend.

**8. Testing strategy**  
Alaa explains the risks that drove test selection: cross-caregiver access, duplicate writes, silent edits, persistence failures, deterministic signal behaviour and bilingual/responsive browser workflows. Map the risks to JUnit logic, JUnit integration, Postman API and Selenium browser tests. Hand over to Ebrahim.

### Slides 9–10 — Ebrahim: Java class model and live code

**9. Java class diagram**  
Use `docs/pitch/assets/backend-class-diagram.png` and its PlantUML source. Walk through NoteController → DailyNoteService → DailyNoteRepository → DailyNote. Explain Caregiver/CareRecipient ownership, ObservationColumns inheritance, AuditService/AuditEvent, encapsulation, inheritance and repository abstraction.

**10. DailyNoteService live IDE walkthrough**  
Open `backend/src/main/java/com/caregiver/notes/DailyNoteService.java`. Ebrahim walks through:
1. `create()` — authenticated caregiver identity, note-date validation, idempotency-key handling, owner-scoped active recipient lookup, transactional note and audit write.
2. `recoverCreate()` — fresh-read recovery after a concurrent unique-constraint race; matching payload returns the committed result, different payload is rejected.
3. `append()` — separate traceable addendum; it does not overwrite the original note.

Emphasise that identity comes from the authenticated principal, not a client-supplied owner ID, and the audit event joins the successful write transaction.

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

Show a below/at/above configured pain-threshold test and the repeated-missed-medication case. Distinct dates count; duplicate reports on one date do not. Do not call thresholds clinically validated.

### Slide 15 — Ebrahim: JUnit database integration live demo

Run from the repository root:

```bash
mvn -f backend/pom.xml -Dtest=MedicationIntakeEventRepositoryTest test
```

Explain the JPA test context, Flyway and isolated H2 database in PostgreSQL mode. Save an intake event, flush, clear the persistence context and reload it. Show caregiver, recipient, medication, intake state, verification state and timestamps.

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

Both presentation diagrams are deliberately AI-free. Do not introduce AI components or AI tables into them. Do not substitute the old 05 ERD source.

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
- The browser deck was reordered to: slides 1–7 opening/architecture, slide 8 testing strategy, slides 9–10 Ebrahim's Java section, slides 11–12 Hemdan's database section, slide 13 quality results, slides 14–18 live testing/defect evidence, slide 19 web demo, slide 20 close.
- The browser deck and HTML update source carry the new speaker assignments and slide timings.
- Slide 13 browser/source evidence now shows 95/95 Postman requests and 129 assertions.
- Slide 18 browser/source wording points to docs/testing/rafeek-defects-report.pdf and no longer presents a manual retest.
- The PowerPoint builder source has been reordered and updated for the revised slide 13 and slide 18 content.
- The GitHub collaboration talk track is included on slide 2's speaking script, presenter notes and HTML presenter-note overlay.
- The document generator templates were updated so a later run does not restore the old speaker sequence or 16:10 timing.

### Not yet completed

- The updated PowerPoint builder has **not** been run. The current PPTX still needs rebuilding from slides 7–20.
- The full-size and compressed PDFs have **not** been regenerated from the new PowerPoint.
- The new PPTX/PDF output has not received a rendered visual review.
- Do not claim the final PowerPoint/PDF is already in the new slide order until those exports are rebuilt and checked.

### Required final validation

After rebuilding, confirm 20 PowerPoint slides, 20 browser frames and 20 pages in both PDFs. Inspect slides 8–13 and 18–20 at presentation size, especially title/body fit after the reorder. Run Python compile checks for build_chapter.py, update_chapter_html.py, update_chapter_docs.py and update_opening_html.py; run git diff --check.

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

The new planned presentation runtime is **30:00**, including live demos and speaker handoffs. Q&A follows the 30-minute slot unless the organiser explicitly includes it. Per-speaker allocation: Alaa 16:30, Ebrahim 5:45, Mohamed Hemdan 3:45, Mahmoud Hewidy 4:00.

### Rehearsal checklist

- [ ] Start with git status --short --branch; do not overwrite uncommitted user changes.
- [ ] Rebuild the PowerPoint using build_chapter.py so slides 8–12 appear in the new order.
- [ ] Run update_chapter_html.py and update_chapter_docs.py; keep the generated outputs aligned with the sources.
- [ ] Verify slide 13 shows 700/700 JUnit and 95/95 Postman with 129 assertions; dates remain in presenter notes, not on the slide.
- [ ] Review slide 18 and confirm it points to docs/testing/rafeek-defects-report.pdf; do not claim a manual retest was executed.
- [ ] Export fresh full-size and compressed PDFs after the PowerPoint visual review.
- [ ] Verify 20 PPTX slides / 20 HTML frames / 20 PDF pages; inspect slides 8–13 and 18–20 for fit and clipping.
- [ ] Run Python compile checks and git diff --check.
- [ ] Rehearse the handoffs and keep the total to 30:00.
- [ ] Prepare the IDE, Postman desktop, Selenium environment, defects PDF, disposable database and prepared synthetic web account before the presentation.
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
- Keep AI out of the Java class diagram and PostgreSQL ERD.
- The official group code ONL5_SWD6_S2 is already in the build scripts, deck, HTML, PDFs and spoken notes. Keep it that way on rebuild.
- Do not invent customers, adoption, market size, revenue, clinical outcomes or performance claims.

**Presentation principle:** slides communicate the system structure and evidence; speakers explain the reasoning and demonstrate the real code and test tools. Keep every claim traceable to a source, every demo reproducible and every record synthetic.
