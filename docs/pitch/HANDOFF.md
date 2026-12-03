# Rafeek DEPI Presentation — Handoff

**Purpose:** This document hands the presentation work to the next editing session. It records the current state, the approved opening section, visual rules, build workflow, technical facts, and the recommended plan for the remaining presentation.


**Project:** Rafeek (رفيق) — DEPI Software Testing Track capstone, 2026

**Repository:** [alaa157/caregiver-daily-notes](https://github.com/alaa157/caregiver-daily-notes)

**Current branch:** `docs/depi-presentation-opening`

**Current commit at handoff:** `d0e9240`

**Pull request:** [#1128 — Rework DEPI presentation opening](https://github.com/alaa157/caregiver-daily-notes/pull/1128)

**Status:** PR open; not merged.

**Tooling constraint:** The user asked not to use Canva. Continue editing the source files in this repository; do not create or edit Canva designs.


---

## 1. Current state

The first six slides have been redesigned as the opening section of the DEPI presentation. They share one consistent visual system and are available in browser HTML, editable PowerPoint, and PDF exports.

The following files are part of the current PR:

- `docs/pitch/rafeek-pitch-deck.html` — browser presentation; includes slide navigation and speaker notes.
- `docs/pitch/rafeek-pitch-deck.pptx` — editable PowerPoint version.
- `docs/pitch/rafeek-pitch-deck.pdf` — PDF export.
- `docs/pitch/rafeek-pitch-deck-compressed.pdf` — smaller PDF export.
- `docs/pitch/opening-preview.png` — preview image for the redesigned opening.
- `docs/pitch/presenter-notes.md` — speaker-by-speaker notes and timings.
- `docs/pitch/speaking-script.md` — spoken script for the opening and later legacy sections.
- `docs/pitch/build_opening.py` — rebuilds the first six PowerPoint slides.
- `docs/pitch/update_opening_html.py` — updates the first six slides in the HTML deck.
- `docs/pitch/assets/depi-logo.png` — small DEPI logo extracted from the repository's `test_cases.pdf`.
- `docs/pitch/assets/logo-white.png`, `logo-horizontal-en.png`, `symbol.png` — raster brand assets generated for the PowerPoint.

**Important scope boundary:** only slides 1–6 have been redesigned and reviewed in this pass. Slides 7–15 still contain the previous deck's structure/content and should be treated as legacy material, not as approved continuation slides. Do not assume that their current narrative matches the user's updated presentation plan.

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

Work in the existing repository and branch. Do not recreate the deck in Canva or replace the repository's source files with an external design.

### Source-of-truth files

- PowerPoint slide construction: `docs/pitch/build_opening.py`
- HTML slide content: `docs/pitch/update_opening_html.py`
- HTML deck runtime, styling and navigation: `docs/pitch/rafeek-pitch-deck.html`
- Speaker content/timings: `docs/pitch/presenter-notes.md` and `docs/pitch/speaking-script.md`

The PowerPoint builder opens the existing 15-slide PPTX and rebuilds only slides 1–6. It uses `python-pptx` and `cairosvg`, and generates the brand PNGs from `docs/brand/the-gather/`. Do not reduce or recreate the presentation from scratch: preserving the existing deck's remaining slides is intentional.

The HTML updater replaces the first six slide sections in the existing HTML file. The browser deck uses the shared brand SVGs under `docs/brand/the-gather/` and the DEPI PNG under `docs/pitch/assets/`. Keep these relative paths intact when moving or previewing the HTML.

### Useful commands

From the repository root:

```bash
python docs/pitch/build_opening.py
python docs/pitch/update_opening_html.py
git status --short
```

After edits, render/open the HTML and PowerPoint and inspect every changed slide at presentation size. Re-export the PDF and compressed PDF only after the final slide layout has been checked. The current PDFs are already generated and committed; avoid overwriting them with stale exports.

The HTML deck supports keyboard navigation: **← / →** to move, **N** for presenter notes, **O** for overview, and **F** for fullscreen. Verify slide count, notes and numbering after any HTML changes.

### Before committing

- Confirm slides 1–6 still look the same unless the user specifically requests a change.
- Confirm slide numbers, presenter names, timings and transitions.
- Confirm DEPI logo remains small on slide 1.
- Check text overflow, line wrapping, image paths and footer alignment.
- Confirm all new content is supported by repository evidence.
- Run `git diff --check`, inspect `git diff`, then commit and push to the existing presentation branch.
- Keep the presentation PR open unless the user explicitly asks to merge.

## 5. Technical narrative for the next section

The user's intended presentation is an academic / technical DEPI demonstration, not a startup pitch. The next section should connect the Java concepts taught in the initiative to actual project code, then make testing the major focus.

### Recommended continuation

This is a working sequence for the next pass; adjust slide count if required, but keep this progression.

| Proposed slide | Subject | What the audience should understand |
|---|---|---|
| 7 | Main Java classes & OOP | How the controller, service, repository and entity collaborate; identify encapsulation, inheritance and abstraction |
| 8 | One important class: `DailyNoteService` | Walk through a real create-note request and explain validation, ownership, idempotency and transaction handling |
| 9 | PostgreSQL ERD | Show the important caregiver, recipient, note, correction, care-plan and medication relationships |
| 10 | Testing strategy | Explain risk-based test selection and the layers used to protect the key behaviours |
| 11 | Test results / quality scorecard | Show executed results and coverage percentages with dates and scope labels |
| 12 | JUnit logic testing | One focused example, the test's purpose, expected behaviour and a short terminal run |
| 13 | JUnit database / integration testing | One persistence example using the repository/JPA layer and a short terminal run |
| 14 | API testing with Postman / Newman | Explain real HTTP coverage, authentication/authorization and assertions; show a concise collection run |
| 15 | Selenium WebDriver testing | Explain user-facing browser coverage and demonstrate one scenario, with the revision caveat below |
| 16 | Web workflow demonstration & close | Login → choose recipient → create note → save → open history → add correction → show original preserved; conclude and take questions |

Do not force the remainder into the legacy 15-slide count if that makes the testing demonstrations cramped. The user explicitly wants a major testing section and a short live workflow demonstration.

### Main Java code flow to explain

Use a focused diagram, not a map of the whole codebase:

`NoteController → DailyNoteService → DailyNoteRepository → DailyNote`

Then show `DailyNote` associated with `Caregiver` and `CareRecipient`, and inheriting shared observation columns from `ObservationColumns`.

OOP concepts to make explicit:

- **Encapsulation:** private entity fields and controlled persistence/update behaviour.
- **Inheritance:** `DailyNote` extends `ObservationColumns`.
- **Abstraction:** `DailyNoteRepository` uses the `JpaRepository` contract.
- Do not include the AI client interface or AI implementations in this class diagram; the user explicitly requested that the presentation class diagram be AI-free.

### `DailyNoteService.create()` — suggested walkthrough

1. The caregiver identity is obtained from the authenticated context, not trusted from a client-supplied owner ID.
2. The service validates the note date and normalises the idempotency key.
3. It checks whether the same key was already used; a matching retry replays the same result, while a conflicting payload is rejected.
4. Within a transaction, it checks that the recipient belongs to the caregiver and is active.
5. It persists the daily note and audit event together.
6. If a concurrent request wins a unique-key race, it recovers by reading the already-created result in a fresh transaction.

This single example links Java service logic, OOP, API behaviour, database constraints, transactions, audit history and testing.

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
| Postman / Newman API regression | 92 requests, 92 test scripts, 124 assertions, 0 failures | Same 2 Dec 2026 CI run |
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

Repository evidence is under `docs/testing/postman/`; test guidance is in `docs/testing/README.md`. The Newman run executes HTTP requests against Spring Boot and PostgreSQL using synthetic test users and records. Emphasise API contracts, authentication, authorisation, ownership isolation, validation and assertions. Use the repository's documented setup command; use a disposable test database and never real caregiver data or real provider secrets.

**Selenium**

The Selenium guide is `docs/testing/selenium/README.md`. It describes 27 JUnit 5 browser scenarios across eight language/viewport profiles (EN/AR at 1280, 768, 390 and 320 widths), totalling 216 executions.

**Critical honesty caveat:** the reported 216-pass Selenium run was executed against a pinned Task 9 application revision (`30b01f08…`), not the current main revision. Do not present it as proof that all 216 tests currently pass against the latest main branch. Either rerun/port the suite against the current presentation target before claiming current coverage, or label the exact pinned revision in the slide and presenter notes.

## 8. Demo recommendation and team handoff

### Prefer the web application for the live product workflow

Use the web app for the main live walkthrough:

`React / TypeScript → REST API → Java Spring Boot → PostgreSQL`

That path makes the Java backend, API, persistence and testing concepts visible — exactly what the DEPI Software Testing presentation needs to demonstrate.

The Android app is a standalone, local-first Kotlin / Jetpack Compose application backed by Room. It does not depend on the connected backend path. Showing it as the main demo would hide the Java/PostgreSQL flow. It can still be mentioned briefly or used as a static comparison if asked.

### Suggested live workflow

Use synthetic data only:

1. Sign in with a prepared demo caregiver.
2. Select a prepared care recipient.
3. Create a daily note with a small set of non-sensitive synthetic observations.
4. Save the note and show the resulting record.
5. Open the recipient's history and retrieve the saved date.
6. Add a correction / addendum.
7. Show that the original note remains intact and the correction is separately traceable.

Prepare the demo account, recipient and synthetic note in advance. Avoid depending on an external AI provider or network-backed AI call during the live workflow.

### Suggested speaker distribution

The opening six slides are currently assigned to Alaa. For the rest, a practical split that reflects actual responsibilities is:

- **Alaa:** opening, Java stack, class diagram/OOP narrative, `DailyNoteService` deep dive, overall testing narrative and close; this preserves the larger speaking share requested by the project lead.
- **Ebrahim:** backend class relationships, PostgreSQL ERD and database/integration test.
- **Mohamed:** JUnit logic demonstration, API/Postman testing, authentication and security checks.
- **Mahmoud:** browser/UI perspective, Selenium demonstration and the web workflow.

This is a proposed distribution, not a locked assignment. Confirm with the team before finalising speaker labels.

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

At handoff:

- Presentation branch: `docs/depi-presentation-opening`
- Presentation commit: `d0e9240`
- Presentation PR: [#1128](https://github.com/alaa157/caregiver-daily-notes/pull/1128), open and unmerged.
- Diagram PR: [#1127](https://github.com/alaa157/caregiver-daily-notes/pull/1127), open and unmerged on its own branch.
- Git working tree was clean before this handoff file was added.
- PR #1128 checks at the time of inspection: backend passed, Docker passed, Postman API regression passed, frontend pending. Recheck because statuses can change.

### Next-session checklist

- [ ] Read this handoff before editing.
- [ ] Check out `docs/depi-presentation-opening` and pull the latest branch.
- [ ] Review the opening preview and retain the agreed visual system.
- [ ] Confirm/replace the official DEPI group code once known.
- [ ] Check PR #1127 and bring the simplified AI-free class and backend ERD diagrams into the presentation branch.
- [ ] Design slide 7 around the main Java classes and OOP concepts.
- [ ] Design slide 8 around `DailyNoteService.create()`.
- [ ] Design slide 9 around the current backend PostgreSQL ERD, not the legacy account-centric ERD.
- [ ] Build the risk-based testing section and the four requested test demonstrations.
- [ ] Verify every statistic against source docs or a recent CI run; label evidence dates and revision scope.
- [ ] Prepare the synthetic-data web demo.
- [ ] Update HTML, PPTX, presenter notes and speaking script together.
- [ ] Render and inspect the whole deck, then regenerate PDFs and preview images.
- [ ] Run `git diff --check`, commit and push to PR #1128. Keep it open until the user reviews it.

**Presentation principle:** make the slides show the structure and evidence; let the speakers explain the reasoning. Keep the visual system calm, the technical diagrams selective, and every testing claim reproducible.
