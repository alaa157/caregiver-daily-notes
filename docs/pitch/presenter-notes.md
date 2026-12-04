# Rafeek — DEPI Presentation Presenter Notes

**17 slides · 27:15 planned runtime · DEPI Software Testing Track · Capstone**

Companion to rafeek-pitch-deck.pptx, rafeek-pitch-deck.pdf and rafeek-pitch-deck.html.

## Run of show

| # | Slide | Presenter | Time | Live / report cue |
|---:|---|---|---:|---|
| 1 | Cover | Alaa Shehata | 0:30 | None |
| 2 | Team & supervision | Alaa Shehata | 1:15 | None |
| 3 | The problem | Alaa Shehata | 1:00 | None |
| 4 | Solution & capabilities | Alaa Shehata | 1:30 | Groups old solution workflow and six capabilities |
| 5 | Tech stack & application architecture | Mahmoud Hewidy | 1:15 | Java/Spring backend, web path, standalone Android |
| 6 | Testing approach | Mahmoud Hewidy | 1:15 | Four complementary test levels |
| 7 | Java class diagram | Ebrahim Ahmed | 1:30 | NoteController → DailyNoteService → repository / audit |
| 8 | How the system protects a daily note | Ebrahim Ahmed | 2:30 | Identity, ownership, transaction, safe retry, correction |
| 9 | Database overview | Mohamed Hemdan | 0:45 | PostgreSQL, JPA/Hibernate, Flyway |
| 10 | PostgreSQL entity relationships | Mohamed Hemdan | 1:15 | Nine core tables from the twelve-table schema |
| 11 | JUnit logic demo | Mohamed Hemdan | 1:45 | Terminal pass summary |
| 12 | JUnit integration demo | Ebrahim Ahmed | 1:45 | Terminal pass summary |
| 13 | Postman desktop demo | Alaa Shehata | 2:15 | Three selected requests in Collection Runner |
| 14 | Java Selenium demo | Mahmoud Hewidy | 2:00 | MT-14 browser scenario; saved run is historical |
| 15 | Defect register & report | Mahmoud Hewidy | 2:00 | Fourteen defects; DEF-004 walkthrough |
| 16 | Connected web app demo | Alaa Shehata | 4:15 | Sign in, select recipient, create, retrieve, correct, review |
| 17 | Closing | Alaa Shehata | 0:30 | Thank the team and invite Q&A |
| | **Total** | | **27:15** | Q&A not included |

## What changed from the previous 20-slide version

- Slides 1–2 are visually and textually retained from the 20-slide deck; only the footer counter changes from /20 to /17.
- Old slides 3–5 are now two slides: the problem slide remains as slide 3; the solution workflow and capability summary are combined as slide 4.
- Old slides 6–7 are combined into slide 5, pairing the tech stack with the application architecture.
- The old quality-results slide (700 / JaCoCo aggregate panel) is removed, as requested in the earlier outline.
- The old slides 8–12 continue as slides 6–10.
- The old quality slide 13 is omitted.
- Old slides 14–20 continue as slides 11–17.

## Evidence integrity and demo safety

- The deck intentionally contains no 700-test total or JaCoCo coverage percentages. Do not reintroduce them in speech.
- Java stack slide keeps Maven and JUnit 5 but omits JaCoCo.
- The Selenium saved 216-pass result belongs to a pinned earlier application revision, not a fresh current-branch run. Keep this caveat explicit.
- Use synthetic caregivers, recipients and records only. Never show real care-recipient data, passwords, JWT tokens or provider keys.
- DEF-004 is a historical fixed defect. Explain the original failure and verified fix; do not stage the old HTTP 500.
- Keep safety cues framed as caregiver-review signals, not diagnosis or clinical validation.
- The Android application is standalone and local-first with Room; do not imply it is another online client connected to the Spring Boot backend.

## Slide-specific presenter cues

### Slide 1 — Cover
Original cover retained. Introduce Rafeek as a bilingual daily-care documentation and continuity platform.

### Slide 2 — Team & supervision
Original team slide retained. Confirm the names, roles, supervisor, training partner and official group code ONL5_SWD6_S2.

### Slide 3 — The problem
Open with scattered observations, incomplete handovers and difficult-to-reconstruct history. Do not make prevalence claims.

### Slide 4 — Solution & capabilities
The top row shows the cycle: RECORD → PRESERVE → RETRIEVE → HAND OVER. The lower row groups the original six capabilities:
- Daily record: mood, appetite, sleep, mobility, pain, falls, medication status and free text.
- Bilingual care: Arabic / English, RTL / LTR and mixed-language text.
- History & safety: recipient history, intake events and deterministic caregiver-review cues.
Keep the care-support / non-diagnostic disclaimer.

### Slide 5 — Tech stack & application architecture
Explain the connected web architecture:
React 18 / TypeScript → HTTPS REST API / JWT → Java 21 / Spring Boot 3.3.4 → PostgreSQL / Flyway.
The backend stack also uses Spring Security, Spring Data JPA and Hibernate. Maven builds the application and JUnit 5 runs tests.
Android is separate: Kotlin / Jetpack Compose and local-first Room storage.

### Slide 6 — Testing approach
Connect each risk with the corresponding layer: JUnit logic, JUnit integration, Postman API contracts, and Java Selenium browser workflows. The key targets are ownership, safe retries, corrections and bilingual responsive use.

### Slide 7 — Java class diagram
Explain the controller, service, repository, audit and entity roles. Keep OOP explanation at the concepts level: encapsulation, inheritance and abstraction.

### Slide 8 — How the system protects a daily note
Follow the complete connected web request. Emphasise authenticated caregiver identity, recipient ownership checks, validation, transaction boundary, safe idempotent retry and append-only correction.

### Slide 9 — Database overview
PostgreSQL is the connected backend's relational database. JPA/Hibernate maps entities; Flyway manages migrations. Keep the distinction between database tables and Java classes clear.

### Slide 10 — PostgreSQL ERD
The diagram contains nine core tables; the full schema has twelve. Highlight caregiver → recipient → notes, addenda/correction events, medication records and intake events.

### Slide 11 — JUnit logic live demo
Command:
    mvn -f backend/pom.xml -Dtest=SafetySignalEvaluatorTest test
Show the below / at / above pain-threshold cases and repeated missed-medication reports across distinct verified dates. Explain that repeated entries on the same date count once. These are configured review rules, not medical diagnosis.

### Slide 12 — JUnit integration live demo
Command:
    mvn -f backend/pom.xml -Dtest=MedicationIntakeEventRepositoryTest test
Show that after save, flush, clearing the persistence context and reloading, the event retains caregiver, recipient and medication ownership, intake state, verification state and timestamp. The test uses an isolated test database.

### Slide 13 — Postman
Use Postman desktop Collection Runner. Run only:
1. Register caregiver A (expected 201 + token).
2. Create recipient (expected 201 + ACTIVE recipient).
3. Create recipient — blank name rejected (expected 422).
The 422 is a passing test because invalid input is rejected. Use synthetic data and a disposable database. The broader Newman CI result is separate from the live three-request demo.

### Slide 14 — Selenium MT-14
From docs/testing/selenium:
    ./mvnw "-Dtest=NotesTest#mt14LostConfirmationAndRetry" "-Dqa.profiles=ar-320" "-Dqa.demo=true" test
On Windows use .\mvnw.cmd. The saved 216-pass JSON is historical pinned-revision evidence, not a fresh full run of the current branch.

### Slide 15 — Defect register / DEF-004
Open the defect register and then the DEF-004 report. Show reproduction, expected 201 vs historical 500, null observation/verification state root cause, fix and regression evidence. Do not stage the old failure.

### Slide 16 — Connected web application demo
Use only synthetic data. Sign in, select a prepared recipient, create a short note, save and retrieve history, add a correction, and show the original note plus separate correction event. If the live app fails, be transparent and use prepared screenshots as a fallback.

### Slide 17 — Closing
Deliver the closing sentence, thank the supervisor, training partner and teammates, then invite questions.

## Before presenting

- [ ] Verify slide 1–2 still display the original cover/team content and all slide counters end in /17.
- [ ] Open the Java class diagram, database diagram and defect report before the audience arrives.
- [ ] Run both focused JUnit tests once before the event.
- [ ] Start Spring Boot on a disposable database, import the Postman collection and prepare the three selected requests.
- [ ] Verify Java Selenium MT-14 environment (JDK 21, Node 20+, npm, Chrome) and open the saved run JSON in advance.
- [ ] Prepare a synthetic caregiver, recipient and note for the live web demo.
- [ ] Use synthetic records only and redact all credentials/tokens from any screenshots.
