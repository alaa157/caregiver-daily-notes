# Rafeek DEPI Presentation — Detailed Team Handoff

**Last updated:** 4 December 2026
**Repository:** alaa157/caregiver-daily-notes
**Working directory:** /root/workspace/wt-script
**Presentation branch:** docs/script-v2
**Presentation:** 20 slides · 30:00 planned runtime · four presenters

> This is the detailed preparation guide for the final 20-slide presentation. Use the approved final Arabic script for the exact spoken wording, and use this handoff for technical preparation, live-demo setup, evidence provenance, likely questions and rehearsal.

---

## 1. Current status and source of truth

The current presentation branch is docs/script-v2. The deck contains 20 slides and is designed for a 30-minute presentation, including speaker handoffs and live demonstrations.

### Final speaker split

| Presenter | Slides | Allocated time |
|---|---|---:|
| Alaa | 1–5, 16, 19–20 | 11:45 |
| Mahmoud Hewidy | 6–8, 17–18 | 7:15 |
| Ebrahim Ahmed | 9–10, 15 | 5:45 |
| Mohamed Hemdan | 11–14 | 5:15 |
| **Total** | **20 slides** | **30:00** |

This is the final allocation. Older notes may show a different owner for slides 6–8 or slide 13; do not reuse those allocations.

### Latest deck files on this branch

- PowerPoint: [rafeek-pitch-deck.pptx](https://github.com/alaa157/caregiver-daily-notes/blob/docs/script-v2/docs/pitch/rafeek-pitch-deck.pptx)
- Full PDF: [rafeek-pitch-deck.pdf](https://github.com/alaa157/caregiver-daily-notes/blob/docs/script-v2/docs/pitch/rafeek-pitch-deck.pdf)
- Compressed PDF: [rafeek-pitch-deck-compressed.pdf](https://github.com/alaa157/caregiver-daily-notes/blob/docs/script-v2/docs/pitch/rafeek-pitch-deck-compressed.pdf)
- Browser deck: [rafeek-pitch-deck.html](https://github.com/alaa157/caregiver-daily-notes/blob/docs/script-v2/docs/pitch/rafeek-pitch-deck.html)
- Presenter notes: [presenter-notes.md](https://github.com/alaa157/caregiver-daily-notes/blob/docs/script-v2/docs/pitch/presenter-notes.md)
- English script: [speaking-script.md](https://github.com/alaa157/caregiver-daily-notes/blob/docs/script-v2/docs/pitch/speaking-script.md)

The PowerPoint continuation was rebuilt after the final speaker reassignment and the Postman three-request demo change. The full and compressed PDFs were re-exported from that PowerPoint. Both PDFs were verified as 20 pages. HTML slide metadata and presenter notes were also updated for the Postman live demo.

**Repository note:** the final Arabic script supplied for this rehearsal is the spoken-word authority. The checked-in Arabic script file predates some of the latest wording changes in the supplied final script; do not assume the repository copy is word-for-word identical without reconciling it.

### Verify the branch before further edits

From the repository root:

~~~bash
git status --short --branch
git log -1 --oneline --decorate
git ls-remote origin refs/heads/docs/script-v2
~~~

The branch should be clean before starting a new edit. Rebuild generated files after changes, verify the remote branch tip after pushing, and do not assume the branch is merged into main.

[Open a pull request from docs/script-v2](https://github.com/alaa157/caregiver-daily-notes/pull/new/docs/script-v2)

---

## 2. The story the audience should understand

Rafeek (رفيق) is a daily-care documentation application. The family-caregiver scenario is deliberate: one family member may notice something during the day while another continues care later. The project focuses on making observations easier to record, retrieve and hand over.

The presentation should leave the audience with four ideas:

1. A shared record is more dependable than scattered notes or memory during a family handover.
2. A caregiver must only access recipients and records they are authorised to access.
3. A correction should be traceable and should not silently replace the original observation.
4. Testing evidence should show that these behaviours are checked at several levels, not merely that a screen loads.

### Main product capabilities

- Daily observations and recipient history.
- Arabic and English web experience.
- Separately traceable corrections while retaining the original note.
- Medication records and intake events.
- Deterministic safety cues that prompt caregiver review.
- Optional AI-related capabilities; AI is not the focus of this testing presentation.

**Safety boundary:** deterministic safety cues are assistance for caregiver review. They are not a medical diagnosis, are not presented as clinically validated thresholds and do not replace professional judgement.

### Architecture everyone must explain consistently

Connected web application:

~~~text
React / TypeScript web client
          ↓
        REST API
          ↓
   Java 21 / Spring Boot
          ↓
       PostgreSQL
~~~

Android is a separate, standalone, local-first application built with Kotlin and Jetpack Compose, using Room for local storage. It is **not** another online client connected to the Spring Boot backend in this presentation.

### Main behaviours to protect

- The authenticated caregiver identity determines ownership; do not trust a client-supplied owner value.
- The selected recipient must belong to that caregiver.
- The original daily note remains available after a correction.
- A correction is added as a separate traceable record.
- A safe retry after a lost confirmation must not create a duplicate note.
- The note and its audit event are committed together in the connected backend flow.

---

## 3. Final run of show

Times below are the final allocation in the approved script. The 30 minutes includes speaker transitions and tool operation. Audience Q&A follows unless the event organiser says otherwise.

| # | Slide | Presenter | Time | Main purpose |
|---:|---|---|---:|---|
| 1 | Cover | Alaa | 0:30 | Introduce Rafeek |
| 2 | Team and GitHub collaboration | Alaa | 1:15 | Introduce contributors and review workflow |
| 3 | The problem | Alaa | 1:00 | Family handover and lost information |
| 4 | The solution | Alaa | 1:00 | One organised record and traceable corrections |
| 5 | Core capabilities | Alaa | 1:00 | Bilingual support, medication, safety cues and optional AI |
| 6 | Technology used | Mahmoud | 1:00 | Main technology stack |
| 7 | Application architecture | Mahmoud | 1:00 | React → REST API → Spring Boot → PostgreSQL |
| 8 | Testing strategy | Mahmoud | 1:15 | Risks and complementary test levels |
| 9 | Java class diagram and OOP | Ebrahim | 1:30 | Class responsibilities, relationships and OOP |
| 10 | Complete daily-note workflow | Ebrahim | 2:30 | Identity, ownership, transaction, safe retry and correction |
| 11 | Database overview | Mohamed | 0:45 | Relational design and integrity |
| 12 | PostgreSQL ERD | Mohamed | 1:15 | How the main records relate |
| 13 | Quality results and TDD | Mohamed | 1:30 | JUnit result, coverage, CI evidence and DEPI test-first learning |
| 14 | JUnit logic demo | Mohamed | 1:45 | Safety-rule logic and boundary cases |
| 15 | JUnit integration demo | Ebrahim | 1:45 | Database save-and-retrieve behaviour |
| 16 | Postman API demo | Alaa | 2:15 | Three selected valid/invalid API requests |
| 17 | Selenium browser demo | Mahmoud | 2:00 | MT-14 safe-retry workflow |
| 18 | Defect register | Mahmoud | 2:00 | Formal report and fixed-defect example |
| 19 | Connected web application demo | Alaa | 4:15 | Create note, retrieve history, add correction |
| 20 | Closing | Alaa | 0:30 | Close and invite questions |

---

## 4. Individual presenter handoffs

## Alaa — slides 1–5, 16, 19–20

**Your role:** open the story, explain why Rafeek matters to a family sharing care, then return for the API and connected-web demonstrations and close.

### What to prepare

**Slides 1–2 — opening and team**

- Introduce Rafeek in one sentence: a daily-care documentation application that helps keep observations clear and retrievable during handover.
- Know each teammate's contribution. Do not take credit for another person's specific work.
- Explain GitHub collaboration practically: individual branches, issues, pull requests and review before merging.
- **Name consistency check:** the uploaded final spoken script says “علاء عادل” on slide 2, while the repository deck and team records have used “Alaa Shehata”. Confirm the name to be spoken before the event and make the script/deck consistent.

**Slides 3–5 — problem, solution and capabilities**

- Tell the family-caregiver scenario naturally. Do not turn it into a medical story or add prevalence statistics.
- Make the distinction clear: information is scattered during handover; Rafeek gives the family a shared record.
- The original-note/correction guarantee is the most important product behaviour to remember.
- Keep slide 5 at overview level. Do not repeat the detailed correction-history explanation from slide 4.
- Describe safety cues as prompts for review, not diagnoses.
- Mention AI as an optional capability only. The live presentation does not need an external AI-provider call.

### Slide 16 — Postman live demo

**Use Postman Desktop Collection Runner, not Newman. Run only these three requests in this exact order:**

1. **Register caregiver A**
   - Expected: HTTP 201 Created.
   - The test script stores the returned JWT token in collection variable token.

2. **Create recipient**
   - Uses the token saved by the first request.
   - Expected: HTTP 201 Created.
   - Confirm the returned recipient has lifecycle status ACTIVE.

3. **Create recipient - blank name rejected**
   - Sends a recipient payload with a blank name.
   - Expected: HTTP 422 Unprocessable Entity.
   - This is a passing test because the API correctly rejects invalid input.

**What the three requests demonstrate:** registration works, a valid authenticated create request works, and invalid input is rejected. The third request is not a failed test; the expected response is 422.

**Before the event**

- Start the backend and confirm it responds at the correct local origin.
- Import the collection at docs/testing/postman/rafeek-api.postman_collection.json if it is not already in Postman.
- Set collection variable baseUrl to the backend origin, for example http://localhost:8080. Do not append /api; the requests already include that path.
- Select only the three requests above in Collection Runner and preserve their order.
- Confirm that registration generates a fresh synthetic test email and saves the token.
- Use a disposable development/test database. Never use production or real care-recipient data.
- The collection creates and changes records; be ready to reset the database or use a fresh disposable one before rehearsal.

**Keep the CI result separate from the live result.** The documented 3 December Newman CI run passed 95 requests, 95 test scripts and 129 assertions with zero failures. That is not the expected count for the three-request live Postman demonstration. Report only what the live Collection Runner actually shows.

### Slide 19 — connected web application demo

Prepare one synthetic caregiver account and one synthetic recipient before the presentation. Keep the sign-in page ready.

Follow this exact order:

| Step | Action | Target time |
|---|---|---:|
| 1 | Sign in with the prepared synthetic caregiver | 0:30 |
| 2 | Select the prepared recipient | 0:30 |
| 3 | Create a short daily note using synthetic observations | 1:00 |
| 4 | Save it, open history and retrieve the note | 0:45 |
| 5 | Add a correction | 0:45 |
| 6 | Reopen history and show the original plus separate correction | 0:45 |
| **Total** |  | **4:15** |

The key visual proof is the final state: the original note remains and the correction appears separately. Do not spend too long entering sample text. Prepare the note text in advance.

**Fallback:** keep prepared synthetic screenshots available. If the live environment fails, say so and use the screenshots as an explanation. Do not claim the live demo passed if it did not.

### Likely questions for Alaa

- **Why show only three Postman requests?** They are a short example covering valid registration, valid authenticated creation and validation rejection. The full collection remains the broader API regression suite.
- **Why is 422 a passing result?** The test expects the API to reject a blank name. A response matching that expected contract is correct behaviour.
- **Does the CI result equal the three live requests?** No. The 95-request / 129-assertion result is the separate Newman CI run.
- **Why preserve the original note?** It keeps history reviewable and makes later corrections traceable rather than silently rewriting what was first recorded.

---

## Mahmoud Hewidy — slides 6–8, 17–18

**Your role:** explain the technology and connected web path, connect testing levels to project risks, then demonstrate the browser workflow and defect documentation.

### What to prepare

**Slide 6 — technology stack**

Be able to explain the role of each group without reading the slide as a list:

- Backend: Java 21 and Spring Boot.
- Data access and schema: PostgreSQL, JPA/Hibernate and Flyway.
- Web: React and TypeScript.
- Android: Kotlin, Jetpack Compose and Room, as a separate local-first application.
- Testing tools: JUnit, JaCoCo, Postman and Selenium.

**Slide 7 — architecture**

Explain the connected web path in order: React sends a request through the REST API; Spring Boot authenticates and checks it; PostgreSQL stores the records. Do not draw or describe Android as another frontend connected to this backend.

**Slide 8 — testing strategy**

Start with risks, not tool names:

- Caregiver A must not read caregiver B's records.
- A retry must not save a duplicate.
- A correction must not erase the original note.
- Persisted information must remain correct.
- The web workflow must remain usable in Arabic and English at different viewport sizes.

Then connect each risk to the right test level: JUnit logic, JUnit database integration, Postman HTTP/API and Selenium browser workflows.

### Slide 17 — Selenium live demo

The Selenium suite is in docs/testing/selenium.

**MT-14** is the selected live scenario. It simulates a user submitting a note, losing the save confirmation and retrying. The expected behaviour is that the same note is not created twice.

The suite contains:

- 27 browser scenarios.
- English and Arabic.
- Four viewport widths: 1280, 768, 390 and 320 CSS pixels.
- Eight language/viewport profiles in total.
- A historical 216-execution passing result, recorded on 2 December against a pinned earlier Task 9 revision (30b01f08…).

Do not state that the 216 executions were run against the current presentation branch. That is historical evidence for the pinned revision.

**Environment prerequisites**

- Java 21 JDK.
- Node.js 20 or later and npm.
- Google Chrome.
- Run the wrapper from docs/testing/selenium, where the Maven wrapper and pom.xml live.
- The first run may download Maven, the pinned application and build dependencies.

**Windows PowerShell — run MT-14 in demo mode:**

~~~powershell
.\mvnw.cmd "-Dtest=NotesTest#mt14LostConfirmationAndRetry" "-Dqa.profiles=ar-320" "-Dqa.demo=true" test
~~~

**Linux/macOS — run MT-14 in demo mode:**

~~~bash
./mvnw "-Dtest=NotesTest#mt14LostConfirmationAndRetry" "-Dqa.profiles=ar-320" "-Dqa.demo=true" test
~~~

In the browser demo, click التالي to advance through the Arabic walkthrough. Show the browser action and final test result; do not open or explain source files.

### Slide 18 — defect report

Open docs/testing/rafeek-defects-report.pdf before the session and navigate to DEF-004.

- The report records 14 findings.
- Twelve findings are fixed and verified.
- Two findings are closed with their remaining limitations documented in the report. Keep this distinction accurate if asked.
- DEF-004 is a historical HTTP 500 case when a correction was applied to a note with a Not recorded observation.
- The fix was verified by 18/18 focused controller tests and is included in the 700/700 backend JUnit result.
- The formal Test Case Specification is a separate 62-page document with 29 formal key cases.
- The manual regression checklist is NOT RUN. Do not describe manual regression or exploratory testing as completed.

The point of the walkthrough is traceability: the report lets someone understand the finding, observed behaviour, fix and verification evidence. Do not recreate the old HTTP 500 during the presentation.

### Likely questions for Mahmoud

- **What does Selenium prove that Postman does not?** Selenium exercises the visible browser journey. Postman checks the HTTP/API contract directly.
- **Why are there eight profiles?** Two interface languages multiplied by four viewport widths.
- **Is the 216 count current-branch evidence?** No. It belongs to the recorded run on the pinned earlier Task 9 revision.
- **What does DEF-004 demonstrate?** A concrete defect can be reproduced, diagnosed, fixed and verified with focused tests and the wider regression suite.
- **Was manual regression completed?** No. The checklist is prepared but marked NOT RUN.

---

## Ebrahim Ahmed — slides 9–10 and 15

**Your role:** explain the backend design at class level, follow one note through the connected system, then show a database integration test.

### Slide 9 — Java class diagram and OOP

Use the simplified class diagram in docs/pitch/assets/backend-class-diagram.png.

Know the responsibilities and relationships:

- NoteController receives the REST request.
- DailyNoteService applies business rules, including identity, validation, recipient ownership and safe retry.
- DailyNoteRepository saves and retrieves the note.
- AuditService records a successful change as an AuditEvent; be ready to explain this relationship if asked.
- Caregiver, CareRecipient and DailyNote show ownership and the recipient-to-note relationship.

The three OOP ideas:

- **Encapsulation:** object state is controlled through the class responsible for it.
- **Inheritance:** DailyNote reuses shared observation fields through ObservationColumns.
- **Abstraction:** the repository interface hides database implementation details from the service.

Do not open an IDE or walk through methods/fields. The slide is a conceptual design explanation, not a code review. Keep the explanation at the level of responsibility and relationships.

### Slide 10 — complete daily-note system workflow

Follow one request through the connected web application:

1. The caregiver uses the React web client.
2. The request reaches the REST API.
3. The backend identifies the authenticated caregiver. Ownership comes from authenticated identity, not a client-supplied owner value.
4. The request and date are validated.
5. The selected recipient is checked against that caregiver.
6. The daily note and its audit event are persisted in the same transaction.
7. If a save succeeded but confirmation was lost, retrying the same request returns the existing saved result rather than creating a duplicate.
8. A conflicting retry with different content is rejected rather than silently overwriting the record.
9. A later correction is recorded separately; the original remains in history.

The connected path is React → REST API → Spring Boot → PostgreSQL. Android is a separate local-first Kotlin/Room application.

### Slide 15 — JUnit database integration demo

Run the test from the repository root:

~~~bash
mvn -f backend/pom.xml -Dtest=MedicationIntakeEventRepositoryTest test
~~~

This is **Integration Testing** for persistence. The test uses an isolated H2 database in PostgreSQL compatibility mode, not production data.

What it verifies:

- The medication-intake event is saved and can be retrieved.
- The retrieved event remains linked to the correct caregiver, recipient and medication.
- The intake state is preserved.
- The verification state is preserved separately from intake state.
- The recorded time is preserved.

Keep the focus on the result. Do not open or explain source code during the presentation. Show the test summary and explain what remained correct after save and retrieval.

### Handoff from Mohamed into this demo

Mohamed presents the logic test on slide 14. Your slide 15 is deliberately a different example: move from business-rule logic to database integration. Make that contrast obvious in the first sentence, then run the repository test.

### Likely questions for Ebrahim

- **Why is slide 15 integration testing?** It exercises repository persistence and retrieval with a Spring/JPA test context and isolated database, not just a pure in-memory rule.
- **Why keep audit and note together in one transaction?** The note and its audit event should succeed or roll back together.
- **What is an idempotent retry?** Repeating the same request after a lost confirmation should return the original result rather than create another record.
- **What happens if the retry payload differs?** The conflicting request is rejected; the original record is not silently replaced.
- **Why use a repository interface?** The service depends on the persistence contract rather than database-specific operations.

---

## Mohamed Hemdan — slides 11–14

**Your role:** explain database integrity and the ERD, summarise quality evidence and test-first learning, then demonstrate business-rule logic with JUnit.

### Slides 11–12 — database and ERD

Slide 11 is about integrity principles, not a second technology-stack explanation:

- PostgreSQL is the relational database for the connected web backend.
- JPA/Hibernate map Java entities to relational tables.
- Flyway manages ordered, versioned schema migrations.
- Foreign keys protect relationships.
- Unique constraints prevent disallowed duplicates.
- Transactions keep related changes together.

Slide 12 is about the relationships shown in the ERD:

- A caregiver owns their care recipients.
- A recipient is related to daily notes, care-plan records and medication records.
- The original daily note remains available.
- Corrections are represented by separate batches/events.
- Medication intake events record state and time; verification state is distinct from intake state.

The full backend schema has 12 tables; the presentation ERD focuses on 9 core tables. The three omitted supporting tables are audit_events, safety_acknowledgements and recipient_create_requests. The final spoken script may omit these counts to keep the explanation natural; know them in case of a technical question.

### Slide 13 — quality evidence and TDD

Keep the evidence categories distinct:

- Backend JUnit: 700 tests passed, zero failures and zero errors.
- JaCoCo coverage: 93.2% line, 92.5% instruction and 76.5% branch coverage from the 3 December measurement.
- The 93.8% method and 99.5% class coverage values came from an earlier 19 November measurement. Do not present all five values as one same-time execution snapshot if asked about provenance.
- Postman CI on 3 December: 95 requests, 95 scripts, 129 assertions and zero failures. This is the Newman CI run, not the live three-request Postman demonstration.
- Selenium: 216 executions across eight profiles, recorded on 2 December against pinned earlier revision 30b01f08…, not the current presentation branch.

Connect the 700 tests to the test-first mindset learned during the DEPI initiative: identify expected behaviour, express it as a test, implement or adjust the code, then rerun the test as a regression check. Explain that this mindset was applied during project development; do not claim every historical test was written before its implementation.

The 700 is the accumulated backend JUnit regression suite. The live JUnit logic example on slide 14 and the database integration example on slide 15 are already included in that total. Do not add them again.

### Slide 14 — JUnit logic demo

Run from the repository root:

~~~bash
mvn -f backend/pom.xml -Dtest=SafetySignalEvaluatorTest test
~~~

Show only the passing test summary. Keep source files closed.

Explain the selected behaviour:

- If the configured pain threshold is 7, a value of 6 does not raise the signal, while 7 and 8 do.
- Repeated missed-medication reports count distinct dates, not raw report count. Two reports on the same date count as one date.
- The tests distinguish explicit inputs from missing values.

This is an example of boundary-value testing and input-category checks. These are deterministic application rules to help caregiver review, not medical diagnoses or clinically validated thresholds.

### Handoff to Ebrahim

After your logic test, Ebrahim presents a different level of testing on slide 15: database integration. The audience should hear the contrast clearly—your test checks the configured rule outcome; the next test checks persistence and retrieval.

### Likely questions for Mohamed

- **Does 93.2% coverage mean the system has no bugs?** No. Coverage is useful evidence about exercised code, but it does not prove every output is correct or all defects are absent.
- **Are all JaCoCo values from the same report?** No. Line/instruction/branch are from 3 December; method/class are from 19 November.
- **Do the live JUnit tests add two more to 700?** No. They are already included in the accumulated backend suite.
- **Are the safety thresholds medically validated?** No. They are configured deterministic cues for caregiver review.
- **Were all tests written before the code?** Do not claim that. Explain the test-first mindset learned in DEPI and applied to parts of the project.

---

## 5. Demo runbook — all presenters

### A. JUnit logic — Mohamed, slide 14

From repository root:

~~~bash
mvn -f backend/pom.xml -Dtest=SafetySignalEvaluatorTest test
~~~

Expected display: passing JUnit/Maven summary. Keep the terminal focused on test output. Do not open source code.

### B. JUnit database integration — Ebrahim, slide 15

From repository root:

~~~bash
mvn -f backend/pom.xml -Dtest=MedicationIntakeEventRepositoryTest test
~~~

Expected display: passing integration-test summary. The test uses isolated H2 in PostgreSQL mode; it does not touch production data.

### C. Postman live demo — Alaa, slide 16

Open Postman Desktop → Collection Runner. Select exactly these requests:

    Register caregiver A
    Create recipient
    Create recipient - blank name rejected

Keep that order. The first request generates and stores the test token; the next two use it.

Expected status sequence:

    201 Created
    201 Created  (recipient lifecycleStatus = ACTIVE)
    422 Unprocessable Entity

Use a disposable development database and synthetic account/recipient data. Set baseUrl to the backend origin without /api. Do not run the complete eight-folder collection during this short live demo unless the presenter explicitly chooses to extend the allotted time. The full collection remains the broader API regression suite.

### D. Selenium MT-14 — Mahmoud, slide 17

Work from docs/testing/selenium.

Windows PowerShell:

~~~powershell
.\mvnw.cmd "-Dtest=NotesTest#mt14LostConfirmationAndRetry" "-Dqa.profiles=ar-320" "-Dqa.demo=true" test
~~~

Linux/macOS:

~~~bash
./mvnw "-Dtest=NotesTest#mt14LostConfirmationAndRetry" "-Dqa.profiles=ar-320" "-Dqa.demo=true" test
~~~

Requirements: Java 21 JDK, Node.js 20+, npm and Chrome. In demo mode, use the browser's Next button (التالي) to advance the Arabic walkthrough. Show the browser interaction and test result.

The Run-Selenium.cmd helper and full mvnw test are for running the broader suite, not necessary for the short MT-14 live presentation.

### E. Defect report — Mahmoud, slide 18

Open docs/testing/rafeek-defects-report.pdf and navigate to DEF-004. Explain the old failure and verification evidence; do not attempt to recreate the historical failure.

### F. Connected web app — Alaa, slide 19

Prepare:

- A synthetic caregiver account.
- A synthetic recipient assigned to that caregiver.
- A stable local web/backend environment.
- A short sample note ready to type or paste.
- A clean browser session with no real account, patient data or exposed credentials.

Demonstrate sign-in → recipient selection → note creation → save → history retrieval → correction → original and separate correction visible. No external AI-provider call is needed.

---

## 6. Evidence, provenance and claims that must stay accurate

| Evidence | What may be said | Qualification |
|---|---|---|
| Backend JUnit | 700/700 passed; zero failures and errors | Accumulated backend regression suite; includes slides 14 and 15 tests |
| JaCoCo | 93.2% line, 92.5% instruction, 76.5% branch | 3 December measurement |
| JaCoCo older values | 93.8% method, 99.5% class | 19 November measurement; separate snapshot |
| Postman CI | 95 requests, 95 scripts, 129 assertions, zero failures | 3 December Newman CI run |
| Live Postman | Three selected requests; expected 201 / 201 / 422 | Separate from the full CI collection result |
| Selenium | 216 passed executions, 27 scenarios × 8 profiles | 2 December run on pinned earlier Task 9 revision 30b01f08…; not current-branch evidence |
| Defect report | 14 findings; 12 fixed and verified | Full report contains detailed record and remaining limitations |
| DEF-004 | Historical HTTP 500 on typed correction with Not recorded observation | Fixed; 18/18 focused controller tests and included in backend regression suite |
| Formal test cases | 62-page specification, 29 formal key cases | Separate from defect report |
| Manual regression | Checklist exists | Status is NOT RUN; do not claim a completed manual regression pass |

### Avoid these claims

- Do not say that the entire CI workflow was green. The separate browser-test job in the documented workflow was cancelled.
- Do not describe the 216 Selenium executions as running on the current branch.
- Do not describe the live three-request Postman demo as the 95-request Newman CI result.
- Do not add slide 14 and slide 15 JUnit examples to the 700 total again.
- Do not say that all JaCoCo metrics came from the same report date.
- Do not say manual regression or exploratory testing was completed; the checklist is NOT RUN.
- Do not present deterministic safety cues as medical diagnosis, clinically validated thresholds or treatment advice.
- Do not depict Android as connected to the Spring Boot web backend.
- Do not claim all 14 defect findings are fixed; use the report's actual statuses.
- Do not expose real caregiver/recipient information, passwords, JWTs, provider keys or other secrets.

---

## 7. Likely audience questions — shared answer guide

**What problem does Rafeek solve?**
It helps a family keep daily-care observations in one place so information is easier to retrieve during handover.

**Why are corrections stored separately?**
So the original observation remains available and later changes can be reviewed as separate traceable events.

**How do you prevent one caregiver from seeing another caregiver's data?**
The backend derives caregiver identity from the authenticated session and checks recipient ownership before allowing access.

**What happens when the save confirmation is lost and the user retries?**
The same request returns the already-saved result rather than creating a duplicate. A conflicting payload is rejected.

**Why are the note and audit event saved in one transaction?**
They describe one successful change. Committing them together avoids a saved note with missing audit history or an audit event without the corresponding note change.

**Why use multiple testing tools?**
JUnit checks backend logic and persistence, Postman checks real HTTP/API contracts, and Selenium exercises browser workflows. Each level catches a different class of problem.

**Does coverage prove correctness?**
No. Coverage is useful evidence about exercised code, but it does not prove every possible output is correct.

**Are safety signals a diagnosis?**
No. They are deterministic cues intended to prompt caregiver review, not clinical diagnoses.

**Is Android another client of the Spring backend?**
No. Android is a separate local-first Kotlin/Jetpack Compose application using Room.

**Why are some negative HTTP responses considered passing?**
The expected response depends on the request. A blank-name create request should be rejected with 422; the test passes when the actual response matches that expected contract.

**What is the difference between intake state and verification state?**
Intake state records what was reported, such as Taken, Missed or Unsure. Verification state separately records whether the information was verified. They are not interchangeable.

**Was the 216 Selenium count executed on the final branch?**
No. It is a recorded run against a pinned earlier Task 9 revision.

**Was the manual regression checklist completed?**
No. It is prepared and marked NOT RUN.

**Were all tests written before implementation?**
Do not claim that. The project applied the test-first mindset learned through DEPI training to parts of the development and regression process.

---

## 8. Rehearsal plan

### Individual rehearsal

Each speaker should:

1. Rehearse their allocated slides out loud, without reading every word from the screen.
2. Know the purpose of each slide and the one main message the audience should remember.
3. Practise the handoff sentence into and out of their section.
4. Keep the spoken explanation within the allocated time.
5. Be able to answer likely questions in their speaker section without opening source code.
6. Rehearse the live demo twice: once from a clean start and once using the fallback plan.

### Full-team rehearsal

Run one uninterrupted rehearsal with all four speakers:

- Target the full 30:00, including switching windows and tool operation.
- Do not pause to explain implementation details that are not in the script.
- Have the next speaker ready before the current speaker finishes.
- Practise switching between slides, terminal, Postman, browser, PDF and web app.
- Have one teammate act as evaluator and ask questions at the end.
- If a demo exceeds its time, shorten the explanation rather than rushing the final product demo or skipping the closing.

### Room and laptop setup

- Open the PowerPoint deck and keep the PDF as a backup.
- If using the HTML deck, test keyboard navigation and presenter notes in the actual browser.
- Set screen scaling so terminal output and Postman results are readable from the room.
- Increase terminal font size before the JUnit demos.
- Keep browser tabs, URLs and terminal paths prepared.
- Disable notifications and close unrelated windows.
- Do not show environment files, secrets, personal account data or provider keys.
- Test projection and adapters if applicable.
- Keep the defect PDF on DEF-004 before the talk.
- Ensure the Postman environment uses a disposable database and synthetic account.
- Ensure the Selenium browser is available and the MT-14 command is ready.
- Keep the synthetic web demo account and recipient prepared.

### Last-minute safety checks

- [ ] Presenter names and pronunciations confirmed.
- [ ] Speaker split matches this handoff.
- [ ] 30:00 run of show rehearsed.
- [ ] JUnit logic command works.
- [ ] JUnit integration command works.
- [ ] Postman selected requests and order verified.
- [ ] Postman baseUrl is correct and database is disposable.
- [ ] Selenium prerequisites and MT-14 command verified.
- [ ] Defect PDF opens at DEF-004.
- [ ] Web demo caregiver and recipient are synthetic.
- [ ] Original note and separate correction are visible in rehearsal.
- [ ] Fallback screenshots are ready.
- [ ] No real care data, credentials, JWTs or API keys are visible.
- [ ] No one claims manual regression passed.
- [ ] No one calls the safety cues a diagnosis.

---

## 9. Repository map and maintenance instructions

### Main presentation outputs

| Path | Purpose |
|---|---|
| docs/pitch/rafeek-pitch-deck.pptx | Editable PowerPoint |
| docs/pitch/rafeek-pitch-deck.pdf | Full 20-page PDF |
| docs/pitch/rafeek-pitch-deck-compressed.pdf | Compressed 20-page PDF |
| docs/pitch/rafeek-pitch-deck.html | Browser deck with keyboard navigation and presenter-note overlay |
| docs/pitch/presenter-notes.md | Run of show and technical presenter cues |
| docs/pitch/speaking-script.md | English speaking script |
| docs/pitch/speaking-script-new.md | Repository Arabic script draft; reconcile against the approved final script supplied for this rehearsal before treating it as identical |
| docs/pitch/HANDOFF.md | This maintainer handoff |

### Build and update sources

| File | Responsibility |
|---|---|
| docs/pitch/build_opening.py | Rebuilds PowerPoint slides 1–6 while preserving continuation |
| docs/pitch/update_opening_html.py | Updates the first six HTML slides |
| docs/pitch/build_chapter.py | Rebuilds PowerPoint slides 7–20 while preserving slides 1–6 |
| docs/pitch/update_chapter_html.py | Rebuilds HTML slides 7–20 |
| docs/pitch/update_chapter_docs.py | Regenerates presenter notes and the English continuation script |

**Important:** generated PowerPoint, HTML and PDF files should be rebuilt from their source scripts. Do not hand-edit only an exported PDF or HTML output and assume the change will survive the next build.

When changing the Postman live demo, update all of these together:

- docs/pitch/build_chapter.py
- docs/pitch/update_chapter_html.py
- docs/pitch/update_chapter_docs.py
- docs/pitch/presenter-notes.md
- Generated PowerPoint, HTML and PDF exports

### Related testing evidence

- docs/testing/postman/README.md
- docs/testing/postman/rafeek-api.postman_collection.json
- docs/testing/selenium/README.md
- docs/testing/selenium/evidence/run.json
- docs/testing/rafeek-defects-report.pdf
- docs/testing/rafeek-test-cases.pdf
- docs/testing/defects/
- docs/testing/coverage/
- docs/pitch/assets/manual-test-checklist.csv

### Rebuild commands

From the repository root, after changing continuation slide sources:

~~~bash
python3 docs/pitch/update_chapter_docs.py
python3 docs/pitch/update_chapter_html.py
python3 docs/pitch/build_chapter.py
~~~

For opening-slide changes, use the opening sources as well:

~~~bash
python3 docs/pitch/build_opening.py
python3 docs/pitch/update_opening_html.py
~~~

Check Python syntax:

~~~bash
python3 -m py_compile docs/pitch/build_opening.py docs/pitch/build_chapter.py docs/pitch/update_opening_html.py docs/pitch/update_chapter_html.py docs/pitch/update_chapter_docs.py
~~~

Export a fresh full PDF after rebuilding PowerPoint. Example on Linux with LibreOffice and Ghostscript:

~~~bash
mkdir -p /tmp/rafeek-export
libreoffice --headless --convert-to pdf --outdir /tmp/rafeek-export docs/pitch/rafeek-pitch-deck.pptx
mv /tmp/rafeek-export/rafeek-pitch-deck.pdf docs/pitch/rafeek-pitch-deck.pdf
gs -sDEVICE=pdfwrite -dCompatibilityLevel=1.4 -dPDFSETTINGS=/ebook -dNOPAUSE -dQUIET -dBATCH -sOutputFile=docs/pitch/rafeek-pitch-deck-compressed.pdf docs/pitch/rafeek-pitch-deck.pdf
~~~

Then verify:

~~~bash
pdfinfo docs/pitch/rafeek-pitch-deck.pdf
pdfinfo docs/pitch/rafeek-pitch-deck-compressed.pdf
git diff --check
git status --short
~~~

Both PDF exports should contain 20 pages. Render important slides after changes and inspect them at presentation size; do not rely on source-code dimensions alone.

### Commit and push

Before committing:

- Check git diff and git diff --check.
- Verify HTML presenter metadata for all 20 slides.
- Confirm the speaker allocation and total timing.
- Confirm PowerPoint and PDFs reflect the same presenter allocation.
- Confirm every generated-file change has its corresponding source change when appropriate.

Push to docs/script-v2 only after local validation. Then verify the remote branch tip using git ls-remote origin refs/heads/docs/script-v2.

---

## 10. Final delivery principles

The presentation succeeds when the audience can follow the family-caregiver problem, understand the connected web architecture, see why the original note and correction history matter, and trust the testing evidence because its scope is stated accurately.

Keep explanations at the level of system behaviour and test evidence. The class diagram is a design explanation, not an invitation to open an IDE. Live demos should show expected outcomes without turning into unplanned troubleshooting sessions. Use synthetic data throughout and be honest about the scope of every reported result.
