from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
PITCH = ROOT / "docs" / "pitch"

run_block = """## Run of show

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
"""

notes_tail = r"""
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
"""

script_tail = r"""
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
"""

def main():
    notes_path = PITCH / "presenter-notes.md"
    notes = notes_path.read_text(encoding="utf-8")
    notes = re.sub(r"\*\*DEPI Software Testing Track · Capstone(?: 2026)? · .*?\*\*",
                   "**DEPI Software Testing Track · Capstone · 20 slides**",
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
