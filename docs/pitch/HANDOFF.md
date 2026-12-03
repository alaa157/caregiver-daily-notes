# Rafeek DEPI Presentation — Maintainer Handoff

**Last verified:** 3 December 2026
**Repository:** alaa157/caregiver-daily-notes
**Working directory used for this handoff:** `/tmp/pr-wt` (local worktree for the PR branch)
**Branch:** docs/depi-presentation-opening (checked out locally as `pr1128-work`)
**Current branch HEAD:** run `git log -1` and `git ls-remote origin refs/heads/docs/depi-presentation-opening` to confirm the latest tip; do not rely on a hardcoded SHA.
**Pull request:** [#1128 — docs: rework DEPI presentation opening](https://github.com/alaa157/caregiver-daily-notes/pull/1128)

> This document replaces the earlier handoff. It describes the current 20-slide deck and its sources, not the original 15-slide deck or the former plan to add a continuation.

---

## 1. Current state at handoff

The repository contains a **20-slide DEPI Software Testing capstone presentation** for Rafeek (رفيق). The source deck, browser presentation, PDFs, speaker notes, speaking script, diagrams, defect register and manual regression checklist are all in **docs/pitch/**.

The local PR worktree is `/tmp/pr-wt` on the `pr1128-work` alias for `docs/depi-presentation-opening`. Confirm the current tip with `git log -1 --oneline` and `git ls-remote origin refs/heads/docs/depi-presentation-opening`. The local alias has no upstream-tracking marker; use explicit origin ref names for fetch/push operations.

### Latest visual changes

- **Slide 13 — Quality results:** replaced the five horizontal coverage bars with a balanced 2×2 evidence grid, following the results-page structure of the previous deck. The four panels are Backend/JUnit, JaCoCo, API/Postman and Browser/Selenium. Visible run dates and branch/method/instruction bars have been removed. Exact evidence dates remain in presenter notes.
- **Slide 18 — Defects and manual verification:** revised the report panel and the three Reproduce / Compare / Retest cards. Card heights, text boxes and vertical spacing were corrected to prevent text clipping.
- **Slide 19 — Live web demo:** retains the six-step caregiver workflow and the proof panel showing that the original note remains intact while the correction is separately visible and traceable.
- **Slide 20 — Dedicated close:** added a separate photo-led closing page with the line “Care should never get lost in the handover.”, a concise product promise and a clear Thank you / Questions & discussion finish. Slide 19 no longer doubles as the ending.

The visual updates were made in both PowerPoint and HTML. PDF and compressed PDF were regenerated from the revised PowerPoint.

### GitHub / PR status — important

At the GitHub check immediately before this dedicated closing-slide update on 3 December 2026:

| Item | Observed value |
|---|---|
| PR | #1128 |
| State | open |
| Merged | false |
| Draft | false |
| Head branch | docs/depi-presentation-opening |
| Base branch | main |
| Base SHA recorded on PR | fec1dadee942ab0e3a3a97a9ab367d367d3a1be7 |
| Current main SHA | fec1dadee942ab0e3a3a97a9ab367d367d3a1be7 |
| GitHub mergeable flag | true on the latest fetch; recheck after pushing and before any merge action |
| Branch comparison | current PR head was 11 commits ahead and 0 behind `main`; recalculate after the closing-slide commit |

**Do not merge this PR without the user's explicit approval.** GitHub reported the PR as mergeable at the latest fetch. Recheck mergeability and compare the latest branch/base refs before any PR action. The PR branch had merged the then-current `main` and was 11 commits ahead / 0 behind before this closing-slide update; recalculate after any new commit. A future maintainer must fetch both refs and inspect the changed files. Do not reset the branch, force-push, retarget the PR or merge it without explicit approval.

The GitHub combined-status query was not used to assert CI success for this visual update. Check workflow runs and PR checks directly before making a CI claim.

Useful links:
- [PR #1128](https://github.com/alaa157/caregiver-daily-notes/pull/1128)
- [Presentation branch](https://github.com/alaa157/caregiver-daily-notes/tree/docs/depi-presentation-opening)
- [Main branch](https://github.com/alaa157/caregiver-daily-notes/tree/main)

---

## 2. Deliverables and source files

### Presentation outputs

| File | Purpose |
|---|---|
| docs/pitch/rafeek-pitch-deck.pptx | Editable 20-slide PowerPoint; primary presentation file |
| docs/pitch/rafeek-pitch-deck.pdf | Full-size 20-page PDF export |
| docs/pitch/rafeek-pitch-deck-compressed.pdf | Compressed 20-page PDF export |
| docs/pitch/rafeek-pitch-deck.html | Browser presentation with keyboard navigation and presenter-note overlay |
| docs/pitch/presenter-notes.md | Run of show, slide explanations, demo preparation and speaker guidance |
| docs/pitch/speaking-script.md | Spoken script for slides 1–19 |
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

## 5. Slide-by-slide run of show

Speaker assignments and times below follow the slide-specific sections in presenter-notes.md and the speaking script. One stale item in the presenter-notes run-of-show table is called out in §12.

| # | Slide | Speaker | Time | Purpose |
|---:|---|---|---:|---|
| 1 | Cover & introduction | Alaa Shehata | 0:30 | Introduce Rafeek and the DEPI capstone |
| 2 | Team & supervision | Alaa Shehata | 0:35 | Team responsibilities, supervisor and training partner |
| 3 | The problem | Alaa Shehata | 0:40 | Fragmented observations and incomplete handovers |
| 4 | The solution | Alaa Shehata | 0:45 | Record, preserve, retrieve and hand over |
| 5 | Core capabilities | Alaa Shehata | 0:45 | Daily observations, bilingual support, history, corrections, medication tracking and deterministic safety cues |
| 6 | Technology stack | Alaa Shehata | 0:45 | Java/Spring backend, React web client and standalone Android |
| 7 | Application architecture | Alaa Shehata | 0:35 | Connected web architecture vs. separate local-first Android app |
| 8 | Java class diagram | Ebrahim Ahmed | 0:45 | Controller/service/repository/entity relationships and OOP concepts |
| 9 | DailyNoteService + live IDE | Alaa Shehata | 0:50 | Service guarantees, followed by a live IDE walkthrough |
| 10 | Database overview | Ebrahim Ahmed | 0:35 | PostgreSQL, JPA/Hibernate, Flyway and integrity |
| 11 | PostgreSQL ERD | Ebrahim Ahmed | 0:40 | Nine core tables and important ownership/history relationships |
| 12 | Testing approach | Mohamed Hemdan | 0:50 | Risk-led JUnit, Postman and Selenium testing strategy |
| 13 | Quality results | Mohamed Hemdan | 0:50 | JUnit, JaCoCo, Postman and Selenium evidence in a 2×2 grid |
| 14 | JUnit logic live demo | Mohamed Hemdan | 0:45 | Run SafetySignalEvaluatorTest |
| 15 | JUnit integration live demo | Ebrahim Ahmed | 0:45 | Run MedicationIntakeEventRepositoryTest |
| 16 | API live demo — Postman | Mohamed Hemdan | 1:00 | Run the Postman collection in desktop Collection Runner |
| 17 | Selenium live demo | Mahmoud Hewidy | 1:00 | Run the Java Selenium MT-14 scenario |
| 18 | Defect register + manual retest | Mohamed Hemdan | 1:15 | Explain DEF-004 and record a manual regression result |
| 19 | Web application demo | Mahmoud Hewidy | 2:00 | Show the complete note/correction/history flow; use synthetic data only |
| 20 | Dedicated closing + Q&A | Alaa Shehata | 0:20 | Deliver the final product message and invite questions |

Slides 14–17 are intended as live exits from the deck. Return to the presentation after each demonstration. Slide 9 also leaves the deck for the actual IDE.

---

## 6. Slide content and presenter handoffs

### Slides 1–6 — approved opening

**1. Cover & introduction**
Introduce Rafeek (رفيق) as a bilingual daily-care documentation and continuity platform. The DEPI logo is intentionally secondary to the Rafeek identity.

**2. Team & supervision**
The four contributors and responsibilities shown are:
- Alaa Shehata — Project Lead & Maintainer; architecture, backend services, Android, testing strategy and release engineering.
- Ebrahim Ahmed — Backend Engineering; daily-notes API, validation, record history and structured-signal contracts.
- Mahmoud Hewidy — Frontend Engineering; React/TypeScript workflows, accessibility and Arabic RTL experience.
- Mohamed Hemdan — Backend & Security; authentication, JWT security, care plans and append-only audit logging.

Supervisor: Mina Yonan. Training partner: GlobalKnowledge. The official DEPI group code is **ONL5_SWD6_S2**. The generated deck slide still says “To be confirmed” until the build scripts are updated; do not rebuild without changing it.

**3. The problem**
Scattered observations, incomplete handovers and difficulty reconstructing a consistent history. Do not add invented prevalence statistics.

**4. The solution**
Record → preserve → retrieve → hand over. Explain that original notes stay intact and corrections are traceable.

**5. Core capabilities**
Daily observations; Arabic and English; recipient history; traceable corrections; medication tracking; deterministic safety cues for caregiver review. Keep the non-diagnostic qualification.

**6. Technology stack**
Java 21 / Spring Boot backend, security, JPA/Hibernate, PostgreSQL, Flyway, Maven, JUnit and JaCoCo. React/TypeScript is the connected web client. Kotlin/Jetpack Compose and Room describe the separate local-first Android app.

### Slide 7 — application architecture

Show the connected web path: React web client → REST API → Spring Boot → PostgreSQL. Android is visually separate and labelled local-first / Room.

The live application workflow later in the deck must follow the connected web path. Do not imply Android is connected to this Spring Boot backend.

### Slide 8 — Java class diagram

Use **docs/pitch/assets/backend-class-diagram.png** and its PlantUML source. Keep the diagram AI-free.

Talk through NoteController → DailyNoteService → repository → entity. Identify:
- Encapsulation: entity state is controlled.
- Inheritance: DailyNote reuses ObservationColumns.
- Abstraction: the repository hides persistence details.

This is a high-level map, not a source-code listing.

### Slide 9 — DailyNoteService and live IDE

Do not paste source code on this slide. Leave the deck and open:

**backend/src/main/java/com/caregiver/notes/DailyNoteService.java**

Show three methods:
1. create() — authenticated caregiver identity, date/request validation, idempotency, ownership-scoped recipient check and transactional save.
2. recoverCreate() — recovers the committed result after a concurrent unique-key race.
3. append() — creates a separate, traceable addendum rather than overwriting the original note.

Explain the service's identity, validation, idempotency, ownership and audit/persistence boundaries. Keep the walkthrough at method level rather than reading the whole class.

### Slide 10 — database overview

Explain PostgreSQL as the connected application's relational store, JPA/Hibernate as entity persistence mapping and Flyway as versioned schema migration. Mention keys, constraints and transactions as integrity mechanisms.

The full backend schema has 12 tables.

### Slide 11 — PostgreSQL ERD

Use **docs/pitch/assets/backend-postgresql-erd.png** and its PlantUML source. The diagram shows nine core tables. Three supporting tables are deliberately omitted:
- audit_events
- safety_acknowledgements
- recipient_create_requests

Explain caregiver ownership, recipients, daily notes, append-only correction batches/events, medication records and intake events.

**Do not substitute the older docs/diagrams/erd/05-erd.puml.** It describes a different account/local-first data model. The presentation ERD is based on backend Flyway migrations.

### Slide 12 — testing approach

The slide is risk-led, not merely a list of tools. Important risk targets include:
- Silent record edits or lost correction history.
- Cross-caregiver data access.
- Duplicate writes and unsafe retry behaviour.
- Missing/incorrect deterministic safety cues.
- API authentication/validation failures.
- Browser language-direction and responsive-layout issues.

The layers represented are JUnit logic, JUnit integration, Postman API and Selenium browser tests.

### Slide 13 — quality results

This is the new results page. It uses a 2×2 grid:
1. Backend JUnit execution.
2. JaCoCo backend coverage.
3. Postman API regression.
4. Selenium browser regression.

Keep the precise evidence dates in presenter notes; **the slide itself intentionally contains no date**. Do not reintroduce the old horizontal instruction/branch/method bars. See §8 for numbers and qualification.

### Slide 14 — JUnit logic live demo

Leave the deck and run from the repository root:

~~~bash
mvn -f backend/pom.xml -Dtest=SafetySignalEvaluatorTest test
~~~

Open SafetySignalEvaluatorTest. Show one threshold boundary and one repeated-missed-medication case. Distinct dates count; duplicate reports on one date do not. Do not call the configured thresholds clinically validated.

### Slide 15 — JUnit database integration live demo

Run:

~~~bash
mvn -f backend/pom.xml -Dtest=MedicationIntakeEventRepositoryTest test
~~~

Explain that the repository test boots a JPA test context, applies Flyway migrations against an isolated H2 database in PostgreSQL mode, writes an intake event, clears the persistence context and reloads the row. Point out preserved caregiver, recipient and medication references, states and timestamps.

The test database is isolated; this is not the live demo PostgreSQL database.

### Slide 16 — API testing with Postman

**The live demo is Postman desktop Collection Runner.** Open Postman, import:

**docs/testing/postman/rafeek-api.postman_collection.json**

Set the collection variable baseUrl to the local backend origin. Do not append /api; requests include that path. Run the eight folders from top to bottom without reordering them; later requests reuse tokens and resource IDs created by earlier scripts.

The collection covers authentication, recipients, daily notes, medications, safety signals, care plans, optional AI/BYOK and security/authorisation. Security cases use the second synthetic caregiver to validate isolation.

Important distinction: the CI workflow runs the Postman collection headlessly using Newman; the **presentation demonstration uses Postman desktop Collection Runner**, as requested. Do not describe the live demonstration as Newman.

Use a disposable database and synthetic data only. The BYOK folder fails closed when no provider key is configured; do not add a paid provider key for the presentation.

### Slide 17 — Selenium live demo

The Java Selenium suite has 27 JUnit 5 scenarios across English and Arabic and four viewport widths: 1280, 768, 390 and 320 CSS pixels. The total historical result is 216 executions across eight language/viewport profiles.

For the live demonstration, run the MT-14 lost-confirmation retry scenario in demo mode:

Windows PowerShell, from docs/testing/selenium:

~~~powershell
.\mvnw.cmd "-Dtest=NotesTest#mt14LostConfirmationAndRetry" "-Dqa.profiles=ar-320" "-Dqa.demo=true" test
~~~

Linux/macOS, from the same folder:

~~~sh
./mvnw "-Dtest=NotesTest#mt14LostConfirmationAndRetry" "-Dqa.profiles=ar-320" "-Dqa.demo=true" test
~~~

Requirements: JDK 21, Node.js 20+, npm and Chrome. The suite pins the Task 9 application revision and caches it under .qa-cache/.

**Critical evidence caveat:** the 216 passing executions were recorded on 2 December 2026 against pinned application revision 30b01f08bc51c8da2ed11bbc89dba1f3a73dfbe7, not the current presentation branch. Do not claim 216 current-branch passes unless the suite is rerun against the exact presentation target. The slide labels this as a pinned earlier revision.

### Slide 18 — defect register and manual retest

Open **docs/pitch/assets/defect-register.csv** and then the full report:

**docs/testing/defects/def-004-corrections-npe.md**

The register has 14 findings. DEF-004 is a historical, fixed backend-testing defect: typed correction on a note with a never-recorded observation previously returned HTTP 500. The fix canonicalised null observation states and was verified by 18/18 focused controller tests and the 700/700 backend suite.

**Do not pretend to reproduce the old HTTP 500. Do not stage a fake failure.** DEF-004 was found by backend testing, not by manual exploratory testing.

Instead, manually regress the fixed behaviour:
1. Sign in using a prepared synthetic caregiver.
2. Open a synthetic daily note with one observation set to Not recorded.
3. Add a typed correction to that field and save.
4. Reopen the note history.
5. Confirm the original note is unchanged and the correction appears as a separate traceable event.
6. Record the real observed result, environment/build and evidence in **docs/pitch/assets/manual-test-checklist.csv**.

The checklist currently has one test, MT-MAN-01, and its status is **NOT RUN**. Keep it that way until a person actually executes the manual regression. If it passes, record PASS and evidence. If it fails, record the exact expected/actual result and evidence, then create a new defect. Do not change DEF-004's historical status because of the manual demonstration.

### Slide 19 — live web application demo

Use the connected web application, not the standalone Android client. Prepare a synthetic caregiver account and recipient in advance.

Live sequence:
1. Sign in.
2. Select the prepared recipient.
3. Create a short daily note with synthetic observations.
4. Save and retrieve it from recipient history.
5. Add a correction.
6. Reopen the original note and show that it remains intact while the correction is separately visible and traceable.

Avoid external AI-provider calls during the demonstration. The proof is preservation of the original record plus a separate, traceable correction event.

### Slide 20 — dedicated closing and Q&A

Return to the deck after the live web demo. Leave the closing slide on screen; do not end on the workflow slide.

**Alaa's closing line:** “Care should never get lost in the handover. Rafeek keeps daily observations clear, corrections traceable, and care teams connected through a shared record. Thank you — we're happy to take your questions.” Pause, make eye contact and invite questions.

---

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

Keep executed results, coverage metrics, test inventory and historical pinned-revision results distinct.

| Evidence | Result shown in slide 13 | Provenance / qualification |
|---|---:|---|
| Backend JUnit suite | 700/700 passed; 0 failures; 0 errors | CI result recorded 2 Dec 2026, PR #1126 head |
| Postman API collection | 92/92 requests; 92 test scripts; 124 assertions; 0 failures | Historical CI snapshot recorded 2 Dec 2026. On 3 Dec the collection grew to 95 requests (deactivate alias, restore, edit-and-accept validation); take the new totals from the PR #1128 CI run before quoting them |
| JaCoCo line coverage | 93.2% (3,419 / 3,670) | Re-measured 3 Dec 2026 on `main`, 700/700 green; report in docs/testing/coverage/ |
| JaCoCo instruction coverage | 92.5% (17,782 / 19,228) | Re-measured 3 Dec 2026 on `main`; branch 76.5% (1,556 / 2,034) |
| JaCoCo branch coverage | 76.7% (1,560 / 2,034) | Report measured 19 Nov 2026 |
| JaCoCo method coverage | 93.8% (830 / 885) | Report measured 19 Nov 2026 |
| JaCoCo class coverage | 99.5% (212 / 213) | Report measured 19 Nov 2026 |
| Selenium | 216 passed across 8 profiles | Recorded 2 Dec 2026 against pinned revision 30b01f08…; not current-branch evidence |

**Generated deck still shows the 2 Dec / 19 Nov figures (not refreshed on 3 Dec).** Update these before the next rebuild, then run the three build scripts above: `build_chapter.py` (93.3% / 92.6% / 76.7%, `92 / 92`, 124 assertions), `update_chapter_html.py` and `update_chapter_docs.py` (the same coverage and Postman sentences). Use 93.2% / 92.5% / 76.5% for JaCoCo, and the verified totals from the PR #1128 CI run for Postman.

### Interpretation rules

- Backend JUnit's 700 tests already include the logic and database/integration tests demonstrated on slides 14 and 15. Do not add category counts to 700 as though they are disjoint suites.
- JaCoCo is a coverage measurement, not a test-pass count.
- The JaCoCo snapshot date (19 Nov) and JUnit/Postman CI snapshot date (2 Dec) are different. The user explicitly asked for no dates on slide 13; dates are in presenter notes and this handoff to preserve provenance.
- The Selenium 216-pass result belongs to the pinned earlier Task 9 app revision. Do not present it as evidence for the current presentation branch.
- A Postman request can pass when the expected response is an error such as 400, 401, 404, 409 or 422. Explain that assertions validate the contract, not simply that every request returns HTTP 200.
- A coverage percentage does not establish correctness, clinical validity or absence of defects.

### Related test inventory (not the slide 13 result grid)

docs/testing/README.md describes the broader project test inventory. It includes backend, web unit/static, Playwright, Android JVM/instrumentation and AI-evaluation testing. That inventory is wider than the four focused testing demonstrations in the presentation. Do not introduce its inventory figures onto slide 13 without checking their execution status and date.

For the capstone presentation the live demonstrations requested are:
- JUnit logic.
- JUnit repository/database integration.
- API regression in Postman desktop Collection Runner.
- Java Selenium browser workflow.

No separate Android testing section or Playwright demonstration is included in the core deck.

---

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

## 10. Validation completed on the latest visual revision

The latest presentation visual changes were validated before this handoff:

- PowerPoint opened through LibreOffice and exported to PDF.
- PDF and compressed PDF both contain 20 pages.
- PowerPoint contains 20 slides.
- Browser HTML contains 20 frames, IDs f1 through f20.
- Slide 13 was checked in the rendered PowerPoint export: 2×2 grid, current values present, no visible dates and no metric progress bars.
- Slide 18 was checked at presentation resolution: the report card and all three action cards fit, with no clipped body text.
- Slide 19 was checked at presentation resolution as a distinct live-demo slide: all six workflow cards and arrows are evenly aligned; the proof panel fits.
- Slide 20 was checked at presentation resolution: the closing statement, Rafeek mark, Thank you / Q&A text and photo-led composition fit without clipping.
- The earlier approved slides 1–6 were preserved during the continuation rebuild; their footer denominators show /20.
- Python source scripts compiled successfully.
- The visible slide 13 text was checked for date strings and metric bars.
- git diff --check passed on the visual revision.

### What was not executed

The work in this presentation-editing session was deck/document generation and visual validation. It did **not** run the application test suites, JUnit logic/integration tests, Postman collection, Selenium browser suite or the manual MT-MAN-01 regression. Do not state otherwise.

A Playwright package/browser was not available in the editing environment for browser-runtime verification of the HTML deck. The HTML received structural checks (frame count, text and slide IDs), but was not validated with an automated browser session in this work.

---

## 11. Browser presentation controls

Open docs/pitch/rafeek-pitch-deck.html in a modern browser. Keep its relative image paths intact.

Known keyboard controls:
- Right Arrow, Space or Page Down — next slide.
- Left Arrow or Page Up — previous slide.
- N — toggle presenter notes.
- Escape — close the presenter-note overlay.

The browser deck includes a slide counter, progress indicator, presenter/speaker metadata and note overlay. Press N during rehearsal to view the talk track without putting that text on the projected slide.

---

## 12. Known follow-ups and pre-rehearsal checklist

### Presentation timing now aligned

Slide 13 is labelled **Quality results · 0:50** in the slide notes, run of show, HTML metadata and speaking script. With the separate 0:20 closing slide, the planned deck runtime is **16:10** (4:00 opening + 12:10 continuation), excluding live setup delays and Q&A. The timing is maintained in `update_chapter_docs.py` so regeneration does not restore the earlier 0:40 label or 15:40 total.

### Next-session checklist

- [ ] Start with git status --short --branch; do not overwrite uncommitted user changes.
- [ ] Fetch origin and inspect current PR #1128 status before any branch reconciliation.
- [ ] Review the current PR mergeability and the branch divergence; calculate fresh ahead/behind counts and inspect the diff before deciding whether any branch update is necessary.
- [ ] Do not merge, force-push, close or retarget PR #1128 without explicit user approval.
- [x] Reconcile slide 13 to Quality results · 0:50; planned deck runtime is 16:10 including the new 0:20 closing slide.
- [ ] Review all 20 slides if any visual change affects shared helpers, footer spacing, typography or theme tokens.
- [ ] Review slides 13, 18, 19 and 20 after further edits; slide 20 is the dedicated final close.
- [ ] Keep the live API demo in Postman desktop Collection Runner; distinguish this from headless Newman CI execution.
- [ ] Reconfirm the 700 JUnit / 92 Postman / JaCoCo / Selenium figures and dates from their evidence sources before changing slide 13.
- [ ] Keep the Selenium pinned-revision caveat visible on slide 13 and in presenter notes unless a new run is made against the exact current target.
- [ ] Prepare the IDE, Postman desktop, browser, synthetic demo account and disposable database before rehearsal.
- [ ] Run the manual MT-MAN-01 regression only with synthetic data, then record the actual result and evidence. Until then, leave it as NOT RUN.
- [ ] Re-export full and compressed PDFs after final PowerPoint visual review.
- [ ] Check 20 slides / 20 HTML frames / 20 PDF pages, page numbering and text overflow.
- [ ] Run Python compile checks and git diff --check.
- [ ] Commit and push only the agreed changes to docs/depi-presentation-opening; check remote branch head afterwards.

---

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
- Use the official group code ONL5_SWD6_S2 on the team slide. The deck, HTML and build scripts still say “To be confirmed” and must be updated on the next rebuild.
- Do not invent customers, adoption, market size, revenue, clinical outcomes or performance claims.

**Presentation principle:** slides communicate the system structure and evidence; speakers explain the reasoning and demonstrate the real code and test tools. Keep every claim traceable to a source, every demo reproducible and every record synthetic.
