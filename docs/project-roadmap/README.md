# Rafeek — System Architecture & Project Timeline

A standalone **16:9 project visual** for the DEPI Software Testing capstone. It is separate from the 20-slide pitch deck.

## Deliverables

- `rafeek-system-roadmap.html` — self-contained browser page with the visual and a Print / Save PDF action.
- `rafeek-system-roadmap.svg` — editable vector master.
- `rafeek-system-roadmap.png` — 4K export (3840 × 2160).
- `rafeek-system-roadmap.pdf` — one-page landscape PDF.
- `rafeek-system-roadmap.pptx` — one-slide 16:9 PowerPoint.
- `build_roadmap.py` — reproducible builder.
- `assets/rafeek-logo.png` and `assets/depi-logo.png` — official marks used in the design.

## Layout

The visual now has four content sections: a short care workflow, the web and Android architecture paths, a compact four-column technology stack, and a four-stage project timeline. The previous extra panels and dense badge grid have been removed.

## Architecture

The web path is Caregiver → React / TypeScript → Java / Spring Boot REST API → PostgreSQL.

The Android app is shown separately as a Kotlin / Jetpack Compose application with Room and on-device account data. It is a local-first client. The image does not describe it as another web-backend client.

The small optional BYOK note is the only AI reference. Provider and model details are intentionally left out. Safety cues support caregiver review; they are not diagnoses.

## Technology stack

- **Backend:** Java 21, Spring Boot 3.3.4, Spring Security, JWT / JJWT, Spring Data JPA, Hibernate, Flyway, Maven.
- **Web:** React 18.3, TypeScript 5.6, Vite 5.4, React Router 6, English / Arabic interface, RTL and mixed-direction text.
- **Android:** Kotlin 2.0.21, Jetpack Compose, Room, DataStore, Retrofit, kotlinx.serialization, Gradle and Android SDK.
- **Data and testing:** PostgreSQL, Supabase, Docker, JUnit 5, Spring Boot Test, JaCoCo, Postman, Selenium and Compose UI tests.

## Timeline — derived from Git commit history

The timeline groups representative implementation commits into four project phases:

| Dates | Phase | Evidence from the repository |
|---|---|---|
| **6–18 October 2026** | Core foundation | Architecture and ownership boundaries (`da523b8b`); Android module scaffold (`c97c336a`); React / TypeScript foundation (`2ad9b793`); caregiver authentication and recipient management (`2cfddbb4`, `64d7d96c`); daily notes and append-only corrections (`9df93089`). |
| **23–27 October 2026** | Care workflows | Notes history and filtering (`904640f4`); summaries and protected care-plan workflows (`a2a7d5a4`). |
| **17–19 November 2026** | Android and Rafeek identity | Android feature polish and standalone app import (`2a476822`, 18 Nov); Rafeek rebrand (`e3c286c4`, 19 Nov). |
| **2–3 December 2026** | Test evidence | Regression suite (`e9500a15`, 2 Dec); defect report and expanded Postman collection (`506c4942`, 3 Dec); JaCoCo coverage report (`8c5210d4`, 3 Dec). |

These are project phases, not claims that all development occurred only on those exact dates.

## Logos

The Rafeek and DEPI marks match the official marks on the cover of `docs/testing/rafeek-test-cases.pdf`. The original transparent project assets are reused.

## Rebuild

From the repository root, with `cairosvg` and `python-pptx` installed:

```bash
python3 docs/project-roadmap/build_roadmap.py
```

The HTML bundles the vector visual and both logos, so it opens without external assets. The SVG is the editable source.
