# Caregiver Daily Notes · Java Selenium tests

This Maven project runs 27 JUnit 5 browser scenarios against the DEPI Task 9 application. Selenium drives Chrome in English and Arabic at four viewport widths (1280, 768, 390 and 320 CSS pixels). All profiles use a height of 840 pixels. The application revision is pinned so the tests and their recorded results can be reproduced. [Task 9 application revision](https://github.com/alaa157/caregiver-daily-notes/commit/30b01f08bc51c8da2ed11bbc89dba1f3a73dfbe7) · [Task 9 PR](https://github.com/alaa157/caregiver-daily-notes/pull/62)

## Current connected web application

For short Selenium checks against the current web app, use the separate Python smoke tests in [python-smoke](python-smoke/README.md):

| Test | Purpose |
| --- | --- |
| TC-AUTH-001 | Sign-in required-field validation |
| TC-AUTH-002 | Signup required fields, minimum password length and confirmation matching |

These current-app checks use `http://127.0.0.1:4174` by default. They verify client-side validation and do not create a caregiver account.

Run either case from the repository root after starting the web app and activating the Python venv:

```bash
python docs/testing/selenium/python-smoke/tc_auth_001_signin_validation.py
python docs/testing/selenium/python-smoke/tc_auth_002_signup_validation.py
```

## Run the historical Java suite on Windows

Install a Java 21 **JDK**, Node.js 20 or later with npm, and Chrome. In a terminal, `java -version`, `javac -version` and `npm --version` should work. Open the folder containing this suite's `pom.xml`. In the Caregiver Daily Notes repository, the folder is `docs/testing/selenium`.

Double-click **Run-Selenium.cmd**, or run it from PowerShell.

```powershell
.\Run-Selenium.cmd
```

To run just the Arabic 320-pixel safe-retry case, use the Maven wrapper in that same folder.

```powershell
.\mvnw.cmd "-Dtest=NotesTest#mt14LostConfirmationAndRetry" "-Dqa.profiles=ar-320" test
```

## Run on Linux or macOS

With JDK 21, Node.js 20 or later, npm, Chrome and unzip available, run the wrapper from the folder containing `pom.xml`.

```sh
./mvnw test
```

The first run downloads Maven, the pinned application and build dependencies. The build caches the application under `.qa-cache/`. Each test run starts Spring Boot with a disposable H2 database and a Java HTTP server that supplies deterministic AI responses. Each scenario gets an isolated browser origin. The local application, test provider and browsers shut down at the end of the run.

To supply an installed browser and a matching ChromeDriver explicitly, set `QA_CHROME_BINARY` and `QA_CHROMEDRIVER` to their executable paths. An existing Maven installation can also run the suite with `mvn test`.

## Coverage

| Test class | Cases | What the browser verifies |
| --- | --- | --- |
| [AccessTest](src/test/java/qa/AccessTest.java) | MT-01–09 | Protected routes, login, session expiry, recipient changes and separation between caregivers |
| [NotesTest](src/test/java/qa/NotesTest.java) | MT-10–18 | Note fields, bilingual text, corrections, safe retries, duplicate prevention and paginated history |
| [PlansTest](src/test/java/qa/PlansTest.java) | MT-19–24 | Summary evidence, provider failure, disclaimers, plan decisions, medication fields and version history |
| [WorkflowTest](src/test/java/qa/WorkflowTest.java) | MT-25–27 | Language switching with a draft, keyboard focus and the complete caregiver journey |

## Historical results

The Java run on 2 December 2026 passed all 216 executions on the pinned Task 9 revision. [Recorded Java run](evidence/run.json)

Maven creates a new folder under `target/selenium-runs/` for each run. The `junit/` subfolder holds Surefire reports with individual assertions and failures. After a successful run, `executions.csv` records each case, language, width and duration, and `run.json` records totals and the runtime versions. [Java report exporter](src/test/java/qa/RunReport.java)

## Present historical MT-14 live

MT-14 checks that retrying a note after losing its save confirmation creates exactly one record. It belongs to the pinned historical Task 9 app revision and is separate from current-app TC-AUTH-001 and TC-AUTH-002. To present it, run the following in PowerShell with regular Chrome. Click **التالي** in the browser to advance through the Arabic walkthrough.

```powershell
.\mvnw.cmd "-Dtest=NotesTest#mt14LostConfirmationAndRetry" "-Dqa.profiles=ar-320" "-Dqa.demo=true" test
```
