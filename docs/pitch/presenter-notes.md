# Rafeek — DEPI Presentation Presenter Notes

**12 slides · Planned speaking runtime: 10:30 · Software Testing Track · Capstone 2026**

Companion to rafeek-pitch-deck.pptx and rafeek-pitch-deck.html. In the HTML deck, press **N** to show the current slide's presenter notes.

## Run of show

| # | Slide | Speaker | Time | Report / live cue |
|---:|---|---|---:|---|
| 1 | Cover + team testing responsibilities | Alaa | 0:30 | None |
| 2 | System under test + architecture | Alaa | 0:40 | None |
| 3 | Risk analysis | Mohamed | 1:10 | docs/testing/README.md, §2 Risk focus |
| 4 | Test strategy | Mohamed | 1:15 | Formal case TC-KEY-006, printed PDF page 5 |
| 5 | JUnit logic live demo | Mohamed | 0:45 | Terminal pass summary; SafetySignalEvaluatorTest |
| 6 | JUnit integration live demo | Ebrahim | 0:45 | Terminal pass summary; MedicationIntakeEventRepositoryTest |
| 7 | Postman live demo | Mohamed | 1:20 | Collection Runner, then Postman README |
| 8 | Selenium MT-14 live demo | Mahmoud | 1:20 | Browser retry, then run.json |
| 9 | Defect report: 14 findings, DEF-004 | Mohamed | 1:15 | Defect CSV, then DEF-004 full report |
| 10 | Manual retest | Mohamed | 0:45 | Manual checklist (update after execution) |
| 11 | Lessons learned and limits | Alaa | 0:45 | None |
| 12 | Close + Q&A | Alaa | 0:20 | None |
| | **Total** | | **10:30** | |

The timing adds up to exactly 10 minutes 30 seconds. It excludes setup delays for the live tools and any extended audience questions.

## Presentation rules and evidence integrity

- The previous quality-results / aggregate-stats slide has been removed. Do not reintroduce aggregate test counts or JaCoCo metrics into this version.
- Report cues are deliberate handoffs: run the action first, then show the report that supports it.
- Open each file in advance at the specified location. Do not search for files during the presentation.
- Use synthetic caregivers, recipients and records only. Never show real care-recipient data, tokens or provider keys.
- DEF-004 is a historical backend defect and is fixed. Explain the report; do not manufacture or stage the old 500 failure.
- The manual checklist currently says **NOT RUN**. Leave it that way until the live test has really been performed and evidence captured.
- The Selenium JSON is a historical run on a pinned earlier application revision. The 216/216 result is not a fresh run on the current branch.
- docs/testing/postman/README.md is the collection usage and safety guide, not a machine-generated Collection Runner report. The live run result is shown in Postman itself.

## Slide 1 — Cover and team (Alaa · 0:30)

Introduce Rafeek — رفيق — as a bilingual daily-care documentation and continuity platform. Present each person's responsibility for this presentation:

- Alaa Shehata — risk-led test strategy and backend rules.
- Ebrahim Ahmed — JUnit integration and persistence.
- Mahmoud Hewidy — Selenium browser automation and RTL.
- Mohamed Hemdan — JUnit logic and API/security.

These labels define the demo responsibilities for this talk; do not imply that they are exclusive team ownership areas.

## Slide 2 — System under test (Alaa · 0:40)

Keep the distinction explicit:

React / TypeScript → REST API → Spring Boot → PostgreSQL

The Android application is separate and local-first: Kotlin / Jetpack Compose with Room. Do not draw it as another web client connected to the Spring backend. The live testing path in this talk is the connected web and backend application.

## Slide 3 — Risk analysis (Mohamed · 1:10)

**Open beforehand:** docs/testing/README.md, §2 Risk focus.

The repository has a broader risk table. This talk chooses four risks and their primary guards:

1. **Safety cue lost:** deterministic backend red-flag rules and JUnit tests.
2. **Cross-caregiver access:** JWT and ownership tests; a foreign resource should not be disclosed.
3. **Duplicate writes:** idempotency replay for identical requests and conflict response for a different payload with the same key.
4. **Silent record change:** append-only addenda/corrections and source-record immutability.

Point at the corresponding entries in §2. Avoid reading the whole table. Use the slide's four risks as the spoken focus.

## Slide 4 — Test strategy (Mohamed · 1:15)

**Open beforehand:** docs/testing/rafeek-test-cases.pdf at printed page 5 (physical PDF page 6).

Use **TC-KEY-006 — Typed correction batch on a note with never-recorded fields**. Show the four fields:

- Precondition: the note has only some observations recorded.
- Steps: POST a typed correction batch (SET / UNKNOWN / CLEAR / NOT_RECORDED) and inspect the response and effective observations.
- Expected: HTTP 201, append-only correction events, correct replay, and never-recorded values mapped to NOT_RECORDED / NOT_ASSERTED.
- Actual/evidence: historically HTTP 500 from a null-state / null-verification problem; fixed; correct 201 replay verified by the regression test.

The PDF is 62 physical pages with an internal footer numbered through 61. The target is the page whose footer reads **Page 5 of 61**. Do not flip through the document, which still contains stale aggregates and an older defect summary. The formal case is the supporting evidence requested in this talk.

## Slide 5 — JUnit logic live demo (Mohamed · 0:45)

**Test source:** backend/src/test/java/com/caregiver/ai/SafetySignalEvaluatorTest.java

**Command:**

    mvn -f backend/pom.xml -Dtest=SafetySignalEvaluatorTest test

Show one high-pain threshold boundary and the repeated-missed-medication tests. Emphasise that distinct verified dates are counted and duplicate reports on one date do not count as two days. These rules provide caregiver-review cues, not diagnoses or clinically validated thresholds. Show the passing terminal summary.

## Slide 6 — JUnit integration live demo (Ebrahim · 0:45)

**Test source:** backend/src/test/java/com/caregiver/medications/MedicationIntakeEventRepositoryTest.java

**Command:**

    mvn -f backend/pom.xml -Dtest=MedicationIntakeEventRepositoryTest test

Explain that the test boots a JPA repository slice, applies Flyway migrations to an isolated H2 database in PostgreSQL mode, saves and flushes an intake event, clears the persistence context and reloads the record by caregiver / recipient / medication scope. Show the intake state, verification state and timestamps. Show the passing terminal summary.

## Slide 7 — Postman live demo (Mohamed · 1:20)

**Live tool:** Postman desktop app, Collection Runner.

Before the presentation:

1. Start Spring Boot against a disposable development database.
2. Import docs/testing/postman/rafeek-api.postman_collection.json.
3. Set the collection variable baseUrl to the backend origin.
4. Open Collection Runner and run all eight folders in their documented order. Do not reorder: later requests reuse tokens and resource IDs.

Folders: authentication, recipients, daily notes, medications, safety signals, care plans, optional AI/BYOK, and security/authorization.

During the demo, point out an expected negative response (for example 401, 404, 409 or validation) and the caregiver-isolation case. A negative test is green when the expected response is returned; do not describe all 4xx responses as failures.

**After the actual run:** show docs/testing/postman/README.md for its folder-order and safety instructions. It is a usage guide, not a generated run report. The live pass/fail result is in Collection Runner. BYOK is designed to fail closed without a key; do not configure a paid provider key. Use synthetic accounts and data only.

## Slide 8 — Java Selenium MT-14 (Mahmoud · 1:20)

**Live scenario:** MT-14, lost-confirmation retry. It verifies that retrying after a lost save confirmation creates exactly one record.

From docs/testing/selenium on Linux/macOS:

    ./mvnw "-Dtest=NotesTest#mt14LostConfirmationAndRetry" "-Dqa.profiles=ar-320" "-Dqa.demo=true" test

On Windows use .\mvnw.cmd with the same arguments. Requirements are JDK 21, Node 20+, npm and Chrome.

**After the browser interaction:** open docs/testing/selenium/evidence/run.json. It records 27 scenarios and 216/216 executions passed, across English and Arabic and four viewport widths. This is a saved run from 2 December 2026 against pinned Task 9 app revision 30b01f08bc51c8da2ed11bbc89dba1f3a73dfbe7. It is historical evidence, not a fresh full run of the current presentation branch. Keep that caveat visible when discussing the JSON.

## Slide 9 — Defect report (Mohamed · 1:15)

Open docs/pitch/assets/defect-register.csv first. It contains fourteen documented findings, DEF-001 through DEF-014, with severity, component, summary, status and report path.

Then open docs/testing/defects/def-004-corrections-npe.md. Walk through:

- Reproduction: typed correction on a note where some observation fields were never recorded.
- Expected vs actual: expected 201 with appended correction events; historical actual 500.
- Root cause: null observation state and medication-verification columns entered the correction replay path without canonical defaults.
- Fix: map a null observation state to NOT_RECORDED and null medication verification to NOT_ASSERTED.
- Verification: NoteControllerTest typed correction / idempotent replay regression, 18/18 green.

Be precise: DEF-004 was discovered by backend testing on 19 November 2026, not by a manual exploratory session. It is fixed. This is a report walkthrough, not a staged failure.

## Slide 10 — Manual retest (Mohamed · 0:45)

**Checklist:** docs/pitch/assets/manual-test-checklist.csv.

Current status is **NOT RUN**. Do not fill in PASS ahead of time.

Using only synthetic data, execute the MT-MAN-01 steps:

1. Open a note with one observation set to Not recorded.
2. Add a typed correction to that field.
3. Save.
4. Reopen the note history.
5. Compare the original with the correction event.

Pass criteria: the correction saves; the original note remains unchanged; the correction appears as a separate traceable event.

Only after actual execution, enter the real actual result, evidence location and status in the CSV. If it fails, record the exact expected and actual behaviours and evidence, then file a new defect. Do not change DEF-004's historic fixed status.

## Slide 11 — Lessons and limits (Alaa · 0:45)

Three lessons: start with risk; test real contracts including expected negative responses; and close the defect loop from reproduction through fix and retest.

Limits to state: no load/performance, penetration or mutation testing yet; the manual retest remains NOT RUN until executed; and deterministic safety cues are not clinical validation. All demonstration data is synthetic.

## Slide 12 — Closing and Q&A (Alaa · 0:20)

Return to the deck after slide 11. Close with:

> Care should never get lost in the handover. Rafeek keeps daily observations clear, corrections traceable, and care teams connected through a shared record. Thank you — we're happy to take your questions.

Pause, invite questions, and leave the closing slide displayed.

## Before presenting

- [ ] Open the risk table at docs/testing/README.md §2.
- [ ] Open the PDF at TC-KEY-006 (printed page 5); do not browse the stale summary pages.
- [ ] Run both focused JUnit tests once so dependencies and test compilation are ready.
- [ ] Start Spring Boot on a disposable database and open Postman Collection Runner with all eight folders in order.
- [ ] Verify the pinned Selenium MT-14 demo command, JDK / Node / Chrome, and open run.json ready for the after-demo report cue.
- [ ] Open the defect CSV and DEF-004 report in advance.
- [ ] Keep the manual checklist at NOT RUN until the live execution is complete.
- [ ] Use synthetic records only; redact tokens and secrets from screenshots.
