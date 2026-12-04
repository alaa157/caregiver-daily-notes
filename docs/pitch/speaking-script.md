# Rafeek — DEPI Software Testing Presentation Script

**15 slides · 25:00 planned runtime · Four presenters**

## Slide 1 — Cover (0:30)
**Speaker: Alaa Shehata**

Good morning. We are presenting Rafeek — رفيق — a bilingual daily-care documentation and continuity platform built as our DEPI Software Testing capstone. Rafeek means companion: the goal is to help caregivers keep everyday observations together so important context is easier to review and hand over.

## Slide 2 — Team and supervision (1:15)
**Speaker: Alaa Shehata**

We are a four-person team. I am Alaa Shehata, project lead and maintainer. Ebrahim focused on the daily-notes backend, validation and record-history contracts. Mahmoud built the React and TypeScript caregiver experience, including accessibility and Arabic RTL. Mohamed worked on authentication, security, care plans and audit logging.

Our supervisor is Mina Yonan, our training partner is GlobalKnowledge, and our official DEPI group code is ONL5_SWD6_S2.

## Slide 3 — The problem (1:00)
**Speaker: Alaa Shehata**

Everyday care creates a continuous stream of small observations. But those details can be scattered across notes, messages and memory. When a caregiver hands over to someone else, context may be incomplete. And when entries are inconsistent or silently overwritten, it becomes difficult to reconstruct the history.

We are not claiming a measured prevalence rate here; we are describing the documentation problem our system is designed to address.

## Slide 4 — Solution and core capabilities (1:30)
**Speaker: Alaa Shehata**

Rafeek brings the daily record into one repeatable cycle. A caregiver records observations and their own words. The original note is preserved, while corrections are appended and remain traceable. The caregiver can retrieve a recipient's history by date and record type, then hand over a clearer bilingual record.

That workflow is supported by three groups of capabilities: a daily record for mood, appetite, sleep, mobility, pain, falls and medication status; Arabic and English layouts in the same record; and searchable history with medication intake events and deterministic safety cues for caregiver review.

Rafeek is care-support documentation. It is not a diagnostic system or medical advice.

## Slide 5 — Technology stack and architecture (1:15)
**Speaker: Mahmoud Hewidy**

The connected backend is built with Java 21 and Spring Boot 3.3.4. Spring Security and JWT handle authentication. Spring Data JPA and Hibernate handle persistence, and PostgreSQL stores the records with Flyway managing schema changes. Maven builds the project and JUnit 5 runs the automated tests.

The web client is React 18 and TypeScript and communicates through the REST API. Android is a separate application using Kotlin, Jetpack Compose and local-first Room storage. It is not another online client connected to this Spring backend.

For the connected web workflow, remember this path: React, REST API, Spring Boot, PostgreSQL. I'll hand over to Ebrahim to explain how the Java classes divide these responsibilities.

## Slide 6 — OOP design and daily-note workflow (2:30)
**Speaker: Ebrahim Ahmed**

Use the left side to follow one daily note from the browser request to its preserved history. The inset on the right connects those steps to the Java design.

NoteController receives the REST request and delegates to DailyNoteService. The service applies the business rules: it uses the signed-in caregiver identity, validates the request, and checks recipient ownership. It calls DailyNoteRepository to save or retrieve the note, while AuditService records the successful change.

The domain model connects Caregiver, CareRecipient and DailyNote. A caregiver owns their recipients, and each note belongs to the correct recipient. The diagram also illustrates three OOP concepts in the actual design: encapsulation keeps entity state controlled; inheritance lets DailyNote reuse shared observation fields through ObservationColumns; and abstraction lets the repository interface hide persistence details. We are not reading every field — focus on responsibilities and how the objects collaborate.

Now follow the request path. Authentication establishes who is signed in. Validation and ownership checks happen before saving. The note and its audit event are committed together. A matching retry returns the saved result instead of creating a duplicate; a conflicting payload is rejected. A later correction is recorded separately, so the original note remains intact.

That is the connection between the OOP structure and the behavior the tests will verify. I'll hand over to Mohamed to show how the records are organized in PostgreSQL.

## Slide 7 — PostgreSQL entity relationships (1:15)
**Speaker: Mohamed Hemdan**

This ERD shows nine core tables from the full twelve-table schema. Start with the caregiver: a caregiver owns care recipients, and the recipients' records remain scoped to that caregiver. Each recipient can have daily notes, care-plan versions and medication records.

The daily note is the original record for a recipient and date. Later corrections use separate addenda, correction batches and events, so the original is not silently overwritten. Medication intake events link back to the medication, recipient and caregiver, and preserve the reported intake state, verification state and recorded time.

One important distinction: JPA maps application entities to database tables, while Flyway manages schema migrations. Database tables are not Java classes. The ERD focuses on the nine core tables; three supporting tables are omitted for readability. I'll hand over to Mahmoud to explain how we tested these guarantees.

## Slide 8 — Testing approach (1:15)
**Speaker: Mahmoud Hewidy**

We chose the tests by starting with the risks. A caregiver must not see another caregiver's records. A retry must not create a duplicate. A correction must not silently replace the original note. Saved data must remain consistent, and the browser workflow must work in Arabic and English at different screen sizes.

That is why we use several levels together. JUnit checks backend rules and persistence. Postman checks the HTTP contract, including authentication, validation and ownership. Selenium checks the caregiver's browser experience. No single test level proves everything, so the layers complement each other.

Mohamed will now demonstrate the business-rule tests first.

## Slide 9 — JUnit logic live demo (1:45)
**Narrator: Mohamed Hemdan · Driver: Alaa Shehata**

Alaa will run the prepared test while I explain the cases and result. We will check the deterministic safety rules. For the pain threshold, the tests check one value below the configured limit, the value at the limit, and one above it: 6, 7 and 8 when the limit is 7. Another case checks repeated missed-medication reports: two reports on the same date count as one date; separate dates are what matter. We also distinguish explicit values from information that is missing.

This demonstrates boundary analysis and input categories. These are configured rules to support caregiver review, not diagnoses or clinically validated thresholds.

**Run:**

    mvn -f backend/pom.xml -Dtest=SafetySignalEvaluatorTest test

## Slide 10 — JUnit database integration live demo (1:45)
**Narrator: Ebrahim Ahmed · Driver: Alaa Shehata**

Alaa will run the prepared integration test while I explain what it verifies. This example checks that a medication event keeps the right information after it is saved and retrieved. We verify that the event still points to the correct caregiver, recipient and medication, and that intake status, verification status and recorded time are preserved.

This is database integration testing using an isolated test database, not production data.

**Run:**

    mvn -f backend/pom.xml -Dtest=MedicationIntakeEventRepositoryTest test

## Slide 11 — API testing with Postman (2:15)
**Narrator / driver: Alaa Shehata**

I'll run three API cases in Postman's desktop Collection Runner.

First, Register caregiver A creates a synthetic caregiver account and should return 201 Created with a login token. Next, Create recipient uses that token and should return 201 Created with an ACTIVE recipient. Finally, Create recipient — blank name rejected sends invalid input and should return 422. That last request is a passing test because the API correctly rejects the blank name.

Together, these cover successful registration, successful creation and validation of invalid input. We use synthetic data and a disposable database. The broader CI Collection Runner result is separate from this live three-request demonstration.

## Slide 12 — Selenium browser demo (2:00)
**Narrator: Mahmoud Hewidy · Driver: Alaa Shehata**

Selenium lets us check the browser workflow from the user's point of view. The suite contains 27 scenarios across English and Arabic and four viewport widths: 1280, 768, 390 and 320 CSS pixels. That gives us eight language-and-viewport profiles.

Alaa will start the MT-14 lost-confirmation-and-retry scenario while I narrate the browser behavior. Watch how the browser handles the retry without accidentally creating a duplicate.

Run from docs/testing/selenium:

    ./mvnw "-Dtest=NotesTest#mt14LostConfirmationAndRetry" "-Dqa.profiles=ar-320" "-Dqa.demo=true" test

On Windows, use .\mvnw.cmd with the same arguments.

The saved 216-pass result belongs to a pinned earlier application revision. Do not describe it as a fresh current-branch run.

## Slide 13 — Defect register and report (2:00)
**Speaker: Mahmoud Hewidy**

Testing is not only about showing green results. We also need to record failures clearly so another developer can understand the problem, reproduce it and verify the fix.

The report contains fourteen documented findings. Let's look at DEF-004 as a historical example. A typed correction on a note containing a Not recorded observation previously caused an HTTP 500 response. The fix was verified by focused controller regression tests.

We are showing the historical report, not pretending the old failure still exists. The purpose of the report is to make the defect and its resolution traceable.

## Slide 14 — Connected web application demo (4:15)
**Speaker: Alaa Shehata**

We have looked at the architecture, OOP design, database relationships and test evidence. Now I'll bring those pieces together in the application itself. This is the connected web client following the React, REST API, Spring Boot and PostgreSQL path.

I'll use a prepared synthetic caregiver and recipient. First, I sign in. Then I select the recipient and create a short daily note using synthetic observations. I save it, return to recipient history and retrieve the note.

Now I'll add a correction. When I reopen the history, the original daily note is still there. The correction appears separately, with its own traceable history. We are not silently rewriting what was originally recorded.

## Slide 15 — Closing (0:30)
**Speaker: Alaa Shehata**

Care should never get lost in the handover. Rafeek keeps daily observations clear, corrections traceable, and care teams connected through a shared record.

Thank you to our supervisor, Mina Yonan, our training partner, GlobalKnowledge, and everyone who supported the project. Thank you to my teammates — Ebrahim, Mohamed and Mahmoud — for their work across the backend, security, database, testing and caregiver experience.

Thank you. We're happy to take your questions.

---

## Timing check

| Slide | Time |
|---:|---:|
| 1 | 0:30 |
| 2 | 1:15 |
| 3 | 1:00 |
| 4 | 1:30 |
| 5 | 1:15 |
| 6 | 2:30 |
| 7 | 1:15 |
| 8 | 1:15 |
| 9 | 1:45 |
| 10 | 1:45 |
| 11 | 2:15 |
| 12 | 2:00 |
| 13 | 2:00 |
| 14 | 4:15 |
| 15 | 0:30 |
| **Total** | **25:00** |

The total excludes Q&A. Actual runtime will depend on live-tool setup and how long the audience discussion runs.
