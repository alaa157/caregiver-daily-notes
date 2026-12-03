# Rafeek — DEPI Four-Speaker Presentation Script

**Software Testing Track · Capstone**

## Opening section — Alaa Shehata (slides 1–6)

### [SLIDE 1 — cover · 0:30]

Good morning. We are presenting Rafeek — رفيق — a bilingual daily-care documentation and continuity platform built as our DEPI Software Testing capstone.

Rafeek means companion: the goal is to help caregivers keep everyday observations together, so important context is easier to review and hand over.

### [SLIDE 2 — team, responsibilities & GitHub · 1:15]

I’m Alaa Shehata, project lead. Ebrahim focused on the daily-notes backend and its validation and history contracts. Mahmoud built the React and TypeScript caregiver experience, including accessibility and RTL. Mohamed worked on authentication, security, care plans and audit logging.

Our supervisor is Mina Yonan, and our training partner is GlobalKnowledge. Our official DEPI group code is ONL5_SWD6_S2.

We also used GitHub as our shared development workspace. We worked on separate branches, opened pull requests, tracked work through issues and reviewed changes before integrating them. That gave us one source of truth, made contributions traceable and helped all four of us stay on the same page instead of working in disconnected copies.

### [SLIDE 3 — the problem · 1:00]

Everyday care creates a continuous stream of small observations. But those details can be scattered across notes, messages and memory. When a caregiver hands over to someone else, context may be incomplete. And when entries are inconsistent or silently overwritten, it becomes difficult to reconstruct the history.

We are not claiming a measured prevalence rate here; we are describing the documentation problem our system is designed to address.

### [SLIDE 4 — the solution · 1:00]

Rafeek is built around one repeatable cycle. A caregiver records observations in structured fields and their own words. The original record is preserved, while corrections are appended and remain traceable. The caregiver can then retrieve a recipient’s history by date and review the changes.

The goal is a clearer record for the next handover, while keeping the caregiver in control.

### [SLIDE 5 — core capabilities · 1:00]

The core workflow is supported by six capabilities. Caregivers can capture the main daily observations, record in Arabic or English, and search a recipient-specific timeline. The original record is retained when corrections are added. Medication tracking is recorded as medication and intake events.

Deterministic backend rules can surface safety cues for caregiver review; they are not a diagnosis or a substitute for clinical judgement.

### [SLIDE 6 — technology stack · 1:00]

The main backend is built with Java 21 and Spring Boot 3.3.4. Spring Security and JWT handle authentication; Spring Data JPA and Hibernate handle persistence; PostgreSQL stores the backend records, with Flyway managing schema changes. Maven builds the project, JUnit 5 runs the tests, and JaCoCo measures coverage.

The web client is React and TypeScript and talks to the backend through the REST API. The Android application is Kotlin and Jetpack Compose, with a standalone local-first Room database.

We’ll focus on Java in the next section because it connects the application logic, database layer and backend testing.

---

## ACT II — ALAA SHEHATA: TESTING STRATEGY (slides 7–8)

### [SLIDE 7 — application architecture · 1:00]

**ALAA:** “Before we look at individual classes, let's understand where each part of Rafeek sits. The connected web application follows one path: the React and TypeScript client sends a request to the REST API; the Java 21 and Spring Boot backend authenticates the caregiver, validates the request, applies ownership and business rules, and reads or writes PostgreSQL.

The Android application is a separate, local-first Kotlin and Jetpack Compose application using Room. It is not another online client connected to this Spring backend. For the web workflow and the backend tests we demonstrate today, follow the React → REST → Spring Boot → PostgreSQL path.”

### [SLIDE 8 — testing strategy · 1:15]

**ALAA:** “We approached testing by asking what must never go wrong. A caregiver must not see another caregiver's records. A retry must not create a duplicate. A correction must not silently replace the original note. A repository change must not break persistence. And a browser workflow must remain usable in both English and Arabic, including smaller screens.

That gave us four complementary layers. JUnit tests the business rules and backend persistence. Postman tests the real HTTP contract, including authentication, validation and ownership. Selenium tests the experience through the browser. We did not choose tools first and then search for something to test; we started from the risks and chose the layer that could prove each guarantee.

I'll hand over to Ebrahim, who will show how the Java design separates those responsibilities and then walk through the service that enforces them.”

---

## ACT III — EBRAHIM AHMED: JAVA DESIGN AND IMPLEMENTATION (slides 9–10)

### [SLIDE 9 — Java class diagram · 1:30]

**EBRAHIM:** “Thank you, Alaa. I worked on the daily-notes backend, especially the API, validation and record-history behaviour. This diagram shows how one daily-note request moves through the Java application.

At the top, NoteController receives the REST request and delegates the operation to DailyNoteService. The service coordinates the business rules. It uses DailyNoteRepository to read and write the entity; the repository is an interface, so the service does not need to know the low-level SQL details.

DailyNote is connected to both a caregiver and a care recipient. It inherits common observation fields from ObservationColumns. The service also calls AuditService, which records an audit event in the same transaction as the successful write.

There are three object-oriented ideas worth pointing out. Encapsulation keeps entity state behind the class. Inheritance lets DailyNote reuse the shared observation fields. Abstraction lets the repository hide persistence details. The diagram is intentionally simplified so we can follow the important path rather than read every field.”

### [SLIDE 10 — DailyNoteService live IDE walkthrough · 2:30]

**EBRAHIM — LEAVE THE DECK AND OPEN THE IDE.**

Open:

backend/src/main/java/com/caregiver/notes/DailyNoteService.java

**EBRAHIM:** “Let's follow the main create path. First, create() obtains the caregiver ID from the authenticated application context. The request does not get to choose its owner by sending a caregiver ID in the body. That is an important security boundary.

Next, the service validates the note date and normalises the idempotency key. It checks for an existing request with that key. If the same request has already committed, it can return the existing result; if the key is reused with a different payload, it rejects the conflict.

For a new write, the service checks that the recipient belongs to the authenticated caregiver and is active. It then saves the note and records the audit event in the same write transaction. The transaction boundary matters: the record and its audit event should not become two unrelated outcomes.

Now look at recoverCreate(). Two identical requests can arrive at almost the same time. The database's unique constraint decides which write wins. The losing request does not blindly retry the insert. The service performs a fresh read and returns the committed result when the payload matches, or reports a conflict when it does not.

Finally, append() adds a separate note addendum. It does not overwrite the original daily note. That gives the history a traceable correction path.

So the class brings together authenticated identity, validation, ownership, safe retries, persistence and audit. That is the reason we test this service at more than one level.”

**[RETURN TO THE DECK — HAND OVER TO MOHAMED.]**

---

## ACT IV — MOHAMED HEMDAN: DATABASE AND ERD (slides 11–12)

### [SLIDE 11 — database overview · 0:45]

**MOHAMED:** “My main contribution was on the backend and security side, including authentication, authorisation, care plans and audit logging. I'll explain the database from the perspective of ownership and data integrity.

PostgreSQL is the relational store for the connected web application. Spring Data JPA and Hibernate map Java entities to tables. Flyway manages versioned migrations, so schema changes are applied in a controlled and repeatable way. Foreign keys, uniqueness constraints and transactions protect the relationships and prevent inconsistent writes.

The complete backend schema has twelve tables. The next slide focuses on nine core tables so the relationships are readable.”

### [SLIDE 12 — PostgreSQL ERD · 1:15]

**MOHAMED:** “Start with the caregiver. A caregiver owns care recipients, and the records beneath those recipients remain scoped to that caregiver. Each recipient has daily notes, care-plan versions and medication records.

A daily note represents the original record for a recipient and date. Later changes are represented separately through addenda and correction batches and events. That is important because a correction should be traceable rather than silently rewriting the original.

Medication intake events connect back to the medication, recipient and caregiver. They retain the reported intake state and the time it occurred. The database also keeps verification state separate from the reported intake state.

This presentation diagram shows nine core tables. The full schema contains twelve; audit_events, safety_acknowledgements and recipient_create_requests are omitted here to keep the diagram focused. The key point is that ownership and history are enforced by the data model, not left only to the user interface.”

**[RETURN TO THE DECK — ALAA TAKES THE QUALITY RESULTS.]**

---

## ACT V — ALAA SHEHATA: QUALITY RESULTS AND TEST-FIRST PRACTICE (slide 13)

### [SLIDE 13 — quality results · 1:30]

**ALAA:** “This slide brings the evidence together, but the four panels measure different things.

The backend JUnit suite recorded 700 tests passed, with zero failures and zero errors. JaCoCo measured 93.2 percent line coverage, 92.5 percent instruction coverage, 76.5 percent branch coverage, 93.8 percent method coverage and 99.5 percent class coverage. The expanded Postman collection passed 95 requests and 129 assertions in its dedicated CI run. The Selenium figure is 216 executions across eight language and viewport profiles, but that result belongs to a pinned earlier application revision, not the current presentation branch.

I also want to explain why the backend test count is substantial. During the DEPI initiative classes, we were introduced to test-driven development: define the expected behaviour, express it in a test, implement or adjust the code, and keep that test as a regression check. We carried that test-first mindset into Rafeek, especially around risky behaviour such as ownership, duplicate requests, corrections, medication events and safety rules.

The 700 tests are the accumulated backend regression suite. They are not 700 unrelated features, and we do not add the logic and integration demo counts on top of 700 because those examples are already part of the suite. The value is that a change can be checked against a growing set of expected behaviours instead of relying only on a manual happy-path check.

Coverage tells us which code was exercised. It does not by itself prove correctness or clinical validity. The next four demonstrations show what some of those tests actually check.”

---

## ACT VI — LIVE TESTING DEMONSTRATIONS (slides 14–18)

### [SLIDE 14 — JUnit logic live demo · 1:45]

**MOHAMED — LEAVE THE DECK.**

Run from the repository root:

mvn -f backend/pom.xml -Dtest=SafetySignalEvaluatorTest test

**MOHAMED:** “I'll start with a focused logic test. SafetySignalEvaluatorTest checks that the configured rules behave consistently at their boundaries.

Here is the pain threshold case. The test checks values below, at and above the configured threshold. Below the threshold, the high-pain rule should not appear. At the threshold and above it, the signal and its severity should be present.

The second example looks at repeated missed medication. We count distinct dates, not duplicate reports on the same date. That prevents repeated entries for one day from being mistaken for a pattern across several days.

Notice that this test is checking the deterministic implementation against the configured rules. It is not claiming that those thresholds are clinically validated or that the system diagnoses a condition.”

**[SHOW THE PASSING JUNIT SUMMARY, THEN RETURN TO THE DECK.]**

### [SLIDE 15 — JUnit database integration live demo · 1:45]

**EBRAHIM — LEAVE THE DECK.**

Run from the repository root:

mvn -f backend/pom.xml -Dtest=MedicationIntakeEventRepositoryTest test

**EBRAHIM:** “The previous example tested business logic without needing the database. This test checks that the persistence layer stores and retrieves the data correctly.

It starts a Spring JPA test context and uses Flyway migrations against an isolated H2 database running in PostgreSQL compatibility mode. The test creates a caregiver, recipient and medication, saves an intake event, flushes the database, clears the persistence context and then loads the event again.

We then assert that the caregiver, recipient and medication references are preserved, along with the intake state, verification state and timestamps. Other cases check that TAKEN, MISSED and UNSURE remain distinct values, and that verification is stored separately from the reported intake state.

This gives us evidence that the mapping and repository behave as expected after a real persistence round trip. It uses an isolated test database, not the database for the live web demonstration.”

**[SHOW THE PASSING TEST SUMMARY, THEN RETURN TO THE DECK.]**

### [SLIDE 16 — API testing with Postman · 2:15]

**ALAA — LEAVE THE DECK. USE POSTMAN DESKTOP COLLECTION RUNNER.**

**ALAA:** “Now I'll move one layer outward and test the HTTP API through Postman. The difference is that we are no longer calling a Java method directly; we are sending requests through the actual API boundary.

We import the Rafeek collection, set its baseUrl to the local backend origin, and run the eight folders in their documented order. The requests create and reuse tokens and resource IDs, so we do not reorder them. The collection covers authentication, recipients, daily notes, medications, safety signals, care plans, the optional BYOK path and security checks.

A passing API test does not always mean HTTP 200. For example, a request that should be rejected for missing authentication may correctly return 401. An ownership violation may correctly return 404. A conflict or invalid payload may return 409 or 422. The test passes when the actual response matches the contract.

Watch the caregiver-isolation checks: a second synthetic caregiver must not be able to read or modify the first caregiver's records. We use a disposable database and synthetic data only. The CI workflow runs the collection headlessly with Newman; this presentation demonstration is the Postman desktop Collection Runner.”

**Live evidence note:** The dedicated 3 December CI Postman job passed 95 requests, 95 test scripts and 129 assertions with zero failures. That is the CI result, not a claim about the live run in this room. Report the result actually shown by Collection Runner.

**[RUN THE COLLECTION OR SHOW THE PREPARED RUN SUMMARY, THEN RETURN TO THE DECK.]**

### [SLIDE 17 — Selenium browser live demo · 2:00]

**MAHMOUD — LEAVE THE DECK.**

**MAHMOUD:** “I worked on the React and TypeScript caregiver experience, including the bilingual interface, accessibility and right-to-left behaviour. Selenium gives us a way to check that the browser experience works as a user would encounter it.

The Java Selenium suite contains 27 scenarios. It runs across English and Arabic and four viewport widths: 1280, 768, 390 and 320 CSS pixels. That gives us eight language-and-viewport profiles.

For the live demonstration, we will run the MT-14 lost-confirmation-and-retry scenario. Watch how the browser handles the retry instead of accidentally creating a duplicate action.”

Run from docs/testing/selenium.

Windows PowerShell:

.\mvnw.cmd "-Dtest=NotesTest#mt14LostConfirmationAndRetry" "-Dqa.profiles=ar-320" "-Dqa.demo=true" test

Linux/macOS:

./mvnw "-Dtest=NotesTest#mt14LostConfirmationAndRetry" "-Dqa.profiles=ar-320" "-Dqa.demo=true" test

The historical 216-pass result was recorded against pinned application revision 30b01f08… on 2 December. Do not describe it as a current-branch run.

**[SHOW THE BROWSER ACTION AND THE JUNIT/SUREFIRE RESULT, THEN RETURN TO THE DECK.]**

### [SLIDE 18 — defect register and formal PDF report · 2:00]

**MAHMOUD — OPEN THE DEFECTS PDF.**

Open:

docs/testing/rafeek-defects-report.pdf

**MAHMOUD:** “Testing is not only about showing green results. We also need to record failures clearly so another developer can understand the problem, reproduce it, and verify the fix.

The report contains fourteen documented findings. Twelve are marked fixed and verified; two are marked closed with their remaining limitations recorded. The distinction matters: closed does not automatically mean fixed.

Let's look at DEF-004 as an example. A typed correction on a note containing a Not recorded observation previously caused an HTTP 500 response. The report records the affected component, setup, reproduction steps, expected and actual behaviour, evidence, root cause, fix and verification. The fix canonicalised null observation states, and it was verified by 18 out of 18 focused controller tests and the 700-test backend suite.

We are showing the historical report, not pretending the old failure still exists. The purpose of the PDF is to make the defect and its resolution traceable. The other reports document issues found across backend, Android, web and API testing.”

**[POINT OUT THE REPORT STRUCTURE AND STATUS; DO NOT STAGE THE OLD FAILURE.]**

---

## ACT VII — ALAA SHEHATA: CONNECTED WEB APPLICATION DEMO (slide 19)

### [SLIDE 19 — live web application demo · 4:15]

**ALAA — LEAVE THE DECK AND OPEN THE PREPARED WEB APPLICATION.**

**ALAA:** “We have looked at the architecture, implementation and tests. Now I'll bring those pieces together in the application itself. This is the connected web client, following the React → REST API → Spring Boot → PostgreSQL path we showed earlier.

I'll use a prepared synthetic caregiver and recipient. First, I sign in. Then I select the recipient and create a short daily note using synthetic observations. I save it, return to the recipient history and retrieve the note.

Now I'll add a correction. The important part is what happens next: when I reopen the history, the original daily note is still there. The correction appears separately, with its own traceable history. We are not silently rewriting what was originally recorded.

That is the central promise of Rafeek: caregivers can record what they observed, retrieve the history and add context later without losing the original record.”

**Live sequence and timing:**
1. Sign in with the prepared synthetic caregiver — 0:30.
2. Select the prepared recipient — 0:30.
3. Create a short note with synthetic observations — 1:00.
4. Save and retrieve it from recipient history — 0:45.
5. Add a correction — 0:45.
6. Reopen the original and show the separate correction event — 0:45.

Avoid external AI-provider calls. Keep the session, recipient and browser ready before the presentation. If the live environment fails, do not invent a successful result or expose secrets; explain the issue and use the prepared synthetic screenshots to finish the explanation.

---

## ACT VIII — ALAA SHEHATA: CLOSE (slide 20)

### [SLIDE 20 — closing · 0:30]

**ALAA:** “Care should never get lost in the handover. Rafeek keeps daily observations clear, corrections traceable, and care teams connected through a shared record.

Thank you to our supervisor, Mina Yonan, our training partner, GlobalKnowledge, and everyone who supported the project. And thank you to my teammates — Ebrahim, Mohamed and Mahmoud — for their work across the backend, security, database, testing and caregiver experience.

Thank you. We're happy to take your questions.”

Pause, make eye contact and leave the closing slide visible.

---

## Final delivery checklist

- Target runtime is exactly **30:00**, including the live demonstrations and speaker handoffs; Q&A is after the timed presentation unless the organiser says otherwise.
- Alaa presents slides 1–8, the quality-results slide 13, Postman slide 16, the web demo slide 19 and the close.
- Ebrahim presents the class diagram and DailyNoteService walkthrough, then returns for the medication-intake repository test.
- Mohamed presents the database overview and ERD, then the JUnit logic demonstration.
- Mahmoud presents Selenium and the formal defects PDF.
- Mention GitHub collaboration on slide 2: branches, pull requests, issues and reviews helped the team stay aligned.
- Explain the 700 tests as an accumulated backend JUnit regression suite and connect the test-first practice to the DEPI initiative classes. Do not double-count the live logic and integration examples.
- The latest JaCoCo figures are 93.2% line, 92.5% instruction, 76.5% branch, 93.8% method and 99.5% class coverage.
- The latest dedicated Postman CI job passed 95 requests, 95 scripts and 129 assertions. This is CI evidence, not the live desktop run.
- Selenium's 216 executions belong to a pinned earlier revision, not the current presentation branch.
- Keep the Postman demo in the desktop Collection Runner; distinguish it from Newman in CI.
- Use synthetic data only. Never display real care-recipient data, passwords, tokens or provider keys.
- Do not describe deterministic safety cues as diagnosis or clinically validated medical thresholds.
- DEF-004 is a historical fixed defect. Show the PDF; do not stage the old HTTP 500.