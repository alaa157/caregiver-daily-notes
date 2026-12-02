# Selenium regression tests for DEPI Task 9

This suite covers 27 Caregiver Daily Notes browser scenarios, MT-01 through MT-27. Each case runs in English and Arabic at widths of 1280, 768, 390 and 320 CSS pixels. The viewport height is 840 pixels. The launcher downloads the Task 9 application revision used for the recorded run. [Application revision](https://github.com/alaa157/caregiver-daily-notes/commit/30b01f08bc51c8da2ed11bbc89dba1f3a73dfbe7) · [Task 9 pull request](https://github.com/alaa157/caregiver-daily-notes/pull/62)

## Run the suite

Start from `docs/testing/selenium/` with Python 3.12 or later. On Windows, double-click `Run-Selenium.cmd` or run `py run.py`. On macOS and Linux, run `python3 run.py`. The first run needs internet access for the pinned source, build tools and dependencies. The launcher starts the web frontend and Spring Boot backend against a disposable H2 database with synthetic accounts and a local AI provider.

To run only the Arabic 320-pixel retry scenario on Windows, use the following command. On macOS or Linux, use `python3` in place of `py`.

```sh
py run.py --profiles ar-320 --workers 1 -k mt14
```

The full suite uses two browser workers by default. Each run saves JUnit XML, an execution CSV and a JSON summary in a new directory under `runs/`. To use an existing checkout of the pinned Task 9 revision, pass `--repo PATH` to the launcher.

## Recorded result

On 30 November 2026, all 216 executions passed on the pinned Task 9 revision using Chrome Headless Shell on Linux. The summary records the revision, language and viewport combinations, outcome counts, and tool versions. [Recorded run summary](evidence/run.json)

## Coverage

| Test module | Cases | Workflows |
| --- | --- | --- |
| [Access](tests/test_access.py) | MT-01–09 | Sign-in, session handling, recipient lifecycle and account isolation |
| [Daily notes and history](tests/test_notes.py) | MT-10–18 | Bilingual notes, corrections, safe retries, duplicate prevention, filters and pagination |
| [Summaries and plans](tests/test_summaries_plans.py) | MT-19–24 | Evidence, provider failure, disclaimers, plan decisions, medication fields and version history |
| [Caregiver workflows](tests/test_workflows.py) | MT-25–27 | Language switching, keyboard focus and the full caregiver journey |

## Interactive Arabic demo

MT-14 simulates a lost confirmation after the server saves a note. The caregiver retries, and the test verifies that the history contains exactly one note. After the first launcher run, use `py Demo-MT14.py` on Windows or `python3 Demo-MT14.py` on macOS or Linux. The script opens a local page that lets you advance through the scenario. [Demo script](Demo-MT14.py)
