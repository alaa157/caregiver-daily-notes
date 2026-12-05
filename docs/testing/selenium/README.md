# Caregiver Daily Notes · Java Selenium tests

This Maven project runs Java 21 / Selenium 4.54 / JUnit 5 browser tests against the DEPI Task 9 application. The historical suite runs its own pinned application and disposable H2 database; current-app live tests are separate classes that connect to the running preview URL.

## Current connected web application — live signup

Use Java Selenium case **TC-AUTH-003** for a real successful signup against the currently running Rafeek frontend/backend.

| Test | Purpose |
| --- | --- |
| TC-AUTH-001 | Python smoke check for sign-in required-field validation |
| TC-AUTH-002 | Python smoke check for signup validation |
| **TC-AUTH-003** | **Java Selenium successful caregiver signup (presentation test)** |

TC-AUTH-003 opens the actual Rafeek landing page, selects **Create account**, enters a new synthetic email and valid password, submits the form, asserts that the registration endpoint returns **HTTP 201 Created**, confirms the browser session is stored, and verifies arrival in the authenticated Caregiver workspace. The passphrase is generated for each run and is not printed or committed. The synthetic account is stored in the preview backend's in-memory H2 database and is removed when that preview backend restarts.

### Run the Java test

Use JDK 21, Chrome/ChromeDriver, and the Maven wrapper. Ensure the current app is reachable at `http://127.0.0.1:4174`, then run:

```bash
cd docs/testing/selenium
./mvnw -Dtest=SignupSuccessLiveTest \
  -Dqa.baseUrl=http://127.0.0.1:4174 \
  -Dqa.demo=true \
  -Dqa.demoPauseMs=1800 \
  test
```

The verified command-to-browser recording, authenticated-workspace screenshot and JUnit report are stored under the repository's artifacts folder. For the presentation terminal + browser recording, use:

```bash
./Run-Signup-Success-Demo.sh
```

Set `QA_BASE_URL` when using a different preview URL. `QA_CHROME_BINARY` and `QA_CHROMEDRIVER` can point to explicit browser and driver executables.

## Java suite — historical pinned Task 9 application

The Maven project also runs 27 JUnit 5 browser scenarios against the pinned Task 9 application revision. Selenium drives Chrome in English and Arabic at four viewport widths (1280, 768, 390 and 320 CSS pixels). [Task 9 application revision](https://github.com/alaa157/caregiver-daily-notes/commit/30b01f08bc51c8da2ed11bbc89dba1f3a73dfbe7) · [Task 9 PR](https://github.com/alaa157/caregiver-daily-notes/pull/62)

Install a Java 21 **JDK**, Node.js 20 or later with npm, and Chrome. In a terminal, `java -version`, `javac -version` and `npm --version` should work. Open the folder containing this suite's `pom.xml`.

### Run on Windows

Double-click **Run-Selenium.cmd**, or run it from PowerShell:

```powershell
.\Run-Selenium.cmd
```

To run just the Arabic 320-pixel safe-retry case:

```powershell
.\mvnw.cmd "-Dtest=NotesTest#mt14LostConfirmationAndRetry" "-Dqa.profiles=ar-320" test
```

### Run on Linux or macOS

```sh
./mvnw test
```

The historical suite prepares its own local Spring Boot application, disposable H2 database and deterministic AI provider. Each scenario uses an isolated browser origin. Its services and browsers shut down at the end.

## Historical results

The Java run on 2 December 2026 passed all 216 executions on the pinned Task 9 revision. [Recorded Java run](evidence/run.json)

Maven creates a new folder under `target/selenium-runs/` for each run. The `junit/` subfolder holds Surefire reports with individual assertions and failures. After a successful run, `executions.csv` records each case, language, width and duration, and `run.json` records totals and runtime versions.

## Coverage

| Test class | Cases | What the browser verifies |
| --- | --- | --- |
| [AccessTest](src/test/java/qa/AccessTest.java) | MT-01–09 | Protected routes, login, session expiry, recipient changes and separation between caregivers |
| [NotesTest](src/test/java/qa/NotesTest.java) | MT-10–18 | Note fields, bilingual text, corrections, safe retries, duplicate prevention and paginated history |
| [PlansTest](src/test/java/qa/PlansTest.java) | MT-19–24 | Summary evidence, provider failure, disclaimers, plan decisions, medication fields and version history |
| [WorkflowTest](src/test/java/qa/WorkflowTest.java) | MT-25–27 | Language switching with a draft, keyboard focus and the complete caregiver journey |

## Present historical MT-14 live

MT-14 checks that retrying a note after losing its save confirmation creates exactly one record. It belongs to the pinned historical Task 9 app revision and is separate from the current-app live signup test. To present it, run the following in PowerShell with regular Chrome. Click **التالي** in the browser to advance through the Arabic walkthrough.

```powershell
.\mvnw.cmd "-Dtest=NotesTest#mt14LostConfirmationAndRetry" "-Dqa.profiles=ar-320" "-Dqa.demo=true" test
```
