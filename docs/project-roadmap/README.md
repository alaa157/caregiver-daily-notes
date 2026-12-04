# Rafeek — System Architecture & Project Roadmap

A standalone **16:9 project visual** for the DEPI Software Testing capstone. It is separate from the 20-slide pitch deck.

## Files

- `rafeek-system-roadmap.html` — self-contained page with the complete vector visual embedded; open it in a browser and use **Print / Save PDF** for a landscape export.
- `rafeek-system-roadmap.svg` — editable vector master.
- `rafeek-system-roadmap.png` — 4K image export (3840 × 2160).
- `rafeek-system-roadmap.pdf` — one-page landscape PDF.
- `rafeek-system-roadmap.pptx` — one-slide, 16:9 PowerPoint export.
- `build_roadmap.py` — reproducible builder.
- `assets/rafeek-logo.png` and `assets/depi-logo.png` — official project and DEPI marks used in the visual.

## Visual structure

The page is organized on a fixed 1920 × 1080 grid with consistent card widths, shared gutters, aligned section headings, and controlled chip wrapping:

1. Five-step caregiver workflow: capture, validate, preserve, understand, review.
2. System architecture: connected React web path through the REST API, Spring Boot services and PostgreSQL; separate local-first Android path using Kotlin, Compose and Room.
3. Four technology panels with the implemented backend, web, Android, data and verification toolsets.
4. Engineering principles, dated delivery milestones and project outcomes.

## Technology coverage

- **Backend & domain:** Java 21, Spring Boot 3.3.4, Spring Security, JWT / JJWT, Spring Data JPA, Hibernate, Flyway, Maven, REST / JSON.
- **Web experience:** React 18.3, TypeScript 5.6, Vite 5.4, React Router 6, Vitest 2.1, Testing Library, axe-core, English / Arabic, RTL and bidirectional text.
- **Android native:** Kotlin 2.0.21, Jetpack Compose, Room, DataStore, Retrofit, kotlinx.serialization, Gradle, AGP 8.7.3 and Android Keystore.
- **Data & verification:** PostgreSQL, Supabase, Docker, JUnit 5, Spring Boot Test, JaCoCo, Postman, Selenium and Compose UI tests.

The visual keeps AI to one small **optional BYOK** note; it does not expand into provider architecture or model details.

## Architecture accuracy

The web application uses the Spring Boot REST API and PostgreSQL. The Android application is a standalone, local-first build: accounts, notes and plans are stored in per-account Room databases on the device. It is not represented as another client of the web API.

Notes are append-only. Corrections remain traceable events. Caregiver identity and recipient ownership are enforced by the backend, and idempotency keys protect retryable writes. Safety cues are caregiver-review signals, not diagnoses.

## Timeline

The milestones shown (17, 18 and 19 November 2026) follow the dated entries in the repository `CHANGELOG.md`.

## Logos

The Rafeek wordmark and DEPI mark match the official marks shown on the cover of `docs/testing/rafeek-test-cases.pdf`. The original transparent project assets are reused; neither mark is redrawn.

## Rebuild

From the repository root, with Python dependencies `cairosvg` and `python-pptx` available:

```bash
python3 docs/project-roadmap/build_roadmap.py
```

The SVG is the editable design master. The HTML bundles the SVG and both logo images so the presentation page is portable as a single file.
