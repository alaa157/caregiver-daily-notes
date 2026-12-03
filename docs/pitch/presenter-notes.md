# Rafeek — DEPI Presentation Presenter Notes

**DEPI Software Testing Track · Capstone · 20 slides**

Companion to rafeek-pitch-deck.html and rafeek-pitch-deck.pptx. Press **N** in the browser deck for speaker notes.

## Run of show

| # | Slide | Speaker | Time |
|---|---|---|---:|
| 01 | Cover & introduction | Alaa Shehata | 0:30 |
| 02 | Team & supervision | Alaa Shehata | 0:35 |
| 03 | The problem | Alaa Shehata | 0:40 |
| 04 | The solution | Alaa Shehata | 0:45 |
| 05 | Core capabilities | Alaa Shehata | 0:45 |
| 06 | Technology stack | Alaa Shehata | 0:45 |
| 07 | Application architecture | Alaa Shehata | 0:35 |
| 08 | Java class diagram | Ebrahim Ahmed | 0:45 |
| 09 | DailyNoteService + live IDE | Alaa Shehata | 0:50 |
| 10 | Database overview | Ebrahim Ahmed | 0:35 |
| 11 | PostgreSQL ERD | Ebrahim Ahmed | 0:40 |
| 12 | Testing approach | Mohamed Hemdan | 0:50 |
| 13 | Quality results | Mohamed Hemdan | 0:50 |
| 14 | JUnit logic live demo | Mohamed Hemdan | 0:45 |
| 15 | JUnit integration live demo | Ebrahim Ahmed | 0:45 |
| 16 | API live demo — Postman | Mohamed Hemdan | 1:00 |
| 17 | Selenium live demo | Mahmoud Hewidy | 1:00 |
| 18 | Defect register + manual retest | Mohamed Hemdan | 1:15 |
| 19 | Web application demo | Mahmoud Hewidy | 2:00 |
| 20 | Closing statement + Q&A | Alaa Shehata | 0:20 |

Opening runtime: **4:00**. Continuation runtime: **12:10**. Planned deck runtime: **16:10**, excluding live setup delays and Q&A. Slides 14–17 are deliberate exits from the deck to the relevant tools; slide 18 is the report/manual-retest segment; slide 19 is the final web workflow and slide 20 is the dedicated close.

---

## Slide 01 — Cover & introduction

**Speaker:** Alaa Shehata · **Time:** 0:30

“Good morning. We are presenting Rafeek — رفيق — a bilingual daily-care documentation and continuity platform built as our DEPI Software Testing capstone. Rafeek means companion: the goal is to help caregivers keep everyday observations together, so important context is easier to review and hand over.”

**Takeaway:** Rafeek keeps daily care observations in one consistent record.

## Slide 02 — Team & supervision

**Speaker:** Alaa Shehata · **Time:** 0:35

“I’m Alaa Shehata, project lead. Ebrahim focused on the daily-notes backend and its validation and history contracts. Mahmoud built the React and TypeScript caregiver experience, including accessibility and RTL. Mohamed worked on authentication, security, care plans and audit logging. Our supervisor is Mina Yonan, and our training partner is GlobalKnowledge. Our official DEPI group code is ONL5_SWD6_S2.”

**Team contributions:** Alaa Shehata — project lead and maintainer; Ebrahim Ahmed — backend engineering; Mahmoud Hewidy — frontend engineering; Mohamed Hemdan — backend and security.

## Slide 03 — The problem

**Speaker:** Alaa Shehata · **Time:** 0:40

“Everyday care creates a continuous stream of small observations. But those details can be scattered across notes, messages and memory. When a caregiver hands over to someone else, context may be incomplete. And when entries are inconsistent or silently overwritten, it becomes difficult to reconstruct the history. We are not claiming a measured prevalence rate here; we are describing the documentation problem our system is designed to address.”

**Takeaway:** Fragmented records make continuity harder.

## Slide 04 — The solution

**Speaker:** Alaa Shehata · **Time:** 0:45

“Rafeek is built around one repeatable cycle. A caregiver records observations in structured fields and their own words. The original record is preserved, while corrections are appended and remain traceable. The caregiver can then retrieve a recipient’s history by date and review the changes. The goal is a clearer record for the next handover, while keeping the caregiver in control.”

**Takeaway:** One record, with a history that can be reviewed.

## Slide 05 — Core capabilities

**Speaker:** Alaa Shehata · **Time:** 0:45

“The core workflow is supported by six capabilities. Caregivers can capture the main daily observations, record in Arabic or English, and search a recipient-specific timeline. The original record is retained when corrections are added. Medication tracking is recorded as medication and intake events. Deterministic backend rules can surface safety cues for caregiver review; they are not a diagnosis or a substitute for clinical judgement.”

**Takeaway:** Rafeek connects capture, history and review.

## Slide 06 — Technology stack

**Speaker:** Alaa Shehata · **Time:** 0:45

“The main backend is built with Java 21 and Spring Boot 3.3.4. Spring Security and JWT handle authentication; Spring Data JPA and Hibernate handle persistence; PostgreSQL stores the backend records, with Flyway managing schema changes. Maven builds the project, JUnit 5 runs the tests, and JaCoCo measures coverage. The web client is React and TypeScript and talks to the backend through the REST API. The Android application is Kotlin and Jetpack Compose, with a standalone local-first Room database. We’ll focus on Java in the next section because it connects the application logic, database layer and backend testing.”

**Takeaway:** Java / Spring Boot is the connected backend core.

**Transition:** “Next, we move into the main Java classes and how they work together.”

---

## Slide 07 — Application architecture

**Speaker:** Alaa Shehata · **Time:** 0:35

“This is the path we will follow in the live demo: the React web client sends a request through the REST API. The Java Spring Boot backend authenticates the caregiver, validates the request, applies ownership and business rules, then reads or writes PostgreSQL. The Android app is a separate local-first application using Room; it is not the connected web client. For this presentation, keep your attention on the web-to-backend path.”

**Takeaway:** The connected web flow runs through the Java backend into PostgreSQL.

**Transition:** “Now let's look at the Java classes that make that boundary real.”

## Slide 08 — Java class diagram

**Speaker:** Ebrahim Ahmed · **Time:** 0:45

Start at the top: NoteController receives the request and delegates the work to DailyNoteService. The service coordinates repositories and writes the audit event. DailyNoteRepository is an abstraction over persistence. DailyNote is connected to its caregiver and recipient, and inherits shared observation fields from ObservationColumns.

Name the three OOP concepts explicitly:
- Encapsulation: entity state is controlled.
- Inheritance: DailyNote reuses ObservationColumns.
- Abstraction: the repository hides persistence details.

Do not explain every class or every method. The diagram is an overview, not a code walkthrough.

**Transition:** “Let's zoom in on DailyNoteService — outside the slide deck.”

## Slide 09 — DailyNoteService

**Speaker:** Alaa Shehata · **Time:** 0:50

“This is the service that makes a save more than a database insert. First, it takes the caregiver identity from the authenticated session — not from a client-supplied owner ID. It validates the date and request, then uses an idempotency key so a retry does not create a duplicate. It checks that the recipient belongs to that caregiver and is active. The note and audit event are committed together. And if two identical requests race, the service recovers the committed result instead of creating a second note.”

**Leave the deck and show the actual class in the IDE.** Open docs/backend/src/main/java/com/caregiver/notes/DailyNoteService.java. Point to:
1. create() — identity, validation, idempotency, owner-scoped recipient check and transactional save.
2. recoverCreate() — reads the winning committed row after a unique-key race.
3. append() — adds a separate, traceable note addendum.

Do not paste code into the slide or read the class line-by-line. The slide remains a high-level map; the IDE is the live code evidence.

**Takeaway:** Identity, validation, ownership, safe retry and persistence meet in one service.

## Slide 10 — Database overview

**Speaker:** Ebrahim Ahmed · **Time:** 0:35

“The connected backend uses PostgreSQL as its relational store. Spring Data JPA and Hibernate map Java entities to tables, while Flyway versions the schema so a database can be brought to the expected structure repeatably. Keys, constraints and transactions protect relationships and consistency. The full schema has twelve tables. Rather than walking through every column, we'll show the nine core tables in the next diagram and explain the relationships that matter.”

**Takeaway:** PostgreSQL is the persistent source for the connected web application.

## Slide 11 — PostgreSQL ERD

**Speaker:** Ebrahim Ahmed · **Time:** 0:40

“Start with caregivers. A caregiver owns care recipients; those recipients have daily notes and care-plan versions. Daily notes have append-only correction batches and events, so a correction does not overwrite the original. Medication records have intake events that preserve what was reported and when.”

The diagram shows nine core tables. Three supporting tables — audit_events, safety_acknowledgements and recipient_create_requests — are intentionally omitted. Explain the relationships, not every field or foreign key. Do not use the legacy 05-erd.puml; this ERD is based on backend Flyway migrations.

**Takeaway:** Ownership and traceable history are visible in the data relationships.

## Slide 12 — Testing approach

**Speaker:** Mohamed Hemdan · **Time:** 0:50

“We started with risk, not with a tool list. What if an important safety signal disappeared? What if a caregiver could read another caregiver's records? What if a retry created duplicates, or a correction silently changed the original note? We test these risks at several layers. JUnit logic tests verify deterministic rules. JUnit integration tests boot the Spring/JPA layer and verify persistence. Postman exercises the real HTTP API, including authentication and ownership. Selenium drives the browser and checks the user journey. We'll demonstrate each tool live, one at a time.”

**Takeaway:** Risk determines what we test and where.

## Slide 13 — Quality results

**Speaker:** Mohamed Hemdan · **Time:** 0:50

“These panels show separate pieces of evidence, not one combined score. The backend run passed all 700 tests, with zero failures or errors. The JaCoCo report records 93.2 percent line coverage and 92.5 percent instruction coverage; it also shows 76.5 percent branch, 93.8 percent method and 99.5 percent class coverage. The Postman figures on this slide come from the earlier 2 December snapshot: 92 requests and 124 assertions. The updated collection passed the dedicated 3 December CI Postman job: 95 requests, 95 test scripts and 129 assertions, with zero failures. Coverage tells us how much code was exercised; it does not prove that every behaviour is correct.”

**Evidence provenance (not spoken):** The 3 December backend CI job (run `47100843456`, job `144233868301`) recorded 700 tests, zero failures and zero errors. JaCoCo line coverage was 93.2% (3,419/3,670) and instruction coverage was 92.5% (17,782/19,228), measured on 3 December. Branch coverage was 76.5% (1,556/2,034), also measured on 3 December. Method coverage was 93.8% (830/885) and class coverage was 99.5% (212/213), measured on 19 November. The Postman figures printed on slide 13 remain the 2 December snapshot: 92 requests, 92 test scripts and 124 assertions. The expanded collection passed in the dedicated Postman job on 3 December (run `47100843456`, job `144233867878`): 95 requests, 95 test scripts, 129 assertions and zero failures. The overall workflow was cancelled because its separate frontend browser-test job was cancelled; do not describe the entire workflow as green.

**Takeaway:** The numbers are measured and kept in their proper scope; exact snapshot dates stay in the presenter notes.

## Slide 14 — JUnit logic live demo

**Speaker:** Mohamed Hemdan · **Time:** 0:45

Leave the deck. In the IDE or terminal, run:

mvn -f backend/pom.xml -Dtest=SafetySignalEvaluatorTest test

Open SafetySignalEvaluatorTest. Choose one boundary example: high pain stays false below the configured threshold and turns on at or above it. Then show repeated missed medication: distinct dates count, duplicate reports on one date do not. Show the green JUnit summary.

Do not call thresholds clinically validated. This proves deterministic code behaviour against the specified rules; it is not clinical validation.

## Slide 15 — JUnit database integration live demo

**Speaker:** Ebrahim Ahmed · **Time:** 0:45

Leave the deck. Run:

mvn -f backend/pom.xml -Dtest=MedicationIntakeEventRepositoryTest test

Explain that this test boots the JPA repository slice, applies Flyway migrations to an isolated H2 database in PostgreSQL mode, writes a medication intake event, clears the persistence context and reloads the row. Show that caregiver, recipient and medication relationships, intake and verification states, and timestamps persist correctly.

The point is persistence and mapping behaviour without relying on the live demo database.

## Slide 16 — API testing with Postman

**Speaker:** Mohamed Hemdan · **Time:** 1:00

**This is a Postman desktop-UI demonstration. Use Postman Collection Runner in the desktop UI for the live run.**

Before the presentation:
- Start Spring Boot against a disposable PostgreSQL database.
- Import docs/testing/postman/rafeek-api.postman_collection.json into Postman.
- Set the collection variable baseUrl to the local backend origin.
- Launch Postman's Collection Runner and run the eight folders in their documented order. Keep the request order unchanged because later tests reuse tokens and resource IDs.

Talk track: “Now we'll test the API the way a tester can inspect it interactively. Show authentication, recipients, daily notes and security. Point out that a request can pass by receiving the expected 401, 404, 409 or validation response. The caregiver-isolation scenario matters: another caregiver's record must not be exposed.”

The 2 December CI snapshot is the older figure shown on slide 13: 92 requests, 92 test scripts and 124 assertions. The expanded collection ran in the dedicated Postman job on 3 December (workflow run `47100843456`, job `144233867878`) and passed 95 requests, 95 test scripts and 129 assertions, with zero failures. CI runs this collection headlessly through Newman. The Postman job completed successfully, but the overall workflow was cancelled because its separate frontend browser-test job was cancelled; do not describe the whole workflow as green. This is CI evidence, not the live Collection Runner result. During the presentation, report only the result actually produced in the room. The BYOK folder is designed to fail closed without a provider key; do not configure a paid provider key for the demo. Use synthetic accounts and data only.

## Slide 17 — Selenium live demo

**Speaker:** Mahmoud Hewidy · **Time:** 1:00

The Java Selenium suite contains 27 browser scenarios across English and Arabic and four viewport widths: 1280, 768, 390 and 320 CSS pixels. For the live segment, run the MT-14 lost-confirmation retry scenario in demo mode and let the audience see the browser interaction.

The recorded 216 executions passed on 2 December against a pinned earlier Task 9 application revision (30b01f08…), not the current presentation branch. Do not describe this as current-branch coverage unless the team reruns it against the exact target before presenting.

For Windows, use the matching mvnw.cmd command from docs/testing/selenium; for Linux/macOS, from that folder use:

./mvnw "-Dtest=NotesTest#mt14LostConfirmationAndRetry" "-Dqa.profiles=ar-320" "-Dqa.demo=true" test

Requirements: JDK 21, Node 20+, Chrome. If the interactive browser demo is unreliable, show the report from a prepared successful run and label its pinned revision honestly.

## Slide 18 — Defects and manual verification report

**Speaker:** Mohamed Hemdan · **Time:** 1:15

The current defect register contains **14 documented findings**. Open docs/pitch/assets/defect-register.csv, then open the linked full report for DEF-004 at docs/testing/defects/def-004-corrections-npe.md.

Important honesty: DEF-004 was found by backend testing, not by a manual exploratory session. It is already fixed. Use its report to explain the defect-report structure: setup, reproduction steps, expected versus actual result, evidence, root cause, fix and verification. Do not pretend to reproduce the old HTTP 500.

Then demonstrate a manual regression of that fixed behaviour:
1. Sign in using the prepared synthetic caregiver.
2. Open a synthetic daily note with an observation set to Not recorded.
3. Add a typed correction to that field and save.
4. Reopen the note history.
5. Confirm the original remains unchanged and the correction appears as a separate event.
6. Fill in docs/pitch/assets/manual-test-checklist.csv with the actual result, build/environment and screenshot or response evidence.

If it passes, mark the manual test PASS. If it fails, capture the exact expected/actual behaviour and evidence, then file a new defect. Do not change the historical DEF-004 status as a result of this demonstration.

**Takeaway:** A useful report makes a finding reproducible, fixable and retestable.

## Slide 19 — Web application demo

**Speaker:** Mahmoud Hewidy · **Time:** 2:00

Use the connected web app, not the standalone Android app, so the audience sees the React → REST → Spring Boot → PostgreSQL path.

Use synthetic data only:
1. Sign in with the prepared demo caregiver.
2. Select the prepared care recipient.
3. Create a short daily note with non-sensitive synthetic observations.
4. Save it and retrieve it from the recipient history.
5. Add a correction.
6. Reopen the original and show that it remains intact while the correction is separately visible and traceable.

Avoid external AI-provider calls during the demo. Keep the prepared account and recipient ready before the presentation.


---

## Slide 20 — Closing statement and Q&A

**Speaker:** Alaa Shehata · **Time:** 0:20

Return to the deck after the web application demo. Do not leave slide 19 on screen as the ending; advance to this dedicated closing slide.

**Close — Alaa:** “Care should never get lost in the handover. Rafeek keeps daily observations clear, corrections traceable, and care teams connected through a shared record. Thank you — we're happy to take your questions.” Pause, make eye contact, and invite questions.

## Delivery reminders

- The first six slides are approved; leave their content and visual design unchanged.
- Slides 14–17 are explicit exits from the deck. Return to the deck after each live tool demonstration.
- The API demonstration is Postman Collection Runner in the desktop UI, in Postman Collection Runner on the desktop.
- Do not show source code on the slides. Show DailyNoteService in the IDE during slide 9.
- Do not add the 700 JUnit total to the logic/integration demo counts; they are subsets of that suite.
- JaCoCo coverage (19 Nov) and JUnit execution (2 Dec) are different snapshots.
- The 216 Selenium executions belong to a pinned earlier revision; label that caveat.
- DEF-004 is a fixed historical defect; manually retest the fix rather than staging a fake failure.
- Synthetic data only. No provider secrets or real care-recipient information.
- Rafeek is care-support documentation, not a diagnostic system or medical advice.
