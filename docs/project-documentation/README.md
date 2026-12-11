# Rafeek — Capstone Project Documentation

The single submission-ready document for the DEPI Software Testing capstone:
project planning, stakeholder analysis, database design and UI/UX design for
Rafeek, the bilingual care-documentation platform.

- **Final PDF:** [`rafeek-project-documentation.pdf`](rafeek-project-documentation.pdf) — 20 A4 pages, no dates, no placeholders.
- **Reviewed by:** Mina Yonan · **Programme:** DEPI, Software Testing track · **Partner:** GlobalKnowledge.

## Structure

| Pages | Section |
| --- | --- |
| 1 | Cover |
| 2 | Contents, document control and reading key |
| 3 | The project at a glance |
| 4–7 | Project planning: objectives, work breakdown, phases and gates, risk and quality |
| 8–9 | Stakeholder analysis: register, influence/interest, engagement and ethics |
| 10–12 | Database design: ERD, domains, constraints, migrations and the data boundary |
| 13–17 | UI/UX design: principles, task flows, interface evidence, design system, RTL and accessibility |
| 18 | Traceability from requirement to evidence |
| 19 | Glossary and references |
| 20 | Back cover |

## Rebuilding

The document is plain HTML and CSS, printed to PDF with headless Chrome. The
source is split into `part0.html` … `part7.html` and concatenated into
`index.html`.

```bash
cd docs/project-documentation
cat part0.html part1.html part2.html part3.html part4.html part5.html part6.html part7.html > index.html
google-chrome --headless=new --disable-gpu --no-sandbox --hide-scrollbars \
  --no-pdf-header-footer --virtual-time-budget=12000 \
  --print-to-pdf=rafeek-project-documentation.pdf "file://$PWD/index.html"
```

`styles.css` fixes the page size at `210mm × 297mm`; without that rule Chrome
falls back to US Letter. Each `.page` is a fixed 296.9 mm box, so content that
outgrows a page is clipped rather than reflowed — check page breaks after any
copy change.

## Notes

- Screenshots in `assets/` are cropped below the Android status bar so no dates appear.
- The ERD on page 10 is `docs/pitch/assets/backend-postgresql-erd.png` (PostgreSQL backend schema). The Android Room model is intentionally not shown: the Android app keeps its own local store and is not a client of the Spring Boot backend.
- Every figure uses synthetic data. Rafeek is a care-support record, not a diagnostic tool or medical advice.
