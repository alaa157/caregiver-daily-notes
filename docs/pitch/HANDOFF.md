# Rafeek DEPI Presentation — Handoff

**Purpose:** This document hands the presentation work to the next editing session. It records the current state, the approved opening section, visual rules, build workflow, technical facts, and the recommended plan for the remaining presentation.


**Project:** Rafeek (رفيق) — DEPI Software Testing Track capstone, 2026

**Repository:** [alaa157/caregiver-daily-notes](https://github.com/alaa157/caregiver-daily-notes)

**Current branch:** `docs/depi-presentation-opening`

**Working base commit before continuation edits:** `b18daa7`

**Continuation revision:** see the latest commit on `docs/depi-presentation-opening`

**Pull request:** [#1128 — Rework DEPI presentation opening](https://github.com/alaa157/caregiver-daily-notes/pull/1128)

**PR status:** updated on branch `docs/depi-presentation-opening`; PR #1128 remains open and unmerged.

**Tooling constraint:** Do not use Canva. Continue editing the source files in this repository. The live API demo uses Postman desktop Collection Runner.


---

## 1. Current state

The presentation now contains **19 slides**. Slides 1–6 are the approved opening and remain visually unchanged apart from the corrected total-slide footer (19). Slides 7–19 are the new continuation: architecture, Java class relationships, a live DailyNoteService code handoff, database overview and ERD, testing strategy, a four-panel quality-results slide, four live testing demonstrations, a defect/manual-retest report, and the web application demo.

The editable deck, browser deck, notes, script and presentation assets are maintained on branch `docs/depi-presentation-opening`. PR #1128 remains open for review.

**Latest visual revision in this working session:** slide 13 now uses a balanced 2×2 results grid inspired by the previous deck; slides 18–19 have corrected card sizing, spacing and alignment. The visible results slide has no dates or coverage bars. The date provenance remains in the speaker notes.

### Current presentation files

- docs/pitch/rafeek-pitch-deck.html — 19-slide browser presentation with keyboard navigation and speaker notes.
- docs/pitch/rafeek-pitch-deck.pptx — 19-slide editable PowerPoint.
- docs/pitch/rafeek-pitch-deck.pdf and docs/pitch/rafeek-pitch-deck-compressed.pdf — 19-slide exports regenerated after visual review.
- docs/pitch/presenter-notes.md — updated 19-slide run of show and presenter guidance.
- docs/pitch/speaking-script.md — updated spoken script for slides 1–19.
- docs/pitch/build_opening.py — rebuilds slides 1–6 only.
- docs/pitch/update_opening_html.py — updates slides 1–6 in HTML and preserves the current later notes/script sections.
- docs/pitch/build_chapter.py — replaces legacy PowerPoint slides 7–15 with the new continuation slides 7–19; it preserves slides 1–6.
- docs/pitch/update_chapter_html.py — replaces HTML slides 7–19 while preserving the opening.
- docs/pitch/update_chapter_docs.py — refreshes the continuation in presenter notes and speaking script.
- docs/pitch/assets/backend-class-diagram.* — AI-free presentation class diagram copied from the backend diagram branch.
- docs/pitch/assets/backend-postgresql-erd.* — presentation ERD based on backend Flyway migrations.
- docs/pitch/assets/defect-register.csv — 14-item register exported for the presentation.
- docs/pitch/assets/manual-test-checklist.csv — not-yet-executed manual regression record template for the live demonstration.

**Opening boundary:** do not redesign or replace slides 1–6. The new continuation is deliberately separate so the opening builder and continuation builder can be run independently.

## 2. Approved opening — slide-by-slide

All six opening slides are currently assigned to **Alaa Shehata**.

| Slide | Title / purpose | Main content | Speaking time |
|---|---|---|---:|
| 1 | Cover & introduction | Rafeek logo, tagline, DEPI Software Testing Track / Capstone 2026, small DEPI logo, presenter identity | 0:30 |
| 2 | Team & supervision | Four team members, concise responsibilities, supervisor Mina Yonan, training partner GlobalKnowledge, group-code placeholder | 0:35 |
| 3 | The problem | Scattered observations, incomplete handovers, difficult-to-reconstruct history | 0:40 |
| 4 | The solution | Record → preserve → retrieve → hand over; clear non-diagnostic boundary | 0:45 |
| 5 | Core capabilities | Daily observations, Arabic/English, recipient history, traceable corrections, medication tracking, deterministic safety cues | 0:45 |
| 6 | Technology stack | Java 21 / Spring Boot backend highlighted; security, persistence, database, build/test tools; React web and standalone Kotlin Android clients | 0:45 |

**Opening runtime:** approximately 4 minutes.

### Opening story and approved wording principles

- Introduce Rafeek as a bilingual daily-care documentation and continuity platform.
- Explain the problem without inventing market statistics or prevalence figures.
- Describe the product as helping caregivers capture, preserve and review records.
- Emphasise that original notes remain intact and later corrections are traceable.
- Describe safety signals as deterministic backend cues for caregiver review, not diagnosis.
- State that the system is care-support documentation, not medical advice or a diagnostic system.
- Use synthetic data only in slides, screenshots, examples and live demonstrations.

### Team details used on slide 2

| Member | Role | Responsibility summary |
|---|---|---|
| Alaa Shehata | Project Lead & Maintainer | Architecture, backend services, Android, testing strategy and release engineering |
| Ebrahim Ahmed | Backend Engineering | Daily-notes API, validation, record history and structured-signal contracts |
| Mahmoud Hewidy | Frontend Engineering | React / TypeScript workflows, accessibility and Arabic RTL experience |
| Mohamed Hemdan | Backend & Security | Authentication, JWT security, care plans and append-only audit logging |

Supervisor: **Mina Yonan**. Training partner: **GlobalKnowledge**. The official DEPI group code has not been supplied; slide 2 deliberately says **“To be confirmed”**. Replace this only with the official value.

## 3. Visual system — preserve it on every new slide

The opening uses a restrained, editorial, academic/technical style. Keep the remaining slides recognisably part of the same deck.

### Palette

| Token | Hex | Intended use |
|---|---|---|
| Pine | `#285B45` | Section labels, accents, key technical emphasis |
| Dark green | `#1D4635` | Cover / strong dark panels |
| Clay | `#C77F68` | Small numbers, highlights and accent rules |
| Light clay | `#E0A08C` | Accents on dark backgrounds |
| Ink | `#213B32` | Main headings and primary text |
| Off-white | `#FAFAF6` | Light slide background |
| Muted | `#59695F` | Supporting text |
| Border | `#DDE4D8` | Fine borders and dividers |
| Soft sage | `#EEF2E8` | Alternate backgrounds and subtle panels |
| White | `#FFFFFF` | Cards and contrast surfaces |

**Typeface:** DM Sans. Preserve the current 16:9 slide canvas and generous spacing.

### Layout rules

1. Use one small uppercase kicker above a clear, concise headline.
2. Keep headlines short enough to read immediately from a projector.
3. Use cards only to group related information; avoid dense paragraphs.
4. Use a light background for most technical slides. Reserve dark green for the cover or one deliberate emphasis slide.
5. Use clay sparingly for numbering/highlights, not as a large text colour.
6. Keep the footer consistent: thin divider, Rafeek brand mark, section label and slide number.
7. Prefer one main idea per slide. Put the fuller explanation in presenter notes.
8. Diagrams must be simplified for a room presentation: readable at a distance, with labels limited to what the speaker will explain.
9. Do not add decorative icons, gradients, extra colours or unrelated stock imagery that changes the visual language.
10. Arabic text must render correctly; retain the existing brand treatment and avoid mixing incompatible fonts.

### Cover logo treatment

The DEPI logo is intentionally small and secondary to the Rafeek identity. Its source asset is `docs/pitch/assets/depi-logo.png`. Keep it on the cover; do not enlarge it until it competes with the project title/logo.

## 4. Repository editing and build workflow

Work in the existing repository and branch. Do not recreate the deck in Canva or replace repository sources with an external design.

### Source-of-truth and build commands

From the repository root:

~~~bash
# Approved opening only (slides 1–6)
python docs/pitch/build_opening.py
python docs/pitch/update_opening_html.py

# Continuation only (slides 7–19)
python docs/pitch/build_chapter.py
python docs/pitch/update_chapter_html.py
python docs/pitch/update_chapter_docs.py

git status --short
~~~

build_opening.py opens the existing PPTX and rebuilds only the first six slides. Its footer denominator is 19 so the approved opening remains consistent with the full deck.

build_chapter.py removes the old legacy slides 7–15 and adds the new slides 7–19. It does not recreate the opening; it only corrects the opening footer total to 19. It uses the PNG diagrams in docs/pitch/assets/.

update_chapter_html.py replaces the HTML slide sections 7–19 and leaves the first six slide designs untouched. The browser deck computes its counter from the frame count, so it must report 19 slides after the update.

update_chapter_docs.py updates the continuation notes and speaking script. Run it only after a deliberate script change, because it replaces the notes/script tail starting at slide 7.

The HTML deck uses relative paths to brand assets under docs/brand/the-gather/ and continuation diagrams under docs/pitch/assets/. Keep these paths intact.

### Final review and export

- Render the PPTX and HTML at presentation size; inspect all changed slides, particularly the two diagrams and the manual-report slide.
- Check slide count, slide numbering, speaker labels, note overlay, image paths and text overflow.
- Re-export the PDF and compressed PDF only after visual review. Existing PDF exports may still represent the old 15-slide deck.
- Run git diff --check, inspect the complete diff, and keep the presentation PR open until the user has reviewed it.

## 5. Approved continuation — slide-by-slide

The presentation is an academic / technical DEPI Software Testing demonstration, not a startup pitch. Keep the technical story high-level on the slides; presenters leave the deck to show the IDE and test tools live. No source code is embedded in the slides.

| Slide | Subject | Purpose / live handoff |
|---|---|---|
| 7 | Application architecture | One overview of connected React → REST → Spring Boot → PostgreSQL, with Android shown separately as local-first / Room. The main demo follows the connected web path. |
| 8 | Java class diagram | One AI-free backend class diagram. Explain controller → service → repository → entity and identify encapsulation, inheritance and abstraction at a high level. |
| 9 | DailyNoteService | Dedicated service overview slide. Leave the deck and show DailyNoteService.java live in the IDE: create(), recoverCreate() and append(). Explain identity, validation, idempotency, ownership, transaction/audit and retry recovery. |
| 10 | Database overview | One high-level slide for PostgreSQL, JPA/Hibernate, Flyway and data integrity. |
| 11 | PostgreSQL ERD | One separate ERD slide based on backend Flyway migrations. Show 9 core tables; 3 supporting tables are omitted from the presentation diagram. |
| 12 | Testing approach | Risk-based overview of JUnit logic, JUnit integration, Postman API and Selenium browser coverage. |
| 13 | Quality results | A 2×2 evidence grid modelled on the previous deck: JUnit, JaCoCo, Postman and Selenium. No visible run dates or horizontal metric bars; exact snapshot dates stay in presenter notes. |
| 14 | JUnit logic live demo | Leave the deck and run SafetySignalEvaluatorTest. |
| 15 | JUnit database/integration live demo | Leave the deck and run MedicationIntakeEventRepositoryTest. |
| 16 | API live demo — Postman | Leave the deck and run the collection in Postman desktop Collection Runner. |
| 17 | Selenium live demo | Leave the deck and run the selected Java Selenium browser scenario. State the pinned-revision caveat for the 216-execution historical result. |
| 18 | Defect register + manual regression | Open the 14-item CSV defect register, inspect the DEF-004 report, then manually retest the fixed correction flow using synthetic data and record the actual result in the manual checklist. |
| 19 | Web application demo + close | Sign in, select recipient, create and retrieve a note, add a correction, show original preserved and correction traceable; close. |

### DailyNoteService live code walkthrough

Use the actual class in backend/src/main/java/com/caregiver/notes/DailyNoteService.java. Do not paste source code onto the slide.

1. create() gets the caregiver ID from the authenticated context.
2. It validates the note date and normalises the idempotency key.
3. A matching key replays the existing result; a conflicting payload is rejected.
4. It verifies the recipient is owned by the caregiver and active.
5. It saves the note and audit event in one transaction.
6. If concurrent requests race on the unique key, recoverCreate() reads and returns the winning committed record.
7. append() creates a separate traceable addendum rather than overwriting the original note.

### Diagram sources

The simplified PlantUML diagrams were prepared on the separate backend-diagram branch and copied into docs/pitch/assets/ for the presentation. Keep the class diagram and PostgreSQL ERD AI-free. Do not substitute the legacy docs/diagrams/erd/05-erd.puml; it describes a different data model.

### Live testing demonstrations

- **JUnit logic:** mvn -f backend/pom.xml -Dtest=SafetySignalEvaluatorTest test
- **JUnit integration:** mvn -f backend/pom.xml -Dtest=MedicationIntakeEventRepositoryTest test
- **Postman:** open docs/testing/postman/rafeek-api.postman_collection.json in Postman, set baseUrl, then use Collection Runner in the documented request order. Use a disposable database and synthetic data only. The collection has eight folders; BYOK is fail-closed without a provider key.
- **Selenium:** use the Java suite in docs/testing/selenium/. The 216 execution result recorded on 2 Dec 2026 belongs to the pinned Task 9 revision 30b01f08…, not the current presentation target. Do not claim current-revision success unless rerun on that exact target.
- **Manual retest:** DEF-004 is a historical fixed defect discovered by backend testing, not a manually discovered defect. Use its report as a report-writing example, then manually verify the fix. Do not stage or claim the old HTTP 500 is still present.

### Report and manual-test demonstration

Open docs/pitch/assets/defect-register.csv for the 14 documented findings. The full Markdown reports remain under docs/testing/defects/. Use docs/pitch/assets/manual-test-checklist.csv to record the live manual regression: synthetic note with a Not recorded observation → typed correction → save → reopen history → verify original unchanged and correction shown as a separate event. The checklist begins as NOT RUN; record PASS/FAIL and the actual observed evidence during rehearsal or presentation.

## 6. Diagram references and important ERD warning

The simplified PlantUML diagrams were prepared separately on **PR #1127**:

- [PR #1127 — backend class diagram and PostgreSQL ERD](https://github.com/alaa157/caregiver-daily-notes/pull/1127)
- Branch: `docs/backend-uml-diagrams`
- Latest branch commit recorded at handoff: `90b921f`

Files on that branch:

- `docs/diagrams/class/06-backend-classes.puml`
- `docs/diagrams/class/06-backend-classes.svg`
- `docs/diagrams/class/06-backend-classes.png`
- `docs/diagrams/erd/06-backend-postgresql-erd.puml`
- `docs/diagrams/erd/06-backend-postgresql-erd.svg`
- `docs/diagrams/erd/06-backend-postgresql-erd.png`

**PR #1127 is separate from presentation PR #1128 and was still open at handoff.** The presentation branch was based on `main`; do not assume the diagram files are already present in the presentation branch. Before using them, merge the diagram PR into `main` and update the presentation branch, or deliberately port the exact diagram assets/sources into the presentation branch.

**Do not use `docs/diagrams/erd/05-erd.puml` as the backend PostgreSQL ERD.** It describes a different account/local-first data model and is not aligned with the current backend schema. The presentation ERD must be based on the backend Flyway migrations.

The simplified presentation ERD focuses on the core relationships; the full backend schema contains 12 tables. The source diagram deliberately leaves some supporting tables out of the visual to keep it readable. Explain the main relationships, not every column or constraint.

## 7. Testing evidence and how to present it honestly

Testing must be the centrepiece of the DEPI presentation. Keep the evidence separated by test category and avoid adding counts that overlap.

### Verified figures available at handoff

| Evidence | Result | Date / qualification |
|---|---:|---|
| Backend JUnit suite | 700 executed, 700 passed, 0 failures, 0 errors | CI run on 2 Dec 2026, PR #1126 head |
| Postman API collection regression | 92 requests, 92 test scripts, 124 assertions, 0 failures | Same 2 Dec 2026 CI run |
| Backend line coverage | 93.3% | JaCoCo report last verified 19 Nov 2026 |
| Backend instruction coverage | 92.6% | JaCoCo report last verified 19 Nov 2026 |
| Backend branch coverage | 76.7% | JaCoCo report last verified 19 Nov 2026 |
| Backend method coverage | 93.8% | JaCoCo report last verified 19 Nov 2026 |
| Backend class coverage | 99.5% | JaCoCo report last verified 19 Nov 2026 |
| Selenium browser suite | 216 passed across 8 profiles | Recorded 2 Dec 2026, but for a pinned earlier Task 9 revision; see warning below |

The JUnit suite's 700 executed result already includes its logic and database/integration tests. **Do not add category test counts on top of 700** unless the slide explicitly explains those are subsets.

Coverage percentages and the 700-test result have different evidence timestamps. Label the dates on the slide or speaker notes instead of implying that all figures came from one run.

### Demonstrations the user wants

**JUnit logic test**

Candidate: `SafetySignalEvaluatorTest`
Command from repository root:

```bash
mvn -f backend/pom.xml -Dtest=SafetySignalEvaluatorTest test
```

Explain deterministic rule behaviour and expected results. Do not claim that thresholds are clinically validated.

**JUnit database / integration test**

Candidate: `MedicationIntakeEventRepositoryTest`
Command:

```bash
mvn -f backend/pom.xml -Dtest=MedicationIntakeEventRepositoryTest test
```

This exercises JPA repository persistence using the test database setup. Explain what is stored, what relationship/ownership behaviour is checked, and what passing means.

**API testing**

Repository evidence is under `docs/testing/postman/`; test guidance is in `docs/testing/README.md`. The Postman collection is the API regression artifact; the presentation demonstrates it interactively in Postman Collection Runner. Emphasise API contracts, authentication, authorisation, ownership isolation, validation and assertions. Use a disposable test database and never real caregiver data or real provider secrets.

**Selenium**

The Selenium guide is `docs/testing/selenium/README.md`. It describes 27 JUnit 5 browser scenarios across eight language/viewport profiles (EN/AR at 1280, 768, 390 and 320 widths), totalling 216 executions.

**Critical honesty caveat:** the reported 216-pass Selenium run was executed against a pinned Task 9 application revision (`30b01f08…`), not the current main revision. Do not present it as proof that all 216 tests currently pass against the latest main branch. Either rerun/port the suite against the current presentation target before claiming current coverage, or label the exact pinned revision in the slide and presenter notes.

## 8. Demo recommendation and team handoff

### Prefer the web application for the live product workflow

Use the web app for the final live walkthrough:

React / TypeScript → REST API → Spring Boot → PostgreSQL

This is the connected path that makes the Java backend, API, persistence and testing narrative visible. The Android app is a standalone, local-first Kotlin / Jetpack Compose application backed by Room; it can be mentioned as a separate client, but it should not be the main demo.

### Final live workflow

Use synthetic data only:

1. Sign in with a prepared demo caregiver.
2. Select a prepared care recipient.
3. Create a short daily note with synthetic observations.
4. Save the note and retrieve it from recipient history.
5. Add a correction.
6. Reopen the original note and show that it remains intact while the correction is separately visible and traceable.

Prepare the demo account, recipient and synthetic note in advance. Avoid external AI-provider calls during the live workflow.

### Suggested speaker distribution

- **Alaa:** slides 1–7 and 9; class/service narrative, code walkthrough and closing voice.
- **Ebrahim:** class diagram, database overview and ERD; JUnit integration live demo.
- **Mohamed:** testing strategy, JaCoCo, JUnit logic, Postman live demo and defect/report walkthrough.
- **Mahmoud:** Selenium live demo and final web application workflow.

This remains a suggested split; confirm with the team before final rehearsal.

## 9. Accuracy, scope and content guardrails

- Synthetic data only. Do not include actual personal, patient or caregiver records in the deck or demos.
- Rafeek is a care-support documentation tool. Do not describe it as a medical device, diagnostic product, treatment recommendation engine or clinically validated monitoring system.
- Distinguish observed test outcomes from test inventory, planned runs and coverage percentages.
- Do not reuse outdated metrics from the legacy deck without checking the current testing documentation/CI.
- The defect register had 14 entries in the newer evidence, not the old deck's eight. Recheck the current source before adding a defect count to slides.
- Do not use claims about revenue, market size, adoption, customers or clinical outcomes without independent evidence and explicit approval.
- No Android test section or Playwright demonstration in the core presentation; the user asked to focus on JUnit logic, JUnit database/integration, API testing and Selenium.
- Keep AI out of the class diagram and the PostgreSQL ERD. The user specifically asked for AI-free versions of both diagrams. Do not reintroduce AI classes or AI tables into these diagrams.
- The opening capability slide's deterministic safety-cue statement is not an AI claim; it refers to backend rule-based signals and should retain its caregiver-review / non-diagnostic qualification.
- Keep the group code as a placeholder until the official code is supplied.

### Repository references for further verification

- Project README: `README.md`
- Main service: `backend/src/main/java/com/caregiver/notes/DailyNoteService.java`
- Backend migrations: `backend/src/main/resources/db/migration/`
- Testing overview: `docs/testing/README.md`
- Postman collection and environment guidance: `docs/testing/postman/`
- Selenium guide: `docs/testing/selenium/README.md`
- Current presentation assets and source: `docs/pitch/`

## 10. Pull request and continuation checklist

Current work is on `docs/depi-presentation-opening`, latest continuation changes, pushed to PR #1128. The PR remains open; do not merge unless the user explicitly asks.

### Next review checklist

- [ ] Confirm slides 1–6 remain visually unchanged; their footer total should read 19.
- [ ] Review slides 7–19 in both PPTX and HTML.
- [ ] Review the class diagram and PostgreSQL ERD at presentation size.
- [ ] Confirm DailyNoteService is shown live in the IDE, not as source code on the slide.
- [ ] Confirm slides 14–17 each hand off to a distinct live demonstration.
- [ ] Confirm the API demonstration uses Postman desktop Collection Runner.
- [ ] Confirm the manual checklist is marked NOT RUN until someone executes it; record actual live outcome only.
- [ ] Recheck all test counts, dates and revision caveats before rehearsal.
- [ ] Prepare synthetic accounts and disposable databases; keep credentials and provider keys off-screen.
- [ ] Re-export the PDF and compressed PDF only after final visual review of the 19-slide deck.
- [ ] Review the pushed continuation in PR #1128 and request team feedback. Keep the PR open until the user approves; do not merge without explicit instruction.

**Presentation principle:** make slides show structure and evidence; let the speakers explain the reasoning and leave the deck for the real code and test tools. Keep the diagrams selective, the API demo in Postman desktop UI, and every testing claim reproducible.
