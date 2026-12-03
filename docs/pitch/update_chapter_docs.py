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
| 06 | Technology stack | Alaa Shehata | 1:00 |
| 07 | Application architecture | Alaa Shehata | 1:00 |
| 08 | Testing strategy | Alaa Shehata | 1:15 |
| 09 | Daily-note guarantees | Ebrahim Ahmed | 1:30 |
| 10 | Safe-save workflow | Ebrahim Ahmed | 2:30 |
| 11 | Database overview | Mohamed Hemdan | 0:45 |
| 12 | PostgreSQL ERD | Mohamed Hemdan | 1:15 |
| 13 | Quality results & TDD approach | Alaa Shehata | 1:30 |
| 14 | JUnit logic live demo | Mohamed Hemdan | 1:45 |
| 15 | JUnit database integration live demo | Ebrahim Ahmed | 1:45 |
| 16 | API live demo — Postman desktop | Alaa Shehata | 2:15 |
| 17 | Selenium live demo | Mahmoud Hewidy | 2:00 |
| 18 | Defect register & formal PDF report | Mahmoud Hewidy | 2:00 |
| 19 | Connected web application demo | Alaa Shehata | 4:15 |
| 20 | Closing | Alaa Shehata | 0:30 |
|  | **Total planned presentation time** |  | **30:00** |

The 30-minute allocation includes speaker handoffs and live tool interaction. Keep audience Q&A after the timed presentation unless the event organiser has included it in the same slot.

**Speaker allocation:** Alaa 16:30 · Ebrahim 5:45 · Mohamed 3:45 · Mahmoud 4:00.

**Narrative order:** Alaa opens, explains the architecture and testing strategy; Ebrahim explains the user-facing guarantees around daily notes and safe retries; Mohamed explains the database and ERD; Alaa frames the quality evidence and test-first approach; the team demonstrates logic tests, database integration, API testing, browser testing and defect reporting; Alaa finishes with the live web workflow and close.

---
"""

notes_tail = r"""## Slide 07 — Application architecture

**Speaker:** Alaa Shehata · **Time:** 1:00

Explain the connected React / TypeScript → REST API → Java 21 / Spring Boot → PostgreSQL path, including authentication, validation, ownership, business rules and persistence. Explicitly distinguish the standalone Kotlin / Jetpack Compose / Room Android app.

## Slide 08 — Testing strategy

**Speaker:** Alaa Shehata · **Time:** 1:15

Present risk-led testing: cross-caregiver access, duplicate writes, original-note integrity, persistence, deterministic signals and bilingual/responsive browser workflows. Map them to JUnit logic, JUnit integration, Postman API and Selenium browser testing. Hand over to Ebrahim.

## Slide 09 — Daily-note guarantees

**Speaker:** Ebrahim Ahmed · **Time:** 1:30

Explain the three outcomes caregivers can rely on: the note belongs to the correct caregiver and recipient, retrying after a lost confirmation does not create a duplicate, and a correction appears separately while the original remains visible. Keep the explanation at product-behaviour level; do not open or explain source code.

## Slide 10 — Safe-save workflow

**Speaker:** Ebrahim Ahmed · **Time:** 2:30

Walk through the lost-confirmation scenario: a caregiver submits a daily note, the connection drops before confirmation, the caregiver retries, and the same saved record is returned without creating a duplicate. A later correction appears separately while the original remains intact. Explain the user-visible guarantee, not implementation details.

## Slide 11 — Database overview

**Speaker:** Mohamed Hemdan · **Time:** 0:45

Explain PostgreSQL, JPA/Hibernate, Flyway, foreign keys, uniqueness and transactions. The full schema contains twelve tables. Frame the explanation around ownership and data integrity.

## Slide 12 — PostgreSQL ERD

**Speaker:** Mohamed Hemdan · **Time:** 1:15

Use docs/pitch/assets/backend-postgresql-erd.png. Explain caregiver → recipient → notes, care-plan versions, medication records and intake events. Corrections are append-only batches/events. The diagram shows nine core tables; audit_events, safety_acknowledgements and recipient_create_requests are omitted.

## Slide 13 — Quality results and TDD

**Speaker:** Alaa Shehata · **Time:** 1:30

Report 700/700 backend JUnit tests passed with zero failures/errors. Explain JaCoCo values: 93.2% line, 92.5% instruction, 76.5% branch, 93.8% method and 99.5% class coverage. Postman CI: 95 requests, 95 scripts, 129 assertions and zero failures. Selenium 216 is a historical result from pinned revision 30b01f08…, not current-branch evidence.

Connect the 700 backend tests to the test-first mindset introduced in the DEPI initiative classes. Explain the cycle as expected behaviour → test → implementation/change → regression run. Be precise: 700 is the accumulated backend regression suite, and the live JUnit examples are included in it. Do not claim every historical test was written before implementation.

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

Use Postman desktop Collection Runner, not Newman, for the live demonstration. Import docs/testing/postman/rafeek-api.postman_collection.json, set baseUrl to the backend origin, do not add /api, and run the eight folders in order. Use a disposable database and synthetic accounts. Explain expected 401/404/409/422 responses and caregiver isolation. The 3 December CI run passed 95 requests, 95 scripts and 129 assertions; do not confuse CI with the live result.

## Slide 17 — Selenium browser demo

**Speaker:** Mahmoud Hewidy · **Time:** 2:00

The suite contains 27 scenarios across English/Arabic and four viewport widths (1280, 768, 390, 320). Run the documented MT-14 retry scenario in demo mode. The recorded 216 executions were against pinned earlier revision 30b01f08…, not the current branch.

## Slide 18 — Defect register and formal PDF

**Speaker:** Mahmoud Hewidy · **Time:** 2:00

Open docs/testing/rafeek-defects-report.pdf. It contains fourteen findings: twelve fixed and verified, two closed with limitations recorded. Show DEF-004 as a historical HTTP 500 on a typed correction when an observation was Not recorded. The fix canonicalised null states and was verified by 18/18 focused controller tests and the 700/700 backend suite. Explain the report structure. Do not stage the old failure or claim the manual checklist has been run.

## Slide 19 — Connected web application demo

**Speaker:** Alaa Shehata · **Time:** 4:15

Use the connected web app and synthetic records only. Sign in, select the prepared recipient, create a short note, save and retrieve it from history, add a correction, then show that the original remains intact while the correction appears separately and traceably. Avoid external AI-provider calls. Keep a prepared fallback screenshot set and be transparent if the live demo fails.

## Slide 20 — Closing

**Speaker:** Alaa Shehata · **Time:** 0:30

Deliver the closing line, thank the supervisor, training partner and teammates, then invite questions.

## Rehearsal checklist

- Rehearse to 30:00, including live tool interaction and handoffs; reserve Q&A separately unless scheduled otherwise.
- Prepare the JUnit run configurations, Postman desktop, Selenium environment, defects PDF and web session before presenting. Show test results only; do not open or explain source code.
- Use synthetic data only; never expose credentials, tokens or provider keys.
- Do not count logic/integration demos on top of the 700 backend JUnit total.
- Do not describe coverage as correctness or deterministic cues as clinical validation.
- Keep the Selenium pinned-revision caveat and the difference between Newman CI and Postman desktop clear.
"""

script_tail = r"""## ACT II — ALAA SHEHATA: TESTING STRATEGY (slides 7–8)

### [SLIDE 7 — application architecture · 1:00]

**ALAA:** “Before we look at the test evidence, let's understand where each part of Rafeek sits. The connected web application follows one path: the React and TypeScript client sends a request to the REST API; the Java 21 and Spring Boot backend authenticates the caregiver, validates the request, applies ownership and business rules, and reads or writes PostgreSQL.

The Android application is a separate, local-first Kotlin and Jetpack Compose application using Room. It is not another online client connected to this Spring backend. For the web workflow and the backend tests we demonstrate today, follow the React → REST → Spring Boot → PostgreSQL path.”

### [SLIDE 8 — testing strategy · 1:15]

**ALAA:** “We approached testing by asking what must never go wrong. A caregiver must not see another caregiver's records. A retry must not create a duplicate. A correction must not silently replace the original note. A repository change must not break persistence. And a browser workflow must remain usable in both English and Arabic, including smaller screens.

That gave us four complementary layers. JUnit tests the business rules and backend persistence. Postman tests the real HTTP contract, including authentication, validation and ownership. Selenium tests the experience through the browser. We did not choose tools first and then search for something to test; we started from the risks and chose the layer that could prove each guarantee.

I'll hand over to Ebrahim, who will explain the guarantees a caregiver should be able to trust when saving and correcting a daily note.”

---

## ACT III — EBRAHIM AHMED: DAILY-NOTE EXPERIENCE (slides 9–10)

### [SLIDE 9 — daily-note guarantees · 1:30]

**EBRAHIM:** “Thank you, Alaa. My part focused on the daily-note experience and keeping its history reliable. From a caregiver's point of view, there are three guarantees that matter.

First, the note must belong to the correct caregiver and recipient. Second, if the confirmation is lost and the caregiver retries, the same save must not create a duplicate. Third, when a correction is needed, it should appear separately while the original note remains available.

These are the outcomes the user can see and trust. They are also important behaviours we deliberately test.”

### [SLIDE 10 — safe-save workflow · 2:30]

**EBRAHIM:** “Imagine a caregiver has finished writing a daily observation and presses Save. Before the confirmation appears, the connection drops. The caregiver cannot tell whether the note was saved, so they try again.

The expected outcome is simple: if the first save already succeeded, the retry should return that same record. It should not create a second copy. The caregiver sees one note in the history, not two.

Later, if the caregiver needs to add a correction, the correction appears as a separate entry. The original stays intact, so anyone reviewing the history can distinguish what was first recorded from what was added afterward.

So the promise is: the right note belongs to the right person, a retry does not duplicate it, and the history stays clear. We verify these behaviours through our testing layers. I'll hand over to Mohamed to show how the database keeps the related records organised.”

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

**MOHAMED — LEAVE THE SLIDES AND RUN THE PREPARED TEST SCENARIO. DO NOT OPEN SOURCE FILES.**

Private presenter run command (keep off the projected screen):

mvn -f backend/pom.xml -Dtest=SafetySignalEvaluatorTest test

**MOHAMED:** “I'll show a focused test of the configured safety rules. We will look at the result, then explain the situations it covers.

For the pain threshold, the test checks one value below the configured limit, the value at the limit, and one above it: 6, 7 and 8 when the limit is 7. The expected signal should appear at the limit and above it, not below it.

Another case checks repeated missed-medication reports. Two reports on the same date count as one date; separate dates are what matter. We also distinguish explicit values from information that is missing.

This demonstrates boundary analysis and input categories. These are configured rules to support caregiver review, not a diagnosis and not clinically validated thresholds.”

**[SHOW THE PASSING TEST SUMMARY ONLY, THEN RETURN TO THE SLIDES.]**

### [SLIDE 15 — JUnit database integration live demo · 1:45]

**EBRAHIM — LEAVE THE SLIDES AND RUN THE PREPARED TEST SCENARIO. DO NOT OPEN SOURCE FILES.**

Private presenter run command (keep off the projected screen):

mvn -f backend/pom.xml -Dtest=MedicationIntakeEventRepositoryTest test

**EBRAHIM:** “This example checks that a medication event keeps the right information after it is saved and retrieved.

We verify that the event still points to the correct caregiver, recipient and medication. We also check that the intake status, verification status and recorded time are preserved. The important result is that the information we saved is the information we can retrieve later.

This is database integration testing: we are checking the real save-and-retrieve outcome using an isolated test database, not production data. We do not need to inspect the implementation to explain what the result proves.”

**[SHOW THE PASSING TEST SUMMARY ONLY, THEN RETURN TO THE SLIDES.]**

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
- Ebrahim presents the daily-note guarantees and safe-save scenario, then returns for the database integration result.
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
- DEF-004 is a historical fixed defect. Show the PDF; do not stage the old HTTP 500."""

def main():
    notes_path = PITCH / "presenter-notes.md"
    notes = notes_path.read_text(encoding="utf-8")
    notes = re.sub(r"\*\*DEPI Software Testing Track · Capstone(?: 2026)? · .*?\*\*",
                   "**DEPI Software Testing Track · Capstone · 20 slides · 30-minute run**",
                   notes, count=1)
    notes = re.sub(r"## Run of show\n.*?\n---\n\n## Slide 01",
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
    script_path.write_text(script[:start] + script_tail.lstrip(), encoding="utf-8")
    print("Updated presenter notes and speaking script for slides 1–20.")

if __name__ == "__main__":
    main()
