# Rafeek — System Architecture & Delivery Roadmap

This is a **standalone one-slide 16:9 visual** for use in PowerPoint, Google Slides, Keynote or Canva. It is not part of the 20-slide DEPI pitch deck.

## Latest Canva design

- **Edit in Canva:** https://www.canva.com/d/AkPY6wnukdZ_sKB
- **View:** https://www.canva.com/d/nl0Zqt_M9uxtIdl

The Canva version is a one-page Magic Layers conversion of the committed visual. The editable vector master remains the SVG below.

## Deliverables

- `rafeek-system-roadmap.svg` — master vector source; preferred file for later visual edits.
- `rafeek-system-roadmap.pptx` — one-slide PowerPoint export.
- `rafeek-system-roadmap.pdf` — one-page widescreen PDF.
- `rafeek-system-roadmap.png` — high-resolution preview/export (2880 × 1620).
- `build_roadmap.py` — reproducible builder.
- `assets/rafeek-logo.png` — official Rafeek wordmark.
- `assets/depi-logo.png` — official DEPI logo.

## Logo provenance

Both marks are the same official marks shown on the cover of `docs/testing/rafeek-test-cases.pdf`. The Rafeek logo is also present in `docs/pitch/assets/logo-horizontal-en.png`; the DEPI cover mark is present in `docs/pitch/assets/depi-logo.png`. The slide uses the transparent project assets, not a recreated logo.

## Content sources

- `README.md`: product scope, actual technology stack, connected web and standalone Android architecture, BYOK constraints, AI safety rules and deliverables.
- `CHANGELOG.md`: the three dated timeline milestones (17, 18 and 19 November 2026).
- `docs/ai/eval-harness.md`: deterministic AI evaluation scope and synthetic-data basis.
- `docs/diagrams/architecture/02-architecture.puml`: actual Android, web, backend, database and model-provider boundaries.
- `docs/testing/rafeek-test-cases.pdf`: official report cover marks.

## Architecture accuracy

The web lane shows React/TypeScript → REST API → Java/Spring Boot → PostgreSQL. The Android lane is a standalone, local-first Kotlin/Jetpack Compose application using Room. It is **not** shown as a second client of the Spring Boot web backend.

AI is deliberately kept to one small note: **optional BYOK assistance**. Provider/model internals are omitted so the visual stays focused on the main product workflow and architecture. Safety cues are support signals for caregiver review, not diagnoses.

## Timeline basis

- **17 Nov 2026:** API hardening and the Android demo release line.
- **18 Nov 2026:** standalone local-first Android demo.
- **19 Nov 2026:** Rafeek rebrand, test-estate audit and defect fixes.

Only phases and dates listed in the project changelog are included.

## Rebuild

From the repository root:

```bash
python3 docs/project-roadmap/build_roadmap.py
```

The SVG is the editable design source. The PowerPoint export is a single-slide visual placement of the high-resolution PNG; for element-level edits, edit the SVG or use the separate Canva version.
