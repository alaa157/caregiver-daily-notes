# Rafeek — DEPI Presentation Presenter Notes

**DEPI Software Testing Track · Capstone · 20 slides · 30-minute run**

Companion to rafeek-pitch-deck.html and rafeek-pitch-deck.pptx. Press **N** in the browser deck for speaker notes.

## Run of show — 30 minutes

| # | Slide | Speaker | Time |
|---:|---|---|---:|
| 01 | Cover & introduction | Alaa Shehata | 0:30 |
| 02 | Team, responsibilities & GitHub collaboration | Alaa Shehata | 1:15 |
| 03 | The problem | Alaa Shehata | 1:00 |
| 04 | The solution | Alaa Shehata | 1:00 |
| 05 | Core capabilities | Alaa Shehata | 1:00 |
| 06 | Technology stack | Mahmoud Hewidy | 1:00 |
| 07 | Application architecture | Mahmoud Hewidy | 1:00 |
| 08 | Testing strategy | Mahmoud Hewidy | 1:15 |
| 09 | Java class diagram & OOP overview | Ebrahim Ahmed | 1:30 |
| 10 | End-to-end system workflow | Ebrahim Ahmed | 2:30 |
| 11 | Database overview | Mohamed Hemdan | 0:45 |
| 12 | PostgreSQL ERD | Mohamed Hemdan | 1:15 |
| 13 | Quality results & TDD approach | Mohamed Hemdan | 1:30 |
| 14 | JUnit logic live demo | Mohamed Hemdan | 1:45 |
| 15 | JUnit database integration demo | Ebrahim Ahmed | 1:45 |
| 16 | API live demo — Postman desktop | Alaa Shehata | 2:15 |
| 17 | Selenium browser demo | Mahmoud Hewidy | 2:00 |
| 18 | Defect register & formal PDF report | Mahmoud Hewidy | 2:00 |
| 19 | Connected web application demo | Alaa Shehata | 4:15 |
| 20 | Closing | Alaa Shehata | 0:30 |
|  | **Total planned presentation time** |  | **30:00** |

The 30-minute allocation includes speaker handoffs and live tool interaction. Keep audience Q&A after the timed presentation unless the event organiser has included it in the same slot.

**Speaker allocation:** Alaa 11:45 · Mahmoud 7:15 · Ebrahim 5:45 · Mohamed 5:15.

**Narrative order:** Alaa opens on slides 1–5; Mahmoud presents technology, architecture and testing strategy on slides 6–8; Ebrahim explains the class diagram, OOP concepts, end-to-end system flow and safe-save behaviour on slides 9–10, then returns for database integration on slide 15; Mohamed presents the database, ERD, quality results and TDD approach on slides 11–14; Alaa returns for Postman, the web application demo and close on slides 16 and 19–20; Mahmoud presents Selenium and defect reporting on slides 17–18.

---

---

## Slide 01 — Cover & introduction

**Speaker:** Alaa Shehata · **Time:** 0:30

“Good morning. We are presenting Rafeek — رفيق — a bilingual daily-care documentation and continuity platform built as our DEPI Software Testing capstone. Rafeek means companion: the goal is to help caregivers keep everyday observations together, so important context is easier to review and hand over.”

**Takeaway:** Rafeek keeps daily care observations in one consistent record.

## Slide 02 — Team & supervision

**Speaker:** Alaa Shehata · **Time:** 1:15

“I’m Alaa Shehata, project lead. Ebrahim focused on the daily-notes backend and its validation and history contracts. Mahmoud built the React and TypeScript caregiver experience, including accessibility and RTL. Mohamed worked on authentication, security, care plans and audit logging. Our supervisor is Mina Yonan, and our training partner is GlobalKnowledge. Our official DEPI group code is ONL5_SWD6_S2.”

**Team contributions:** Alaa Shehata — project lead and maintainer; Ebrahim Ahmed — backend engineering; Mahmoud Hewidy — frontend engineering; Mohamed Hemdan — backend and security.

## Slide 03 — The problem

**Speaker:** Alaa Shehata · **Time:** 1:00

“Everyday care creates a continuous stream of small observations. But those details can be scattered across notes, messages and memory. When a caregiver hands over to someone else, context may be incomplete. And when entries are inconsistent or silently overwritten, it becomes difficult to reconstruct the history. We are not claiming a measured prevalence rate here; we are describing the documentation problem our system is designed to address.”

**Takeaway:** Fragmented records make continuity harder.

## Slide 04 — The solution

**Speaker:** Alaa Shehata · **Time:** 1:00

“Rafeek is built around one repeatable cycle. A caregiver records observations in structured fields and their own words. The original record is preserved, while corrections are appended and remain traceable. The caregiver can then retrieve a recipient’s history by date and review the changes. The goal is a clearer record for the next handover, while keeping the caregiver in control.”

**Takeaway:** One record, with a history that can be reviewed.

## Slide 05 — Core capabilities

**Speaker:** Alaa Shehata · **Time:** 1:00

“The core workflow is supported by six capabilities. Caregivers can capture the main daily observations, record in Arabic or English, and search a recipient-specific timeline. The original record is retained when corrections are added. Medication tracking is recorded as medication and intake events. Deterministic backend rules can surface safety cues for caregiver review; they are not a diagnosis or a substitute for clinical judgement.”

**Takeaway:** Rafeek connects capture, history and review.

## Slide 06 — Technology stack

**Speaker:** Mahmoud Hewidy · **Time:** 1:00

“The main backend is built with Java 21 and Spring Boot 3.3.4. Spring Security and JWT handle authentication; Spring Data JPA and Hibernate handle persistence; PostgreSQL stores the backend records, with Flyway managing schema changes. Maven builds the project, JUnit 5 runs the tests, and JaCoCo measures coverage. The web client is React and TypeScript and talks to the backend through the REST API. The Android application is Kotlin and Jetpack Compose, with a standalone local-first Room database. Next, we’ll follow the application architecture and testing strategy.”

**Takeaway:** Java / Spring Boot is the connected backend core.

**Transition:** “Next, we follow the daily-note experience and the guarantees that keep its history reliable.”

---

## Slide 07 — Application architecture

**Speaker:** Mahmoud Hewidy · **Time:** 1:00

Explain the connected React / TypeScript → REST API → Java 21 / Spring Boot → PostgreSQL path. The backend authenticates the caregiver, validates the request, enforces recipient ownership and business rules, then reads or writes persistent records. Explicitly distinguish the standalone Kotlin / Jetpack Compose / Room Android app.

## Slide 08 — Testing strategy

**Speaker:** Mahmoud Hewidy · **Time:** 1:15

Present risk-led testing: cross-caregiver access, duplicate writes, original-note integrity, persistence, deterministic signals and bilingual/responsive browser workflows. Map them to JUnit logic, JUnit integration, Postman API and Selenium browser testing. Hand over to Ebrahim.

## Slide 09 — Java class diagram and OOP overview

**Speaker:** Ebrahim Ahmed · **Time:** 1:30

Use docs/pitch/assets/backend-class-diagram.png. Explain responsibilities: NoteController receives the REST request; DailyNoteService applies identity, validation, ownership and retry rules; DailyNoteRepository handles persistence; AuditService records an AuditEvent with the successful write. DailyNote is associated with caregiver and care recipient. Explain encapsulation (entity state is controlled), inheritance (DailyNote reuses ObservationColumns), and abstraction (the repository interface hides database details). This is an overview only: do not open the IDE or read source code.

## Slide 10 — End-to-end system workflow

**Speaker:** Ebrahim Ahmed · **Time:** 2:30

Follow one daily note through the connected system: React client → REST API → authentication/controller → DailyNoteService → DailyNoteRepository → PostgreSQL. The service uses the authenticated caregiver identity, validates the request/date, checks recipient ownership, handles matching retries safely, and commits the note and audit event in one transaction. A later correction is a separate append-only history entry; the original remains intact. Android is a separate local-first Kotlin/Room application. Explain responsibilities and user-visible flow, not method bodies or source code.

## Slide 11 — Database overview

**Speaker:** Mohamed Hemdan · **Time:** 0:45

Explain PostgreSQL, JPA/Hibernate, Flyway, foreign keys, uniqueness and transactions. The full schema contains twelve tables. Frame the explanation around ownership, consistency and record history.

## Slide 12 — PostgreSQL ERD

**Speaker:** Mohamed Hemdan · **Time:** 1:15

Use docs/pitch/assets/backend-postgresql-erd.png. Explain caregiver → recipient → notes, care-plan versions, medication records and intake events. Corrections are append-only batches/events. The diagram shows nine core tables; audit_events, safety_acknowledgements and recipient_create_requests are omitted.

## Slide 13 — Quality results and TDD

**Speaker:** Mohamed Hemdan · **Time:** 1:30

Report 700/700 backend JUnit tests passed with zero failures/errors. Explain JaCoCo values: 93.2% line, 92.5% instruction, 76.5% branch, 93.8% method and 99.5% class coverage. Postman CI: 95 requests, 95 scripts, 129 assertions and zero failures. Selenium 216 is a historical result from pinned revision 30b01f08…, not current-branch evidence.

Connect the 700 backend tests to the test-first mindset introduced during DEPI training: expected behaviour → test → implementation/change → regression run. Be precise: 700 is the accumulated backend regression suite, and the live JUnit examples are included in it.

## Slide 14 — JUnit logic live demo

**Speaker:** Mohamed Hemdan · **Time:** 1:45

Run the prepared JUnit logic scenario and show only the execution summary and result. Explain the below/at/above configured pain-threshold cases, repeated missed-medication reports across distinct dates, and explicit versus missing values. Do not open or explain source files. These are deterministic configured rules, not clinical validation.

Private presenter run command (keep off the projected screen):

mvn -f backend/pom.xml -Dtest=SafetySignalEvaluatorTest test

## Slide 15 — JUnit database integration live demo

**Speaker:** Ebrahim Ahmed · **Time:** 1:45

Run the prepared database integration scenario and show only the execution summary and result. Explain the user-visible outcome: after saving and retrieving a medication event, the caregiver, recipient, medication, intake status, verification status and time remain correct. Use an isolated test database; do not open or explain source files.

Private presenter run command (keep off the projected screen):

mvn -f backend/pom.xml -Dtest=MedicationIntakeEventRepositoryTest test

## Slide 16 — API testing with Postman

**Speaker:** Alaa Shehata · **Time:** 2:15

Use Postman desktop Collection Runner, not Newman. Select only three requests in this order: Register caregiver A (201; stores the JWT token), Create recipient (201; returns an ACTIVE recipient), and Create recipient - blank name rejected (422 expected). Set baseUrl to the backend origin without /api; the request URLs append /api. Use synthetic data and a disposable database. The 3 December Newman CI result (95 requests, 95 scripts, 129 assertions) is separate from this live three-request demo.

## Slide 17 — Selenium browser demo

**Speaker:** Mahmoud Hewidy · **Time:** 2:00

The suite contains 27 scenarios across English/Arabic and four viewport widths (1280, 768, 390, 320). Run the documented MT-14 retry scenario in demo mode. The recorded 216 executions were against pinned earlier revision 30b01f08…, not the current branch. Show browser behaviour and the test result, not source code.

## Slide 18 — Defect register and formal PDF

**Speaker:** Mahmoud Hewidy · **Time:** 2:00

Open docs/testing/rafeek-defects-report.pdf. It contains fourteen findings: twelve fixed and verified, two closed with limitations recorded. Show DEF-004 as a historical HTTP 500 on a typed correction when an observation was Not recorded. The fix was verified by 18/18 focused controller tests and the 700/700 backend suite. Do not stage the old failure or claim the manual checklist has been run.

## Slide 19 — Connected web application demo

**Speaker:** Alaa Shehata · **Time:** 4:15

Use the connected web app and synthetic records only. Sign in, select the prepared recipient, create a short note, save and retrieve it from history, add a correction, then show that the original remains intact while the correction appears separately and traceably. Avoid external AI-provider calls. Keep a prepared fallback screenshot set and be transparent if the live demo fails.

## Slide 20 — Closing

**Speaker:** Alaa Shehata · **Time:** 0:30

Deliver the closing line, thank the supervisor, training partner and teammates, then invite questions.

## Rehearsal checklist

- Rehearse to 30:00, including live tool interaction and handoffs; reserve Q&A separately unless scheduled otherwise.
- Prepare JUnit run configurations, Postman desktop, Selenium environment, defects PDF and web session before presenting. Show test results only; do not open or explain source code.
- Use synthetic data only; never expose credentials, tokens or provider keys.
- Do not count logic/integration demos on top of the 700 backend JUnit total.
- Do not describe coverage as correctness or deterministic cues as clinical validation.
- Keep the Selenium pinned-revision caveat and the difference between Newman CI and Postman desktop clear.
