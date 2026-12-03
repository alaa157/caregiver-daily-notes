# Rafeek — DEPI Four-Speaker Presentation Script

**Software Testing Track · Capstone 2026**

## Opening section — Alaa Shehata (slides 1–6)

### [SLIDE 1 — cover · 0:30]

Good morning. We are presenting Rafeek — رفيق — a bilingual daily-care documentation and continuity platform built as our DEPI Software Testing capstone.

Rafeek means companion: the goal is to help caregivers keep everyday observations together, so important context is easier to review and hand over.

### [SLIDE 2 — team & supervision · 0:35]

I’m Alaa Shehata, project lead. Ebrahim focused on the daily-notes backend and its validation and history contracts. Mahmoud built the React and TypeScript caregiver experience, including accessibility and RTL. Mohamed worked on authentication, security, care plans and audit logging.

Our supervisor is Mina Yonan, and our training partner is GlobalKnowledge. The official group code will be added once confirmed.

### [SLIDE 3 — the problem · 0:40]

Everyday care creates a continuous stream of small observations. But those details can be scattered across notes, messages and memory. When a caregiver hands over to someone else, context may be incomplete. And when entries are inconsistent or silently overwritten, it becomes difficult to reconstruct the history.

We are not claiming a measured prevalence rate here; we are describing the documentation problem our system is designed to address.

### [SLIDE 4 — the solution · 0:45]

Rafeek is built around one repeatable cycle. A caregiver records observations in structured fields and their own words. The original record is preserved, while corrections are appended and remain traceable. The caregiver can then retrieve a recipient’s history by date and review the changes.

The goal is a clearer record for the next handover, while keeping the caregiver in control.

### [SLIDE 5 — core capabilities · 0:45]

The core workflow is supported by six capabilities. Caregivers can capture the main daily observations, record in Arabic or English, and search a recipient-specific timeline. The original record is retained when corrections are added. Medication tracking is recorded as medication and intake events.

Deterministic backend rules can surface safety cues for caregiver review; they are not a diagnosis or a substitute for clinical judgement.

### [SLIDE 6 — technology stack · 0:45]

The main backend is built with Java 21 and Spring Boot 3.3.4. Spring Security and JWT handle authentication; Spring Data JPA and Hibernate handle persistence; PostgreSQL stores the backend records, with Flyway managing schema changes. Maven builds the project, JUnit 5 runs the tests, and JaCoCo measures coverage.

The web client is React and TypeScript and talks to the backend through the REST API. The Android application is Kotlin and Jetpack Compose, with a standalone local-first Room database.

We’ll focus on Java in the next section because it connects the application logic, database layer and backend testing.

---

### [SLIDE 7 — bilingual by design · 0:50]

One more non-negotiable: language.

This mirror shows the app's real strings, side by side — not a mockup.
"Save original note" and "حفظ الملاحظة الأصلية" are the same button in
the shipped product.

Bilingual support here is architectural: layouts mirror fully
right-to-left, mixed-direction text is isolated so an English medication
name inside an Arabic sentence never corrupts the line — and Arabic
parity is enforced by tests. If a string exists in English and not
Arabic, the suite fails.

For Egypt and the wider region, that's the difference between a
translated app and an app that belongs to its users.

Ebrahim will take you under the hood.

---

## ACT III — EBRAHIM AHMED (slides 8–10)

### [SLIDE 8 — architecture · 1:10]

Thank you, Mahmoud. I'm Ebrahim Ahmed, backend engineering.

This diagram is the whole system in one view — and the key word is
boundaries.

On the left, the connected path: the React client talks REST to a Java
21, Spring Boot backend — and the backend is the authority. Business
rules, ownership checks, deterministic safety signals, trend counts, plan
versioning, audit — all server-side. Clients render; they do not decide.
PostgreSQL, with versioned migrations, holds append-only records.

On the right, the standalone path: Android runs independently, with its
own local store and a direct line to AI providers.

Both paths use bring-your-own-key — meaning the caregiver's own provider
account, their cost, their data policy. And both enforce the same output
contract: schema-valid, grounded in source notes, medication-locked. The
model's output is a suggestion that passed validation — never an
instruction.

### [SLIDE 9 — backend contracts · 0:50]

Eight domains share one API, and every request passes the same gauntlet:
validation, authentication, then owner-scoped queries.

A detail we're proud of, because it's a security decision: request
another caregiver's resource, and you get 404 — not 403. A 403 would
confirm the record exists; a 404 reveals nothing.

Writes carry an idempotency key — retrying a save replays the original
result instead of duplicating it. That's what makes the "safe retry" in
the UI honest: the backend guarantees it. **[CUT IF SHORT]** Errors
follow one unified contract, and every meaningful action lands in an
append-only audit log.

### [SLIDE 10 — integrity & safety · 1:10]

This is the slide I'd ask you to remember.

On the left: how a record lives. The original note is immutable.
Corrections arrive as addenda or typed events — set a value, clear it,
mark it unknown, mark it not recorded. The state you see is a
deterministic replay of the original plus every event. Anyone can
reconstruct what was known, when, and by whom.

On the right: the model's leash. Red flags — a fall, high pain, repeated
missed medication — are computed by ordinary code, independently of any
language model. The model may raise urgency; it can never lower or
remove a flag, never touch medication names, doses or schedules, and plan
actions come from a fixed catalog. Every claim must quote a real source
note. And the final decision — accept, edit, dismiss — belongs to the
caregiver.

We say it in one line: the model never holds the pen on safety.

Mohamed will show you how we prove all of this.

---

## ACT IV — MOHAMED HEMDAN (slides 11–13)

### [SLIDE 11 — testing strategy · 1:00]

Thank you, Ebrahim. I'm Mohamed Hemdan — backend and security — and I'll
close out with the quality evidence.

This is a Software Testing track capstone, so testing isn't a chapter at
the end; it's how the project was run. We started from risk: what would
actually harm a care recipient, or leak their data? A model suppressing a
safety flag. A silent edit to history. Cross-caregiver access.
Model-authored medication advice.

Each risk maps to a guard in that pyramid — deterministic red-flag tests,
immutability and replay tests, ownership tests, medication hard-lock
tests, and a deterministic AI evaluation harness.

The lifecycle is the full discipline: plan and analyze risk, design
structured cases, execute, file defects with reproduction, fix, verify
regression. Every tool on this slide is in the repository. **[CUT IF
SHORT]** And there's a sixty-two-page formal test specification behind
it.

### [SLIDE 12 — quality evidence · 1:00]

These numbers are measured, not estimated — each one reproducible from
the repository.

Backend: seven hundred tests executed, seven hundred passed, zero
failures, zero errors — across ninety-three test classes that boot real
Spring contexts with migrations applied. Coverage: ninety-three point
three percent of lines, seventy-six point seven percent of branches.
Web: one thousand eighty-six cases, all passing.

Now the distinction that matters for honesty: the Android and browser
figures are inventory — sixteen hundred fifty-four JVM methods, three
hundred twenty defined browser runs across four viewports. They're wired
into CI, first full runs in flight. We do not claim they all executed and
passed in this verification pass. The repository states exactly this —
and so do we.

### [SLIDE 13 — defects & AI evaluation · 1:00]

Testing found real problems. Eight defects documented; seven fixed and
verified; one — DEF-008 — openly tracked as under investigation. We show
the open one on purpose: a defect register you can trust includes what
isn't finished.

The case study: one migration statement, incompatible with the test
database, cascaded into three hundred twenty-five errors. We isolated it,
fixed it, verified it — and watched coverage jump from a misleading
fifty-percent floor to the true ninety-three point three.

And the AI itself is tested: twenty-two synthetic golden cases — English,
formal Arabic, Egyptian dialect, mixed text, contradictions, noise, even
prompt-injection attempts. Four metrics — red-flag recall, schema
validity, groundedness, medication safety — all enforced at one-point-zero
by a test that fails CI on regression.

To be explicit: these are harness metrics on synthetic data. Not clinical
validation. We claim none.

Alaa will close with who this is for.

---

## ACT V — ALAA SHEHATA (slide 14)

### [SLIDE 14 — business value · 0:50]

Thanks, Mohamed.

Who is this for — and how would we find out responsibly? Three segments
to investigate: family caregivers first, because in Egypt and the wider
region care is family-led; then professional caregivers and small care
organizations.

Notice what this slide does not contain: no revenue projections, no
pricing, no invented market size. This is a capstone — we present business
hypotheses with a validation strategy: understand workflows, interview
users, validate with synthetic data, and only then consider a controlled
pilot — after privacy and security requirements are met.

The repository documents the gaps honestly: no approved privacy policy or
terms yet, no retention schedule. Those are gates, not footnotes. Owning
them is part of engineering credibility.

Let me bring the team up to close — because this product is four
disciplines working as one.

---

## SHARED CLOSE — ALL FOUR (slide 15 · 0:45)

*Step forward together. Hemdan leads; each member speaks one sentence.*

**HEMDAN:** Four disciplines, one product. I'll speak for quality: every
promise you heard today has a test behind it — and the ones that don't
yet are on the record as open.

**EBRAHIM:** For backend: the contracts are the guarantee — immutable
history, ownership, and safety no model can override.

**MAHMOUD:** For frontend: two languages, two platforms, one experience
that respects the caregiver's words and direction.

**ALAA:** And as project lead: Rafeek is a companion — رفيق — for the
people who carry care every day. Care, recorded. Continuity, protected.
Thank you — we're happy to take your questions.

---

## Timing & cut plan

| Version | What to do | Runtime |
|---|---|---|
| Full | Everything as written | ~14:00 |
| Short | Drop every **[CUT IF SHORT]** line | ~12:00 |
| Tight | Short version + halve the slide-13 case study, brisk pace | ~10:45 |

Rehearsal rules:
- Time each act separately; the hand-off lines are part of the speaker's
  time, not extra.
- Numbers are spoken slowly and once — let the slide carry the repetition.
- The executed-vs-inventory distinction (slide 12) and "not clinical
  validation" (slide 13) are never cut, even in the tight version.
- If a demo question comes mid-talk: "synthetic data only, and we'll show
  you in Q&A" — then keep moving.