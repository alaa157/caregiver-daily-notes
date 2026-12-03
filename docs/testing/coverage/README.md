# Backend coverage (JaCoCo 0.8.12)

Measured 2026-12-03 on a clean checkout of `main` with the full backend suite green: **700 run, 700 passed, 0 failures, 0 errors, 0 skipped**.

Reproduce (identical to the CI invocation):

```bash
mvn -f backend/pom.xml org.jacoco:jacoco-maven-plugin:0.8.12:prepare-agent test \
    org.jacoco:jacoco-maven-plugin:0.8.12:report
```

| Counter | Covered | Total | % |
|---|---|---|---|
| Lines | 3,419 | 3,670 | **93.2%** |
| Instructions | 17,782 | 19,228 | **92.5%** |
| Branches | 1,556 | 2,034 | **76.5%** |
| Methods | 830 | 885 | **93.8%** |
| Classes | 212 | 213 | **99.5%** |

## By package

| Package | Lines | Branches | Methods |
|---|---|---|---|
| `com.caregiver.ai` | 92.7% | 75.0% | 97.8% |
| `com.caregiver.audit` | 82.8% | 75.0% | 71.4% |
| `com.caregiver.auth` | 94.8% | 82.1% | 88.4% |
| `com.caregiver.common` | 93.8% | 75.0% | 96.0% |
| `com.caregiver.config` | 97.2% | 70.0% | 96.3% |
| `com.caregiver.medications` | 93.5% | 67.0% | 95.2% |
| `com.caregiver.notes` | 93.0% | 75.8% | 92.0% |
| `com.caregiver.plans` | 97.3% | 83.6% | 97.6% |
| `com.caregiver.ratelimit` | 83.1% | 64.1% | 74.2% |
| `com.caregiver.recipient` | 93.4% | 85.9% | 91.1% |

## Full report

- Browsable HTML report: [`jacoco-html/index.html`](jacoco-html/index.html) (download or clone and open locally; GitHub shows HTML as source).
- Machine-readable: [`jacoco.xml`](jacoco.xml)
