# Rafeek DEPI presentation — maintainer handoff

**Current presentation:** 12 slides · 16:9 · 10:30 planned runtime
**Repository:** alaa157/caregiver-daily-notes
**Working directory:** /workspace/caregiver-daily-notes

## Current deliverables

| File | Purpose |
|---|---|
| docs/pitch/rafeek-pitch-deck.pptx | Editable 12-slide PowerPoint |
| docs/pitch/rafeek-pitch-deck.pdf | Full-size PDF export, 12 pages |
| docs/pitch/rafeek-pitch-deck-compressed.pdf | Compressed PDF export, 12 pages |
| docs/pitch/rafeek-pitch-deck.html | Browser presentation with keyboard navigation and presenter-notes overlay |
| docs/pitch/speaking-script.md | Four-speaker spoken script for the 12 slides |
| docs/pitch/presenter-notes.md | 10:30 run of show, detailed report cues, demo prep and evidence caveats |
| docs/pitch/build_compact_deck.py | Source builder for the PowerPoint |
| docs/pitch/build_compact_html.py | Source builder for the HTML presentation |

## Story and run of show

| # | Slide | Speaker | Time | Report cue |
|---:|---|---|---:|---|
| 1 | Cover + team testing roles | Alaa | 0:30 | None |
| 2 | System under test + architecture | Alaa | 0:40 | None |
| 3 | Risk analysis | Mohamed | 1:10 | docs/testing/README.md §2 |
| 4 | Test strategy | Mohamed | 1:15 | Formal case TC-KEY-006, printed PDF page 5 |
| 5 | JUnit logic live demo | Mohamed | 0:45 | Terminal |
| 6 | JUnit integration live demo | Ebrahim | 0:45 | Terminal |
| 7 | Postman Collection Runner | Mohamed | 1:20 | Live Runner, then Postman README |
| 8 | Java Selenium MT-14 | Mahmoud | 1:20 | Live browser, then run.json |
| 9 | Defect report / DEF-004 | Mohamed | 1:15 | Defect CSV, then DEF-004 report |
| 10 | Manual retest | Mohamed | 0:45 | Manual checklist (update after execution) |
| 11 | Lessons and limits | Alaa | 0:45 | None |
| 12 | Close + Q&A | Alaa | 0:20 | None |
| | **Total** | | **10:30** | |

## Evidence integrity

- The former aggregate quality-results slide has been removed. This version intentionally omits aggregate test counts and JaCoCo metrics.
- The formal case is TC-KEY-006, typed correction on a note with never-recorded fields. In docs/testing/rafeek-test-cases.pdf, use the page whose printed footer says **Page 5 of 61** (physical PDF page 6). The PDF still has stale aggregate / defect-summary pages elsewhere; do not present them.
- docs/testing/postman/README.md documents collection order and safety. It is not an automatically generated Collection Runner report. Show actual pass/fail in Postman, then use the README as the guide.
- docs/testing/selenium/evidence/run.json records 216/216 passing executions on 2 December 2026 against pinned application revision 30b01f08bc51c8da2ed11bbc89dba1f3a73dfbe7. It is historical evidence, not a fresh full run of the current branch.
- The current manual checklist is **NOT RUN**. Never mark it PASS until the actual manual retest has been performed and evidence saved.
- DEF-004 was discovered by backend testing and is fixed. Explain the original failure and fix; do not fake a failure during the manual demo.
- Use synthetic data only. Do not include real care-recipient details, access tokens or provider keys.

## Live test commands

### JUnit logic

    mvn -f backend/pom.xml -Dtest=SafetySignalEvaluatorTest test

Source: backend/src/test/java/com/caregiver/ai/SafetySignalEvaluatorTest.java.

### JUnit integration

    mvn -f backend/pom.xml -Dtest=MedicationIntakeEventRepositoryTest test

Source: backend/src/test/java/com/caregiver/medications/MedicationIntakeEventRepositoryTest.java. The test uses Flyway and an isolated H2 database in PostgreSQL mode.

### Postman

Import docs/testing/postman/rafeek-api.postman_collection.json, set baseUrl, and run all eight folders in order in Postman desktop Collection Runner. Use a disposable database and synthetic accounts. Do not configure a paid BYOK key.

### Java Selenium MT-14

From docs/testing/selenium:

    ./mvnw "-Dtest=NotesTest#mt14LostConfirmationAndRetry" "-Dqa.profiles=ar-320" "-Dqa.demo=true" test

Windows: use .\mvnw.cmd with the same arguments. Requirements: JDK 21, Node 20+, npm and Chrome.

### Manual retest

After actual execution, update docs/pitch/assets/manual-test-checklist.csv with actual result, evidence, environment/build and status. The target behaviour is: the correction saves, the original remains unchanged, and the correction is separately traceable.

## Build and validation

From the repository root:

    python3 docs/pitch/build_compact_deck.py
    python3 docs/pitch/build_compact_html.py

Then export the PowerPoint to PDF, regenerate the compressed PDF, and inspect rendered slides. The old build_opening.py, build_chapter.py, update_opening_html.py, update_chapter_html.py and update_chapter_docs.py belong to the previous 20-slide workflow; **do not run them for this compact version**, because they can restore superseded content.
