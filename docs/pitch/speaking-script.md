# Rafeek — DEPI Software Testing Presentation Script

**12 slides · Target runtime: 10:30 · Four speakers**

## Slide 1 — Cover and team (0:30)
**Speaker: Alaa Shehata**

Good morning. We are presenting Rafeek — رفيق — our bilingual daily-care documentation and continuity platform. Today we will show how we tested the behaviours that protect the record: safety cues, caregiver boundaries, safe retries and traceable corrections. Each teammate will lead the test area shown with their name.

## Slide 2 — System under test (0:40)
**Speaker: Alaa Shehata**

The web application follows this connected path: React and TypeScript send requests through the REST API to the Java Spring Boot backend, which authenticates the caregiver, applies validation and ownership rules, and stores records in PostgreSQL. The Android application is separate: Kotlin and Jetpack Compose with local-first Room storage. Our test demonstrations today focus on the connected web and backend path.

## Slide 3 — Risk analysis (1:10)
**Speaker: Mohamed Hemdan**

We began with the risks, not with a list of tools. Four failures deserve particular attention. A safety cue could be lost. One caregiver could see another caregiver’s records. A repeated request could create a duplicate. And a correction could silently change the original record.

Each risk has a corresponding guard: deterministic JUnit rules, ownership and JWT checks, idempotency contracts, and append-only correction tests.

**[SHOW: docs/testing/README.md, §2 Risk focus.]**

## Slide 4 — Test strategy (1:15)
**Speaker: Mohamed Hemdan**

We map each risk to a test level and a tool. Logic tests check deterministic rules. Integration tests check the persistence boundary. Postman exercises the real HTTP contract, including security and expected negative responses. Regression tests protect original notes and appended corrections.

Here is a formal example: TC-KEY-006. The precondition is a note where some observations were never recorded. The test posts a typed correction batch and inspects the result. The expected result is HTTP 201, appended events and correct replay without changing the source. The historical actual result was HTTP 500; the defect was fixed, and the verified result is now 201.

**[SHOW: docs/testing/rafeek-test-cases.pdf, printed page 5, TC-KEY-006 only.]**

## Slide 5 — JUnit logic live demo (0:45)
**Speaker: Mohamed Hemdan**

Now we will check the deterministic safety rules. We will run the pain-threshold boundary and the repeated missed-medication cases. Notice that missed medication is counted across distinct verified dates: two reports on one date do not become two days. These are caregiver-review cues, not diagnoses or clinically validated thresholds.

**[LEAVE THE DECK. RUN:]**

    mvn -f backend/pom.xml -Dtest=SafetySignalEvaluatorTest test

Open backend/src/test/java/com/caregiver/ai/SafetySignalEvaluatorTest.java and show the boundary and distinct-date tests.

## Slide 6 — JUnit integration live demo (0:45)
**Speaker: Ebrahim Ahmed**

This test checks the repository boundary. It saves and flushes a medication intake event, clears the persistence context, and reloads the event using caregiver, recipient and medication scope. Then we verify the intake state, verification state and timestamps. The test uses Flyway with an isolated H2 database in PostgreSQL mode.

**[LEAVE THE DECK. RUN:]**

    mvn -f backend/pom.xml -Dtest=MedicationIntakeEventRepositoryTest test

Open backend/src/test/java/com/caregiver/medications/MedicationIntakeEventRepositoryTest.java.

## Slide 7 — Postman live demo (1:20)
**Speaker: Mohamed Hemdan**

We will now exercise the real HTTP API using Postman Collection Runner. The collection is ordered because later requests reuse tokens and resource IDs. We will highlight authentication, daily notes and security. A negative test can pass when the expected 4xx response is returned. The important isolation check is that caregiver B cannot retrieve caregiver A’s resources.

**[LEAVE THE DECK. USE POSTMAN DESKTOP COLLECTION RUNNER.]**

After the run, we will show the collection guide so the audience can see the folder order and safety rules. The README is the run guide; the actual pass and fail result is in Collection Runner. We use a disposable database and synthetic caregivers only.

**[SHOW AFTER RUN: docs/testing/postman/README.md.]**

## Slide 8 — Selenium live demo (1:20)
**Speaker: Mahmoud Hewidy**

MT-14 checks what happens when a save succeeds but its confirmation is lost. The user retries, and the application must still create exactly one record. We will run the Arabic 320-pixel profile in demo mode and follow the browser interaction.

**[LEAVE THE DECK. FROM docs/testing/selenium, RUN:]**

    ./mvnw "-Dtest=NotesTest#mt14LostConfirmationAndRetry" "-Dqa.profiles=ar-320" "-Dqa.demo=true" test

On Windows, use .\mvnw.cmd with the same arguments. After the browser interaction, open docs/testing/selenium/evidence/run.json. The saved report records 216 out of 216 executions passed across 27 scenarios, English and Arabic, and four viewport widths. Important: that run was recorded on 2 December 2026 against pinned application revision 30b01f08; it is not a fresh full run of the current branch.

## Slide 9 — Defect report (1:15)
**Speaker: Mohamed Hemdan**

Our defect register contains fourteen documented findings. We will use DEF-004 as an example of a useful report. A typed correction previously returned HTTP 500 when some observation fields had never been recorded. The report captures how to reproduce it, the expected and actual result, the null-state root cause, the fix and regression verification. The code now maps those null states to the canonical not-recorded values.

This was found by backend testing. It is fixed; we are not going to stage the old failure as a manual demonstration.

**[SHOW: docs/pitch/assets/defect-register.csv, then docs/testing/defects/def-004-corrections-npe.md.]**

## Slide 10 — Manual retest (0:45)
**Speaker: Mohamed Hemdan**

Now we will manually retest the fixed behaviour using synthetic data. We open a note with a Not recorded observation, add a typed correction, save it and reopen the history. The pass criteria are that the correction saves, the original remains unchanged, and the correction appears as a separate traceable event.

The checklist currently says NOT RUN. We will record the actual outcome and evidence after executing the steps. We will not mark it as passed before we see the result.

**[LEAVE THE DECK. EXECUTE THE RETEST, THEN UPDATE: docs/pitch/assets/manual-test-checklist.csv.]**

## Slide 11 — Lessons and limits (0:45)
**Speaker: Alaa Shehata**

Three lessons stand out. Start with the risks that matter. Test the real contracts, including expected negative responses. And close the loop: a defect report should connect reproduction, evidence, root cause, fix and retest.

There are also limits. We have not performed load, penetration or mutation testing. The manual retest is not complete until it is executed. And deterministic safety cues are not clinical validation. Our demonstrations use synthetic data.

## Slide 12 — Closing and Q&A (0:20)
**Speaker: Alaa Shehata**

Care should never get lost in the handover. Rafeek keeps daily observations clear, corrections traceable, and care teams connected through a shared record. Thank you — we are happy to take your questions.

---

## Timing check

| Slide | Duration |
|---:|---:|
| 1 | 0:30 |
| 2 | 0:40 |
| 3 | 1:10 |
| 4 | 1:15 |
| 5 | 0:45 |
| 6 | 0:45 |
| 7 | 1:20 |
| 8 | 1:20 |
| 9 | 1:15 |
| 10 | 0:45 |
| 11 | 0:45 |
| 12 | 0:20 |
| **Total** | **10:30** |
