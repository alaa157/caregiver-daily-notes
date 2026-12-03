# Rafeek — DEPI Four-Speaker Presentation Script

**Software Testing Track · Capstone**

## Opening section — Alaa Shehata (slides 1–6)

### [SLIDE 1 — cover · 0:30]

Good morning. We are presenting Rafeek — رفيق — a bilingual daily-care documentation and continuity platform built as our DEPI Software Testing capstone.

Rafeek means companion: the goal is to help caregivers keep everyday observations together, so important context is easier to review and hand over.

### [SLIDE 2 — team & supervision · 0:35]

I’m Alaa Shehata, project lead. Ebrahim focused on the daily-notes backend and its validation and history contracts. Mahmoud built the React and TypeScript caregiver experience, including accessibility and RTL. Mohamed worked on authentication, security, care plans and audit logging.

Our supervisor is Mina Yonan, and our training partner is GlobalKnowledge. Our official DEPI group code is ONL5_SWD6_S2.

### [SLIDE 3 — the problem · 0:40]

Everyday care creates a continuous stream of small observations. But those details can be scattered across notes, messages and memory. When a caregiver hands over to someone else, context may be incomplete. And when entries are inconsistent or silently overwritten, it becomes difficult to reconstruct the history.

We are not claiming a measured prevalence rate here; we are describing the documentation problem our system is designed to address.

### [SLIDE 4 — the solution · 0:45]

Rafeek is built around one repeatable cycle. A caregiver records observations in structured fields and their own words. The original record is preserved, while corrections are appended and remain traceable. The caregiver can then retrieve a recipient’s history by date and review the changes.

The goal is a clearer record for the next handover, while keeping the caregiver in control.

### [SLIDE 5 — core capabilities · 0:45]

The core workflow is supported by six capabilities. Caregivers can capture the main daily observations, record in Arabic or English, and search a recipient-specific timeline. The original record is retained when corrections are added. Medication tracking is recorded as medication and intake events.

Deterministic backend rules can surface safety cues for caregiver review; they are not a diagnosis or a substitute for clinical judgement.

### [SLIDE 6 — technology stack · 0:45]

The main backend is built with Java 21 and Spring Boot 3.3.4. Spring Security and JWT handle authentication; Spring Data JPA and Hibernate handle persistence; PostgreSQL stores the backend records, with Flyway managing schema changes. Maven builds the project, JUnit 5 runs the tests, and JaCoCo measures coverage.

The web client is React and TypeScript and talks to the backend through the REST API. The Android application is Kotlin and Jetpack Compose, with a standalone local-first Room database.

We’ll focus on Java in the next section because it connects the application logic, database layer and backend testing.

---

## ACT II — ALAA SHEHATA / EBRAHIM AHMED (slides 7–11)

### [SLIDE 7 — application architecture · 0:35]

“This is the path we will follow in the live demo: the React web client sends a request through the REST API. The Java Spring Boot backend authenticates the caregiver, validates the request, applies ownership and business rules, then reads or writes PostgreSQL.

The Android app is separate: a local-first Kotlin application using Room. It is not the connected web client. For this presentation, keep your attention on the web-to-backend path.”

### [SLIDE 8 — Java class diagram · 0:45]

**EBRAHIM:** “Start at the top: NoteController receives the request and delegates the work to DailyNoteService. The service coordinates the repositories and writes the audit event. DailyNoteRepository is an abstraction over persistence. DailyNote is connected to its caregiver and recipient, and inherits shared observation fields from ObservationColumns.

That's encapsulation, inheritance and abstraction — three familiar OOP ideas, visible in real project classes. This is an overview, not a tour of every class.”

### [SLIDE 9 — DailyNoteService · 0:50]

**ALAA:** “This is the service that makes a save more than a database insert. It takes the caregiver identity from the authenticated session — not from a client-supplied owner ID. It validates the request, makes retries safe, checks recipient ownership, and commits the note and audit event together. If two identical requests race, it recovers the committed result instead of creating a duplicate.”

**[LEAVE THE DECK — OPEN THE IDE]**

Open DailyNoteService.java. Point to create(), then recoverCreate(), then append(). Explain each at the method level. No source code appears in the slide; the real code is shown live.

### [SLIDE 10 — database overview · 0:35]

**EBRAHIM:** “The connected backend uses PostgreSQL as its relational store. JPA and Hibernate map Java entities to tables, while Flyway versions the schema so migrations are repeatable. Keys, constraints and transactions protect relationships and consistency. The full schema contains twelve tables. We'll show the nine core tables next — not every column.”

### [SLIDE 11 — PostgreSQL ERD · 0:40]

**EBRAHIM:** “A caregiver owns care recipients. Those recipients have daily notes and care-plan versions. Daily notes have append-only correction batches and events, so later corrections don't overwrite the original. Medication records have intake events that preserve what was reported and when.

This diagram shows nine core tables. Three supporting tables are intentionally omitted for readability: audit_events, safety_acknowledgements and recipient_create_requests.”

---

## ACT III — MOHAMED HEMDAN / EBRAHIM / MAHMOUD (slides 12–18)

### [SLIDE 12 — testing approach · 0:50]

**MOHAMED:** “We started with risk, not with a tool list. What if an important safety signal disappeared? What if one caregiver could read another caregiver's records? What if a retry created duplicates, or a correction silently changed the original note?

JUnit logic tests verify deterministic rules. JUnit integration tests boot the Spring and JPA layer and verify persistence. Postman exercises the real HTTP API, including authentication and ownership. Selenium drives the browser and checks the user journey. We'll demonstrate each tool live, one at a time.”

### [SLIDE 13 — Quality results · 0:50]

**MOHAMED:** “These panels show separate pieces of evidence, not one combined score. The backend run passed all 700 tests, with zero failures or errors. The JaCoCo report records 93.2 percent line coverage and 92.5 percent instruction coverage; it also shows 76.5 percent branch, 93.8 percent method and 99.5 percent class coverage. The Postman figures on this slide come from the earlier 2 December snapshot: 92 requests and 124 assertions. The updated collection passed the dedicated 3 December CI Postman job: 95 requests, 95 test scripts and 129 assertions, with zero failures. Coverage tells us how much code was exercised; it does not prove that every behaviour is correct.”

### [SLIDE 14 — JUnit logic live demo · 0:45]

**MOHAMED — LEAVE THE DECK.**

Run mvn -f backend/pom.xml -Dtest=SafetySignalEvaluatorTest test.

Open SafetySignalEvaluatorTest. Show one threshold-boundary test, then the repeated-missed-medication test. Explain that distinct dates count, duplicate reports on the same date do not. Show the passing JUnit summary. Do not describe the thresholds as clinically validated.

### [SLIDE 15 — JUnit integration live demo · 0:45]

**EBRAHIM — LEAVE THE DECK.**

Run mvn -f backend/pom.xml -Dtest=MedicationIntakeEventRepositoryTest test.

Explain that the test boots the JPA repository slice, applies Flyway migrations to isolated H2 in PostgreSQL mode, saves an intake event, clears the persistence context and reloads it. Show that ownership relationships, intake and verification states, and timestamps are preserved.

### [SLIDE 16 — API testing with Postman · 1:00]

**MOHAMED — LEAVE THE DECK. USE POSTMAN DESKTOP UI.**

“Now we'll test the API in a way a tester can inspect interactively. Open Postman, import the Rafeek collection, set the base URL to the local backend, then use Collection Runner. Keep the folders in order because later requests reuse tokens and resource IDs. Show authentication, recipients, daily notes and security. A request can pass by receiving the expected 401, 404, 409 or validation response. The caregiver-isolation test is especially important: another caregiver's record must not be exposed.”

**For the live segment, use Postman Collection Runner in the desktop UI.** The figures visible on slide 13 are the earlier 2 December snapshot: 92 requests and 124 assertions. The expanded collection passed the dedicated 3 December CI Postman job: 95 requests, 95 test scripts and 129 assertions, with zero failures. This is CI evidence, not the live Collection Runner result; report the result actually produced during the presentation. Use a disposable database and synthetic data. The BYOK folder fails closed without a provider key; do not configure a paid provider key.

### [SLIDE 17 — Selenium live demo · 1:00]

**MAHMOUD — LEAVE THE DECK.**

“The Java Selenium suite contains 27 scenarios across English and Arabic and four viewport widths. We'll run the MT-14 lost-confirmation retry scenario in demo mode and watch the browser interact with the application.”

The 216-pass result from 2 December belongs to the pinned earlier Task 9 revision (30b01f08…), not the current presentation branch. Do not claim current-branch coverage unless the suite has been rerun against the exact target. Use the documented command from docs/testing/selenium; JDK 21, Node 20+ and Chrome are required.

### [SLIDE 18 — defects and manual verification · 1:15]

**MOHAMED:** “We close the testing section with the report, because a finding is only useful when another person can reproduce it. The current register contains fourteen documented defects. Open the CSV and point to the report fields: ID, severity, component, summary, status and full report path.

Let's use DEF-004 as the example. A typed correction on a note with never-recorded fields previously returned HTTP 500. The report records the setup, reproduction steps, expected and actual results, root cause, fix and verification. This defect is fixed. We won't pretend to reproduce the old failure.”

**[MANUAL REGRESSION — LEAVE THE DECK]**

“Instead, we will manually verify the fix using synthetic data. Open a note where one observation is Not recorded, add a typed correction, save it, then reopen the history. The original should remain intact, and the correction should appear as a separate event. Record the actual result and evidence in the manual test checklist. If it passes, mark PASS. If it fails, capture the expected and actual behaviour and file a new defect.”

Important: DEF-004 was discovered by backend testing, not by manual exploratory testing. This manual session retests the fixed behaviour; it is not the historical discovery event. Do not alter the old defect's status during the demo.

---

## ACT IV — MAHMOUD HEWIDY (slide 19)

### [SLIDE 19 — live web application demo · 2:00]

**MAHMOUD — LEAVE THE DECK.**

“Now let's move from the test evidence to the caregiver workflow. We will use the connected web app so you can see the React client, REST API, Java backend and PostgreSQL path.”

Use only prepared synthetic data:
1. Sign in with the prepared demo caregiver.
2. Select the prepared recipient.
3. Create a short daily note with synthetic observations.
4. Save it and retrieve it from the recipient history.
5. Add a correction.
6. Reopen the original note and show that the original remains intact while the correction is separately visible and traceable.

Avoid external AI-provider calls during the demo.



---

## ACT V — ALAA SHEHATA (slide 20)

### [SLIDE 20 — dedicated closing · 0:20]

**ALAA:** “Care should never get lost in the handover. Rafeek keeps daily observations clear, corrections traceable, and care teams connected through a shared record. Thank you — we're happy to take your questions.”

Pause after the final sentence. Look up, invite questions, and leave the closing slide on screen. Do not return to the workflow slide.

---

## Timing and delivery notes

| Segment | Runtime |
|---|---:|
| Opening · slides 1–6 | 4:00 |
| Architecture, code, database · slides 7–11 | 3:25 |
| Testing strategy + quality results · slides 12–13 | 1:40 |
| Four live testing demos · slides 14–17 | 3:30 |
| Defect report + manual retest · slide 18 | 1:15 |
| Web application demo · slide 19 | 2:00 |
| Closing statement + Q&A · slide 20 | 0:20 |
| **Planned total** | **16:10** |

- Keep the live tests preconfigured and the required terminals/windows open before presenting.
- The API demo is Postman Collection Runner in the desktop UI. Use the Postman desktop app for this segment.
- Slides 1–6 remain the approved opening. Do not redesign them during this continuation pass.
- Use synthetic data only; never display real care-recipient data, access tokens or provider keys.
- The Selenium 216-pass figure is tied to a pinned earlier revision.
- DEF-004 is a historical fixed defect. The live manual walkthrough validates the fix; it does not reproduce the old error.
- Coverage and JUnit execution are dated separately; the 700 tests include logic and integration tests, so don't double-count them.
