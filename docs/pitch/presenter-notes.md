# Rafeek — DEPI Presentation Presenter Notes

**DEPI Software Testing Track · Capstone 2026 · 15 slides (opening section revised)**

Companion to rafeek-pitch-deck.html and rafeek-pitch-deck.pptx. Press **N** in the browser deck for speaker notes.

## Run of show

| # | Slide | Speaker | Time |
|---|---|---|---|
| 01 | Cover & introduction | Alaa Shehata | 0:30 |
| 02 | Team & supervision | Alaa Shehata | 0:35 |
| 03 | The problem | Alaa Shehata | 0:40 |
| 04 | The solution | Alaa Shehata | 0:45 |
| 05 | Core capabilities | Alaa Shehata | 0:45 |
| 06 | Technology stack | Alaa Shehata | 0:45 |

Opening section runtime: **4:00**. Slides 07–15 will be redesigned in the next pass so the complete deck follows this visual system.

---

## Slide 01 — Cover & introduction

**Speaker:** Alaa Shehata · **Time:** 0:30

“Good morning. We are presenting Rafeek — رفيق — a bilingual daily-care documentation and continuity platform built as our DEPI Software Testing capstone. Rafeek means companion: the goal is to help caregivers keep everyday observations together, so important context is easier to review and hand over.”

**Takeaway:** Rafeek keeps daily care observations in one consistent record.

## Slide 02 — Team & supervision

**Speaker:** Alaa Shehata · **Time:** 0:35

“I’m Alaa Shehata, project lead. Ebrahim focused on the daily-notes backend and its validation and history contracts. Mahmoud built the React and TypeScript caregiver experience, including accessibility and RTL. Mohamed worked on authentication, security, care plans and audit logging. Our supervisor is Mina Yonan, and our training partner is GlobalKnowledge. The official group code will be added once confirmed.”

**Team contributions:** Alaa Shehata — project lead and maintainer; Ebrahim Ahmed — backend engineering; Mahmoud Hewidy — frontend engineering; Mohamed Hemdan — backend and security.

## Slide 03 — The problem

**Speaker:** Alaa Shehata · **Time:** 0:40

“Everyday care creates a continuous stream of small observations. But those details can be scattered across notes, messages and memory. When a caregiver hands over to someone else, context may be incomplete. And when entries are inconsistent or silently overwritten, it becomes difficult to reconstruct the history. We are not claiming a measured prevalence rate here; we are describing the documentation problem our system is designed to address.”

**Takeaway:** Fragmented records make continuity harder.

## Slide 04 — The solution

**Speaker:** Alaa Shehata · **Time:** 0:45

“Rafeek is built around one repeatable cycle. A caregiver records observations in structured fields and their own words. The original record is preserved, while corrections are appended and remain traceable. The caregiver can then retrieve a recipient’s history by date and review the changes. The goal is a clearer record for the next handover, while keeping the caregiver in control.”

**Takeaway:** One record, with a history that can be reviewed.

## Slide 05 — Core capabilities

**Speaker:** Alaa Shehata · **Time:** 0:45

“The core workflow is supported by six capabilities. Caregivers can capture the main daily observations, record in Arabic or English, and search a recipient-specific timeline. The original record is retained when corrections are added. Medication tracking is recorded as medication and intake events. Deterministic backend rules can surface safety cues for caregiver review; they are not a diagnosis or a substitute for clinical judgement.”

**Takeaway:** Rafeek connects capture, history and review.

## Slide 06 — Technology stack

**Speaker:** Alaa Shehata · **Time:** 0:45

“The main backend is built with Java 21 and Spring Boot 3.3.4. Spring Security and JWT handle authentication; Spring Data JPA and Hibernate handle persistence; PostgreSQL stores the backend records, with Flyway managing schema changes. Maven builds the project, JUnit 5 runs the tests, and JaCoCo measures coverage. The web client is React and TypeScript and talks to the backend through the REST API. The Android application is Kotlin and Jetpack Compose, with a standalone local-first Room database. We’ll focus on Java in the next section because it connects the application logic, database layer and backend testing.”

**Takeaway:** Java / Spring Boot is the connected backend core.

**Transition:** “Next, we move into the main Java classes and how they work together.”

---

## Slide 07 — Bilingual by Design

**Speaker:** Mahmoud Hewidy · **Time:** 0:50

BILINGUAL — 0:50. "This mirror shows the app's real strings, side by side — not a mockup. 'Save original note' and 'حفظ الملاحظة الأصلية' are the same button in the shipped product. Bilingual support here is an architectural decision: layouts are built with logical properties so RTL is a first-class mode, mixed-direction text is isolated so an English medication name inside an Arabic sentence never corrupts the line, and Arabic parity is enforced by tests — if a string exists in English and not Arabic, the suite fails. For the Egyptian and MENA context this is the difference between a translated app and an app that actually belongs to its users. Accessibility checks run in both languages, in every viewport."

**Takeaway:** Arabic isn't a toggle — it's a tested, structural guarantee.

**Transition:** "That's the product. Ebrahim will now take you under the hood — the architecture and the engineering that makes these promises real." → slide 8 (hand to Ebrahim Ahmed).

---

## Slide 08 — System Architecture

**Speaker:** Ebrahim Ahmed · **Time:** 1:10

ARCHITECTURE — 1:10. "Thank you, Mahmoud. I'm Ebrahim Ahmed, backend engineering. This diagram is the whole system in one view, and the key word is boundaries. Left: the connected path. The React client talks REST to a Java 21, Spring Boot 3.3 backend — and the backend is the authority. Business rules, ownership checks, deterministic safety signals, trend counts, plan versioning and audit all live server-side; clients render, they do not decide. PostgreSQL with Flyway migrations V1 through V17 holds append-only records. Right: the standalone path. The Android release runs independently — Room on-device, its own local accounts, and a direct line to AI providers using the caregiver's own key. Both paths call providers bring-your-own-key style, and both enforce the same output contract: schema-valid, grounded in source notes, medication-locked. The model's output is a suggestion that passed validation — never an instruction."

**Term:** BYOK = bring your own key; the user's provider account, the user's cost and data policy.

**Takeaway:** Two execution paths, one set of non-negotiable rules.

**Transition:** "Let's zoom into the backend itself — the contracts that make records reliable." → slide 9 (Ebrahim continues).

---

## Slide 09 — Backend Engineering & Data

**Speaker:** Ebrahim Ahmed · **Time:** 0:50

BACKEND — 0:50. "Eight domains share one API surface, and every request passes the same gauntlet: validation, JWT authentication, then owner-scoped queries. A detail we're proud of because it's a security decision: if you request another caregiver's resource, you get 404 — not 403. A 403 would confirm the record exists; a 404 reveals nothing. Writes carry an Idempotency-Key: retrying a save replays the original result instead of duplicating it, and a genuine conflict returns 409. That's what makes the 'safe retry' in the UI honest — the backend guarantees it. Errors follow one unified contract, migrations are versioned V1 to V17, and every meaningful action lands in an append-only audit log with secret redaction. These aren't aspirations; each one has dedicated tests you'll see in the evidence."

**Term:** idempotency = performing the same request twice has the same effect as once.

**Takeaway:** The contract is the product — retries are safe, ownership is invisible, history is provable.

**Transition:** "Now the principles that matter most in a care context: integrity and safety." → slide 10 (Ebrahim continues).

---

## Slide 10 — Data Integrity & Safety

**Speaker:** Ebrahim Ahmed · **Time:** 1:10

INTEGRITY & SAFETY — 1:10. "This is the slide I'd ask you to remember from the engineering section. Left: how a record lives. The original note is immutable. Corrections arrive as addenda or typed events — set a value, clear it, mark it unknown, mark it not recorded — and the effective state you see is a deterministic replay of the original plus every event. Anyone can reconstruct what was known, when, and by whom. Right: the model's leash. Red flags — a fall, high pain, repeated missed medication — are computed by ordinary code, before and independently of any LLM. The model may raise urgency; it can never lower or remove a flag, never touch medication names, doses or schedules, and plan actions come from a fixed catalog: check-ins, meal reminders, mobility goals, education, contact a doctor. Every claim must quote a real source note. And the final decision — accept, edit, dismiss — belongs to the caregiver. We say it in one line: the model never holds the pen on safety."

**Takeaway:** Immutability plus a leashed model equals a record a clinician could trust.

**Transition:** "Promises like these are only worth what you can prove. Mohamed will show you exactly how we prove them." → slide 11 (hand to Mohamed Hemdan).

---

## Slide 11 — The Software Testing Strategy

**Speaker:** Mohamed Hemdan · **Time:** 1:00

TESTING STRATEGY — 1:00. "Thank you, Ebrahim. I'm Mohamed Hemdan — backend and security, and I'll close out with our quality evidence. This is a Software Testing track capstone, so testing isn't a chapter at the end; it's how the project was run. We started from risk: what would actually harm a care recipient or leak their data? A model suppressing a safety flag. A silent edit to history. Cross-caregiver access. Model-authored medication advice. Each risk maps to a guard you can see in the pyramid — deterministic red-flag tests, immutability and replay tests, ownership tests, medication hard-lock tests, and a deterministic AI evaluation harness. The lifecycle is the full DEPI discipline: plan and analyze risk, design structured cases, execute, file defects with reproduction, fix, and verify regression. Every tool on this slide is in the repository — JUnit 5, Spring Boot Test, JaCoCo, Vitest, Testing Library, Playwright, axe-core. And there's a formal IEEE 829-style test-case specification — a 62-page PDF — prepared for DEPI review."

**Takeaway:** Risk chose the tests; the tests guard the promises.

**Transition:** "Strategy is intent. Here are the measured numbers." → slide 12 (Mohamed continues).

---

## Slide 12 — Quality Evidence

**Speaker:** Mohamed Hemdan · **Time:** 1:00

QUALITY EVIDENCE — 1:00. "These numbers are measured, not estimated, and each one is reproducible from the repository. Backend: seven hundred tests executed, seven hundred passed, zero failures, zero errors — across ninety-three test classes that boot real Spring contexts with Flyway migrations. JaCoCo coverage: ninety-three point three percent of lines, seventy-six point seven percent of branches. Web: one thousand eighty-six cases across forty-nine files, all passing. Now the distinction that matters for honesty: the Android and browser figures are inventory — one hundred ninety-two JVM classes with sixteen hundred fifty-four methods, thirty-six Compose classes with one hundred eighty methods, eighty Playwright definitions across four viewports, three hundred twenty defined runs. They're wired into CI and the first full runs are in flight; we do not claim they all executed and passed in this verification pass. The repository states exactly this, and so do we. Five hundred forty-two issues closed, and a sixty-two-page formal test specification behind all of it."

**Takeaway:** Executed results and inventory are labeled separately — that's the discipline.

**Transition:** "Tests also found real problems. Here's what happened to them — and how we evaluate the AI itself." → slide 13 (Mohamed continues).

---

## Slide 13 — Defects & AI Evaluation

**Speaker:** Mohamed Hemdan · **Time:** 1:00

DEFECTS & AI EVAL — 1:00. "Eight defects were documented by this testing effort; seven are fixed and verified; one — DEF-008, issue eleven-oh-two, a setup-check key-state problem on the cloud harness — is openly tracked as under investigation. We show the open one on purpose: a defect register you can trust includes what isn't finished. The case study is DEF-001: a single migration statement incompatible with H2 cascaded into three hundred twenty-five errors. We isolated it, fixed it, verified it — and watched coverage jump from a misleading fifty percent floor to the true ninety-three point three. On the right: the AI itself is tested deterministically. Twenty-two synthetic golden cases — English, Modern Standard Arabic, Egyptian dialect, mixed text, contradictory entries, noise, irrelevant content, and prompt-injection attempts treated as data. Four metrics: red-flag recall, schema validity, groundedness, medication safety — all enforced at one-point-zero by a test that fails CI on regression. To be explicit: these are harness metrics on synthetic data. They are not clinical validation, and we claim none."

**Takeaway:** Even the AI has a test suite — and the open defect is on the slide, not hidden.

**Transition:** "Alaa will close with who this is for, and how we'd responsibly find out." → slide 14 (hand back to Alaa Shehata).

---

## Slide 14 — Business Value & Adoption

**Speaker:** Alaa Shehata · **Time:** 0:50

BUSINESS — 0:50. "Thank you, Mohamed. So who is this for, and how would we find out responsibly? Three segments to investigate — family caregivers first, because in Egypt and the wider region care is family-led; then professional caregivers and small care organizations. The value proposition is deliberately concrete: organized documentation, continuity, traceable history, bilingual workflows, transparent AI, human-reviewed actions. Notice what this slide does not contain: no revenue projections, no pricing, no invented market size, no adoption statistics. This is a capstone, and we present business hypotheses with a validation strategy — understand workflows, interview users, validate with synthetic data, and only then consider a controlled pilot, after privacy and security requirements are met. The repository documents the gaps honestly: no approved privacy policy or terms yet, no retention schedule. Those are gates, not footnotes — and owning them is part of engineering credibility."

**Takeaway:** A credible path to adoption starts with honesty about what isn't ready.

**Transition:** "Let me bring the team up to close — because this product is four disciplines working as one." → slide 15 (shared closing, led by Mohamed Hemdan).

---

## Slide 15 — The Team & the Close

**Speaker:** Shared close · led by Mohamed Hemdan · **Time:** 0:45

CLOSING — 0:45 total, four voices. HEMDAN (lead, 0:15): "Four disciplines, one product. I'll speak for the quality side: every promise you heard today has a test behind it — and the ones that don't yet are on the record as open." EBRAHIM (0:10): "For backend: the contracts are the guarantee — immutable history, ownership, and safety that no model can override." MAHMOUD (0:10): "For frontend: two languages, two platforms, one experience that respects the caregiver's words and direction." ALAA (0:10): "And as project lead: Rafeek is a companion — رفيق — for the people who carry care every day. Care, recorded. Continuity, protected. Thank you — we're happy to take your questions."

**Takeaway:** Care, recorded. Continuity, protected.

**Note:** all four members speak; keep each closing to one sentence. Q&A follows.

---

## Delivery reminders

- Do not read slide text verbatim — the slides carry the evidence, the speakers carry the story.
- Keep the executed-vs-inventory distinction on slide 12 explicit; it is the credibility anchor.
- Slide 13: the 1.0 eval metrics are deterministic harness results on synthetic cases — never clinical validation.
- Slide 14: no revenue, pricing, market-size or adoption numbers — hypotheses and a validation path only.
- Slide 15: each member speaks one sentence; Hemdan leads and hands to Q&A.
- Synthetic data only, everywhere. Rafeek is care-support documentation, not a medical device.
