from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
PITCH = ROOT / "docs" / "pitch"

run_block = """## Run of show — 30 minutes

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
"""

notes_tail = r"""## Slide 07 — Application architecture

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
"""

script_tail = r"""### [SLIDE 7 — application architecture · 1:00]

**MAHMOUD:** “The caregiver uses the React and TypeScript client. It sends a request through the REST API. The Java 21 and Spring Boot backend authenticates the caregiver, checks the request and recipient ownership, applies the business rules, and reads or writes PostgreSQL.

The Android application is separate. It is built with Kotlin and Jetpack Compose and stores data locally with Room. It is not another online client connected to this Spring backend. For the connected workflow, remember this path: React → REST API → Spring Boot → PostgreSQL.”

### [SLIDE 8 — testing strategy · 1:15]

**MAHMOUD:** “We chose our tests by starting with the risks. A caregiver must not see another caregiver's records. A retry must not create a duplicate. A correction must not silently replace the original note. Saved data must remain consistent, and the browser workflow must work in Arabic and English on different screen sizes.

That is why we use several levels together. JUnit checks the backend rules and persistence. Postman checks the actual HTTP contract, including authentication, validation and ownership. Selenium checks the browser experience from the user's point of view.

We also used boundary-value examples, state-transition checks and error-focused cases such as missing values and repeated requests. No single test level proves everything, so the layers complement each other. I'll hand over to Ebrahim to walk through the class diagram and how the complete system handles a daily note.”

---

## ACT III — EBRAHIM AHMED: CLASS DESIGN AND END-TO-END SYSTEM (slides 9–10)

### [SLIDE 9 — Java class diagram and OOP · 1:30]

**EBRAHIM:** “This diagram is a map of the main classes involved in one daily note. We do not need to read every field or method; the important thing is to understand each responsibility and how the classes work together.

The NoteController receives the REST request and passes the work to DailyNoteService. The service applies the business rules, such as identity, validation, recipient ownership and safe retries. It uses DailyNoteRepository to save or retrieve the note. AuditService records an AuditEvent with the successful change.

The diagram also shows the relationships between Caregiver, CareRecipient and DailyNote. A caregiver owns their recipients, and the note is associated with the right caregiver and recipient.

There are three object-oriented concepts here. Encapsulation keeps an object's state controlled behind its class. Inheritance lets DailyNote reuse shared observation fields through ObservationColumns. Abstraction means the repository interface hides the database details from the service. These ideas help separate responsibilities and make the system easier to maintain and test.”

### [SLIDE 10 — end-to-end system workflow · 2:30]

**EBRAHIM:** “Now let's follow the whole system rather than an individual class. The caregiver starts in the React web client. The request reaches the REST API, then the backend identifies the signed-in caregiver before it processes the note.

The service validates the request and date, checks that the selected recipient belongs to that caregiver, and then saves the note. The note and its audit event are committed together, so the record and its history stay consistent.

There is also a safe-retry guarantee. Suppose the save succeeded but the confirmation was lost. When the caregiver repeats the same request, the system returns the already-saved result rather than creating a duplicate. If the new request conflicts with a different payload, it is rejected instead of silently changing the record.

A later correction is recorded separately. The original note remains available, and the history shows the additional information as a separate entry.

So the complete web path is React → REST API → Java and Spring Boot → PostgreSQL, with authentication, ownership, validation, persistence and audit along the way. The Android app is a separate local-first Kotlin and Room application. That's the overall system behaviour we want to preserve.”

---

## ACT IV — MOHAMED HEMDAN: DATABASE, QUALITY EVIDENCE AND LOGIC TEST (slides 11–14)

### [SLIDE 11 — database overview · 0:45]

**MOHAMED:** “PostgreSQL is the relational database for the connected web application. JPA and Hibernate map the application's data to relational tables, while Flyway manages schema changes as versioned migrations.

Foreign keys preserve relationships. Uniqueness constraints prevent duplicate records where the business rules require uniqueness. Transactions keep related changes together.

The full backend schema contains twelve tables. The next slide focuses on nine core tables so that the most important ownership and history relationships are easy to follow.”

### [SLIDE 12 — PostgreSQL ERD · 1:15]

**MOHAMED:** “Start with the caregiver. A caregiver owns care recipients, and the records underneath those recipients remain scoped to that caregiver. Each recipient can have daily notes, care-plan versions and medication records.

The daily note is the original record for a recipient and date. Later corrections are represented through separate addenda and correction batches and events. That is important because a correction should be traceable instead of silently overwriting the original.

Medication intake events link to the medication, recipient and caregiver. They retain the reported intake state and the time it occurred. Verification state is kept separately from the reported intake state.

This presentation diagram shows nine core tables. The full schema contains twelve; audit_events, safety_acknowledgements and recipient_create_requests are omitted here to keep the picture readable.”

---

### [SLIDE 13 — quality results · 1:30]

**MOHAMED:** “This slide brings the evidence together, but the four panels measure different things.

The backend JUnit suite recorded 700 tests passed, with zero failures and zero errors. JaCoCo measured 93.2 percent line coverage, 92.5 percent instruction coverage, 76.5 percent branch coverage, 93.8 percent method coverage and 99.5 percent class coverage. The expanded Postman collection passed 95 requests and 129 assertions in its dedicated CI run. The Selenium figure is 216 executions across eight language and viewport profiles, but that result belongs to a pinned earlier application revision, not the current presentation branch.

During DEPI training, we learned the test-first mindset: define expected behaviour, express it in a test, implement or adjust the solution, and keep the test as a regression check. We applied that mindset to risky behaviours such as ownership, duplicate requests, corrections, medication events and safety rules. The 700 tests are the accumulated backend regression suite; the examples we demonstrate are already included in that total.

Coverage tells us which code was exercised. It does not by itself prove correctness or clinical validity.”

### [SLIDE 14 — JUnit logic live demo · 1:45]

**MOHAMED — RUN THE PREPARED TEST SCENARIO. DO NOT OPEN SOURCE FILES.**

Private presenter run command (keep off the projected screen):

mvn -f backend/pom.xml -Dtest=SafetySignalEvaluatorTest test

**MOHAMED:** “For the pain threshold, the test checks one value below the configured limit, the value at the limit, and one above it: 6, 7 and 8 when the limit is 7. Another case checks repeated missed-medication reports: two reports on the same date count as one date; separate dates are what matter. We also distinguish explicit values from information that is missing.

This demonstrates boundary analysis and input categories. These are configured rules to support caregiver review, not a diagnosis and not clinically validated thresholds.”

**[SHOW THE PASSING TEST SUMMARY ONLY.]**

### [SLIDE 15 — JUnit database integration live demo · 1:45]

**EBRAHIM — RUN THE PREPARED TEST SCENARIO. DO NOT OPEN SOURCE FILES.**

Private presenter run command (keep off the projected screen):

mvn -f backend/pom.xml -Dtest=MedicationIntakeEventRepositoryTest test

**EBRAHIM:** “This example checks that a medication event keeps the right information after it is saved and retrieved. We verify that the event still points to the correct caregiver, recipient and medication, and that intake status, verification status and recorded time are preserved.

This is database integration testing using an isolated test database, not production data. We can explain what the result proves without opening the implementation.”

**[SHOW THE PASSING TEST SUMMARY ONLY.]**

## ACT V — ALAA SHEHATA: LIVE DEMONSTRATIONS (slides 16, 19–20)

### [SLIDE 16 — API testing with Postman · 2:15]

**ALAA — USE POSTMAN DESKTOP COLLECTION RUNNER.**

**ALAA:** “Now I'll show three simple API cases in Postman's desktop Collection Runner.

First, `Register caregiver A` creates a synthetic caregiver account and should return 201 Created with a login token. Next, `Create recipient` uses that token and should return 201 Created with an ACTIVE recipient. Finally, `Create recipient - blank name rejected` sends invalid input and should return 422. That last request is a passing test because the API correctly rejects the blank name.

Together, these cover successful registration, successful creation and validation of invalid input. We use synthetic data and a disposable database. The separate 3 December Newman CI run passed 95 requests, 95 scripts and 129 assertions; that is not the result of this live three-request demonstration.”

**[RUN ONLY THE THREE SELECTED REQUESTS IN THE STATED ORDER.]**

### [SLIDE 17 — Selenium browser demo · 2:00]

**MAHMOUD — RUN THE PREPARED SELENIUM SCENARIO.**

**MAHMOUD:** “Selenium lets us check the browser workflow from the user's point of view. The suite contains 27 scenarios across English and Arabic and four viewport widths: 1280, 768, 390 and 320 CSS pixels. That gives us eight language-and-viewport profiles.

For the demonstration, we'll run the MT-14 lost-confirmation-and-retry scenario. Watch how the browser handles the retry without accidentally creating a duplicate.”

Run from docs/testing/selenium.

Windows PowerShell:

.\mvnw.cmd "-Dtest=NotesTest#mt14LostConfirmationAndRetry" "-Dqa.profiles=ar-320" "-Dqa.demo=true" test

Linux/macOS:

./mvnw "-Dtest=NotesTest#mt14LostConfirmationAndRetry" "-Dqa.profiles=ar-320" "-Dqa.demo=true" test

The historical 216-pass result was recorded against pinned application revision 30b01f08… on 2 December. Do not describe it as a current-branch run.

**[SHOW THE BROWSER ACTION AND TEST RESULT.]**

### [SLIDE 18 — defect register and formal PDF report · 2:00]

**MAHMOUD — OPEN THE DEFECTS PDF.**

Open:

docs/testing/rafeek-defects-report.pdf

**MAHMOUD:** “Testing is not only about showing green results. We also need to record failures clearly so another developer can understand the problem, reproduce it, and verify the fix.

The report contains fourteen documented findings. Twelve are marked fixed and verified; two are marked closed with their remaining limitations recorded. Closed does not automatically mean fixed.

Let's look at DEF-004 as a historical example. A typed correction on a note containing a Not recorded observation previously caused an HTTP 500 response. The fix was verified by 18 out of 18 focused controller tests and the 700-test backend suite.

We are showing the historical report, not pretending the old failure still exists. The purpose of the PDF is to make the defect and its resolution traceable.”

**[SHOW THE REPORT STRUCTURE AND STATUS; DO NOT STAGE THE OLD FAILURE.]**

### [SLIDE 19 — live web application demo · 4:15]

**ALAA — OPEN THE PREPARED WEB APPLICATION.**

**ALAA:** “We have looked at the architecture, class relationships and test evidence. Now I'll bring those pieces together in the application itself. This is the connected web client following the React → REST API → Spring Boot → PostgreSQL path.

I'll use a prepared synthetic caregiver and recipient. First, I sign in. Then I select the recipient and create a short daily note using synthetic observations. I save it, return to the recipient history and retrieve the note.

Now I'll add a correction. When I reopen the history, the original daily note is still there. The correction appears separately, with its own traceable history. We are not silently rewriting what was originally recorded.”

**Live sequence and timing:**
1. Sign in with the prepared synthetic caregiver — 0:30.
2. Select the prepared recipient — 0:30.
3. Create a short note with synthetic observations — 1:00.
4. Save and retrieve it from recipient history — 0:45.
5. Add a correction — 0:45.
6. Reopen the original and show the separate correction event — 0:45.

Avoid external AI-provider calls. Keep the session, recipient and browser ready before the presentation. If the live environment fails, be transparent and use the prepared synthetic screenshots.

---

## ACT VI — ALAA SHEHATA: CLOSE (slide 20)

### [SLIDE 20 — closing · 0:30]

**ALAA:** “Care should never get lost in the handover. Rafeek keeps daily observations clear, corrections traceable, and care teams connected through a shared record.

Thank you to our supervisor, Mina Yonan, our training partner, GlobalKnowledge, and everyone who supported the project. And thank you to my teammates — Ebrahim, Mohamed and Mahmoud — for their work across the backend, security, database, testing and caregiver experience.

Thank you. We're happy to take your questions.”

Pause, make eye contact and leave the closing slide visible.

---

## Final delivery checklist

- Target runtime is exactly **30:00**, including live demonstrations and handoffs.
- Alaa presents slides 1–5, 16, 19 and 20.
- Mahmoud Hewidy presents slides 6–8, 17 and 18.
- Ebrahim Ahmed presents slides 9, 10 and 15.
- Mohamed Hemdan presents slides 11–14.
- Explain the 700 tests as an accumulated backend JUnit regression suite; do not double-count the live logic and integration examples.
- Keep coverage provenance, Selenium pinned-revision caveat and Newman-versus-Postman distinction clear.
- Use synthetic data only. Never display real care-recipient data, passwords, tokens or provider keys.
- Do not describe deterministic safety cues as diagnosis or clinically validated medical thresholds.
- DEF-004 is a historical fixed defect. Show the PDF; do not stage the old HTTP 500."""
def main():
    notes_path = PITCH / "presenter-notes.md"
    notes = notes_path.read_text(encoding="utf-8")
    notes = re.sub(r"\*\*DEPI Software Testing Track · Capstone(?: 2026)? · .*?\*\*",
                   "**DEPI Software Testing Track · Capstone · 20 slides · 30-minute run**",
                   notes, count=1)
    notes = re.sub(r"## Run of show.*?\n---\n\n## Slide 01",
                   run_block + "\n---\n\n## Slide 01",
                   notes, count=1, flags=re.S)
    start = notes.find("## Slide 07")
    if start < 0:
        raise RuntimeError("Could not find Slide 07 in presenter-notes.md")
    notes_path.write_text(notes[:start] + notes_tail.lstrip(), encoding="utf-8")

    script_path = PITCH / "speaking-script.md"
    script = script_path.read_text(encoding="utf-8")
    start = script.find("### [SLIDE 7")
    if start < 0:
        raise RuntimeError("Could not find Slide 7 in speaking-script.md")
    prefix = script[:start]
    prefix = re.sub(r"\n## ACT II — ALAA SHEHATA: TESTING STRATEGY \(slides 7–8\)\s*$", "", prefix)
    script_path.write_text(prefix.rstrip() + "\n\n" + script_tail.lstrip(), encoding="utf-8")
    print("Updated presenter notes and speaking script for slides 1–20.")

if __name__ == "__main__":
    main()
