# Rafeek — DEPI Presentation Presenter Notes

**15 slides · 25:00 planned runtime · DEPI Software Testing Track · Capstone**

Companion to rafeek-pitch-deck.pptx, rafeek-pitch-deck.pdf and rafeek-pitch-deck.html.

## Spoken script and screen operation

The spoken presentation is in natural Egyptian Arabic. Use [the master Arabic script](speaking-script-egyptian-arabic-final.md) as the source of truth, and share the four individual files in [presenter-scripts/](presenter-scripts/). Alaa is the only screen operator throughout. The master script marks every switch between PowerPoint, GitHub, the web app, the test-case PDF, Terminal, Postman, Selenium and the defects PDF.

External report cues: test-case PDF page 6 (footer Page 5 of 61), showing TC-KEY-006; defects PDF page 3 of 6, showing DEF-004.

## Run of show

| # | Slide / segment | Narrator / speaker | Time | Live / report cue |
|---:|---|---|---:|---|
| 1 | Slide 1 — Cover | Alaa Shehata | 0:30 | Welcome |
| 2 | Slide 2 — Team & supervision | Alaa Shehata alone | 1:15 | Alaa introduces all four team members and coordination responsibilities in one continuous turn |
| 3 | GitHub repository | Alaa Shehata | 0:45 | Repository overview |
| 4 | Slide 3 — The problem | Mahmoud Hewidy | 1:00 | Scattered observations, incomplete handovers, difficult-to-reconstruct history |
| 5 | Slide 4 — Solution & capabilities | Mahmoud Hewidy | 1:30 | Alaa operates the short web-app preview; Mahmoud is the only speaker |
| 6 | Slide 5 — Tech stack & architecture | Ebrahim Ahmed | 1:15 | Hands over to Alaa |
| 7 | Slide 6 — OOP design & daily-note workflow | Alaa Shehata | 2:30 | Class-diagram inset; controller → service → repository / audit |
| 8 | Slide 7 — PostgreSQL ERD | Alaa Shehata | 1:15 | Caregiver / recipient ownership, notes, corrections and medications |
| 9 | Slide 8 — Testing approach | Mahmoud Hewidy | 1:15 | Leads into the documented test cases |
| 10 | Key Test Cases PDF | Ebrahim Ahmed | 0:45 | PDF page 6 (footer Page 5 of 61), TC-KEY-006 |
| 11 | Slide 9 — JUnit logic demo | Mohamed Hemdan | 1:45 | Narrator: Mohamed; screen driver: Alaa |
| 12 | Slide 10 — JUnit integration demo | Ebrahim Ahmed | 1:45 | Narrator: Ebrahim; screen driver: Alaa |
| 13 | Slide 11 — Postman desktop demo | Alaa Shehata | 2:15 | Narrator and screen driver: Alaa |
| 14 | Slide 12 — Java Selenium demo | Mahmoud Hewidy | 2:00 | Narrator: Mahmoud; screen driver: Alaa |
| 15 | Slide 13 — Defect register & report | Mohamed Hemdan alone | 2:00 | Mohamed covers all 14 findings and DEF-004; no second speaker |
| 16 | Slide 14 — Connected web app demo | Alaa Shehata | 4:15 | Narrator and screen driver: Alaa |
| 17 | Slide 15 — Closing | Alaa Shehata | 0:30 | Thank the team and invite Q&A |

**Slides: 25:00** · Add about 1:30 for GitHub and the formal test-case report, plus brief window switches. Target about 27:00 before Q&A.

## What changed from the previous 20-slide version

- Slides 1–2 are retained from the original 20-slide deck; only their footer counter denominator changes to /15.
- The problem slide remains slide 3; the solution workflow and capability summary are combined as slide 4.
- The technology stack and application architecture are combined as slide 5.
- Slide 6 combines the six-step daily-note workflow with the Java class diagram as an inset and concept-level OOP explanation.
- Slide 7 is the PostgreSQL ERD. The database overview is removed; the slide focuses on ownership, corrections and medication relationships.
- Slide 8 moves the testing strategy to directly precede the demonstrations.
- Slides 9–12 are JUnit logic, JUnit integration, Postman and Selenium demonstrations.
- The old aggregate quality-results slide (700 / JaCoCo) remains omitted.

## Evidence integrity and demo safety

- The deck intentionally contains no 700-test total or JaCoCo coverage percentages. Do not reintroduce them in speech.
- Java stack slide keeps Maven and JUnit 5 but omits JaCoCo.
- Slide 12 now demonstrates two current-app Java Selenium cases: TC-AUTH-003 creates a synthetic account and verifies HTTP 201, stored session and Caregiver workspace access; TC-AUTH-004 resubmits that email and verifies HTTP 422 / DUPLICATE_EMAIL, the accessible translated alert, and no authenticated session.
- The preview backend uses an in-memory H2 database; synthetic accounts are ephemeral and are removed when that preview backend restarts. Passwords are generated per run and never printed or persisted.
- The two live signup cases pass together with 2 tests, 0 failures and 0 errors. Keep the spoken demo focused on these current-app results.
- Use synthetic caregivers, recipients and records only. Never show real care-recipient data, passwords, JWT tokens or provider keys.
- DEF-004 is a historical fixed defect. Explain the original failure and verified fix; do not stage the old HTTP 500.
- Keep safety cues framed as caregiver-review signals, not diagnosis or clinical validation.
- The Android application is standalone and local-first with Room; do not imply it is another online client connected to the Spring Boot backend.

## Slide-specific presenter cues

### Slide 1 — Cover
Original cover retained. Introduce Rafeek as a bilingual daily-care documentation and continuity platform.

### Slide 2 — Team & supervision
Original team slide retained. Alaa is the only speaker and introduces all four members, their responsibilities, the supervisor, training partner and official group code ONL5_SWD6_S2. Other team members do not speak on this slide.

### Slide 3 — The problem
Narrator: Mahmoud Hewidy. Open with scattered observations, incomplete handovers and difficult-to-reconstruct history. Do not make prevalence claims.

### Slide 4 — Solution & capabilities
Narrator: Mahmoud Hewidy; Alaa operates the short web-app preview. The top row shows the cycle: RECORD → PRESERVE → RETRIEVE → HAND OVER. The lower row groups the original six capabilities:
- Daily record: mood, appetite, sleep, mobility, pain, falls, medication status and free text.
- Bilingual care: Arabic / English, RTL / LTR and mixed-language text.
- History & safety: recipient history, intake events and deterministic caregiver-review cues.
Keep the care-support / non-diagnostic disclaimer.

### Slide 5 — Tech stack & application architecture
Narrator: Ebrahim Ahmed. Explain the connected web architecture:
React 18 / TypeScript → HTTPS REST API / JWT → Java 21 / Spring Boot 3.3.4 → PostgreSQL / Flyway.
The backend stack also uses Spring Security, Spring Data JPA and Hibernate. Maven builds the application and JUnit 5 runs tests.
Android is separate: Kotlin / Jetpack Compose and local-first Room storage.

### Slide 6 — OOP design & daily-note workflow
Narrator: Alaa Shehata. Use the left column to narrate the six steps from request to traceable correction. Use the right inset to connect the path to the Java class model:
- NoteController receives the REST request.
- DailyNoteService applies identity, validation and ownership rules.
- DailyNoteRepository persists or retrieves the note.
- AuditService records the successful change.
- Caregiver → CareRecipient → DailyNote shows ownership and association.
Name the three concepts explicitly: Encapsulation (protecting data), Inheritance (reusing shared fields), and Abstraction (hiding implementation details). Keep the explanation concept-level; do not read class names or every field/method. Emphasise the transaction, matching safe retry, conflict rejection and append-only correction.

### Slide 7 — PostgreSQL ERD
Narrator: Alaa Shehata. Explain caregiver → recipient → notes, addenda/correction events, medication records and intake events. Emphasise the ownership relationships and how the separate correction records preserve the original note. Three supporting tables are omitted from the visual.

### Slide 8 — Testing approach
Narrator: Mahmoud Hewidy. Connect each risk with the corresponding layer: JUnit logic, JUnit integration, Postman API contracts, and Java Selenium browser workflows. The key targets are ownership, safe retries, corrections and bilingual responsive use. The Android client also has local unit tests and instrumented UI tests for offline flow, note editing, history and RTL; the live demonstrations in this presentation focus on the web/backend path. This slide should lead into the documented test-case report, then the unit-test demos.

### Slide 9 — JUnit logic live demo
Narrator: Mohamed Hemdan. Alaa Shehata operates the shared screen and runs the JUnit test class; Mohamed narrates the representative method shown on the slide.

Selected test: SafetySignalEvaluatorTest.highPainBelowAtAndAboveThresholdPreservesSeverityAndBanner()

Command (runs the containing JUnit 5 test class):
    mvn -f backend/pom.xml -Dtest=SafetySignalEvaluatorTest test

The test tries pain values 6, 7 and 8 against a threshold of 7. It asserts no HIGH_PAIN signal below the threshold and a HIGH signal plus banner at / above the threshold. This is a configured caregiver-review rule, not medical diagnosis.

### Slide 10 — JUnit database integration live demo
Narrator: Ebrahim Ahmed. Alaa Shehata operates the shared screen and runs the CaregiverRepositoryTest class; Ebrahim explains the simple save-and-find example.

Selected test: CaregiverRepositoryTest.saveAndFindRoundtrip()

Command:
    mvn -f backend/pom.xml -Dtest=CaregiverRepositoryTest test

Simple sequence:
1. Save one caregiver using saveAndFlush().
2. Clear the JPA persistence context so the test cannot rely on the in-memory entity.
3. Find the caregiver again using the normalized email.
4. Confirm the record exists and its ID matches the saved record.

The class runs with @DataJpaTest against an isolated H2 database in PostgreSQL mode, with Flyway enabled. Keep the explanation simple: save → clear → find → match.

### Slide 11 — Postman
Narrator and screen driver: Alaa Shehata. Use Postman desktop Collection Runner. Run only:
1. Register caregiver A (expected 201 + token).
2. Create recipient (expected 201 + ACTIVE recipient).
3. Create recipient — blank name rejected (expected 422).
The 422 is a passing test because invalid input is rejected. Use synthetic data and a disposable database. The broader Newman CI result is separate from the live three-request demo.

### Slide 12 — Java Selenium: signup and duplicate protection
Narrator: Mahmoud Hewidy. Alaa Shehata operates the shared screen. Ensure the current Rafeek web app is running at http://127.0.0.1:4174 and that Java 21, Chrome, ChromeDriver and Maven dependencies are ready. From the repository root, run:
    cd docs/testing/selenium
    ./Run-Signup-Success-Demo.sh
The demo runs two real browser cases sequentially. TC-AUTH-003 opens Rafeek, creates a fresh synthetic account, asserts HTTP 201 Created, confirms the browser session and reaches the Caregiver workspace. TC-AUTH-004 creates another synthetic account, clears only that browser tab's session, resubmits the same email with valid password fields, then asserts HTTP 422 / DUPLICATE_EMAIL, the translated alert “An account with this email already exists. Try signing in instead.”, and no authenticated session. Latest combined Maven run: 2 tests, 0 failures, 0 errors. Both browsers close through ChromeDriver.quit().
The preview uses in-memory H2; synthetic accounts are temporary and passwords are not persisted.

### Slide 13 — Defect register / DEF-004
Narrator: Mohamed Hemdan alone for the entire slide. Alaa opens PDF page 3; Mohamed introduces the 14 documented findings, then explains DEF-004: expected 201 vs historical 500 for typed corrections with never-recorded fields, fixed by mapping nulls to NOT_RECORDED / NOT_ASSERTED and verified by 18/18 focused controller tests. Do not stage the old failure.

### Slide 14 — Connected web application demo
Narrator and screen operator: Alaa Shehata. Use only synthetic data. Start with a prepared session, select a prepared recipient, create a short note, save and retrieve history, add a correction, and show the original note plus separate correction event. If the live app fails, be transparent and use prepared screenshots as a fallback.

### Slide 15 — Closing
Deliver the closing sentence, thank the supervisor, training partner and teammates, then invite questions.

## Prepared Q&A

**Why H2 for the preview but PostgreSQL elsewhere?**

The preview and isolated tests use an in-memory H2 database so sample data is disposable and setup is quick. The normal application configuration connects to PostgreSQL through environment variables. Flyway manages schema migrations; Hibernate validates entity mappings rather than creating the production schema.

**Was the Android app tested?**

Yes. The repository contains Android local unit tests and instrumented UI tests, including offline-flow, note-editor, history and RTL scenarios. The presentation demonstrates the web/backend test path; it does not include a live Android emulator test run.

**What about security?**

Passwords are hashed with BCrypt. Backend authentication uses signed JWTs, and data ownership is derived from the verified token rather than a client-supplied caregiver ID. Signing secrets are environment-configured, and authentication / AI routes have rate limits. Describe these as implemented controls, not as a claim that the system is risk-free.

**How is AI used?**

AI actions are explicitly requested by the caregiver and use a Bring Your Own Key model. The selected provider receives the context needed for that request; the backend does not rely on a shared server-side provider key. AI summaries and suggestions are support for human review, not diagnosis or autonomous care decisions.

## Before presenting

- [ ] Verify the assigned speakers: Alaa (1–2, GitHub, 6–7, 11, 14–15); Mahmoud (3–4, 8, 12); Ebrahim (5, Key Test Cases, 10); Mohamed (9, 13). Confirm Slide 2 and Slide 13 each have one speaker only, and all slide counters end in /15.
- [ ] Open [the full-size class diagram](assets/backend-class-diagram.png) in a separate window before presenting. The inset on slide 6 is intentionally compact; switch to the full-resolution diagram if the panel asks to inspect class names or relationships during Q&A. Also open the PostgreSQL ERD and defect report.
- [ ] Run both focused JUnit tests once before the event.
- [ ] Start Spring Boot on a disposable database, import the Postman collection and prepare the three selected requests.
- [ ] Start the current web app on http://127.0.0.1:4174 and run docs/testing/selenium/Run-Signup-Success-Demo.sh once before presenting. Keep artifacts/caregiver-signup-registration-java-selenium.mp4 ready as a fallback.
- [ ] Prepare a synthetic caregiver, recipient and note for the live web demo.
- [ ] Use synthetic records only and redact all credentials/tokens from any screenshots.
