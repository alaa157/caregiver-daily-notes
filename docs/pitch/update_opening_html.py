from pathlib import Path
import re

root=Path(__file__).resolve().parents[2]
pitch=root/"docs"/"pitch"
html_path=pitch/"rafeek-pitch-deck.html"

slides = [
r'''<!-- ================= SLIDE 01 · COVER ================= -->
<div class="frame" id="f1"><section class="slide dark" data-speaker="Alaa Shehata" data-time="0:30">
  <img class="wm" src="../brand/the-gather/symbol.svg" alt="" style="left:-180px;bottom:-250px;width:760px;filter:brightness(0) invert(1)">
  <img src="../brand/the-gather/logo-white.svg" alt="Rafeek — رفيق" style="position:absolute;left:82px;top:74px;width:650px;height:auto">
  <div style="position:absolute;right:96px;top:62px;width:250px;height:244px;background:#fff;border:1px solid #DDE4D8;border-radius:28px;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:18px 16px;box-shadow:0 18px 40px rgba(0,0,0,.12)">
    <img src="assets/depi-logo.png" alt="Digital Egypt Pioneers Initiative logo" style="width:150px;height:138px;object-fit:contain">
    <span style="font-size:13px;line-height:1.2;text-align:center;color:#285B45;font-weight:900;letter-spacing:.08em">DIGITAL EGYPT PIONEERS INITIATIVE</span>
  </div>
  <div class="pad" style="padding-top:300px">
    <h1 class="head" style="font-size:94px;max-width:1080px;color:#fff">A companion in every<br>moment of care.</h1>
    <p class="sub" style="margin-top:30px;max-width:1100px;color:#DCE5D6;font-size:30px">A bilingual daily-care documentation and continuity platform.</p>
    <div class="chips" style="margin-top:44px"><span class="chip">DEPI Software Testing Track</span><span class="chip">Capstone Project</span></div>
    <div style="margin-top:46px;font-size:21px;color:#E0A08C;font-weight:700">Project presentation</div>
  </div>
  <div class="foot"><div class="meta"><span class="spk">Alaa Shehata · Project Lead</span></div><div class="meta"><span>Rafeek · رفيق</span><span class="num">01 / 20</span></div></div>
  <div class="notes">OPENING — 0:30. “Good morning. We are presenting Rafeek — رفيق — a bilingual daily-care documentation and continuity platform built as our DEPI Software Testing capstone. Rafeek means companion: the goal is to help caregivers keep everyday observations together, so important context is easier to review and hand over.” TAKEAWAY: Rafeek keeps daily care observations in one consistent record. TRANSITION: “First, meet the team behind the system.”</div>
</section></div>''',
r'''<!-- ================= SLIDE 02 · TEAM ================= -->
<div class="frame" id="f2"><section class="slide" data-speaker="Alaa Shehata" data-time="1:15">
  <div class="pad">
    <div class="kicker">Team &amp; supervision</div>
    <h1 class="head" style="font-size:70px">Four contributors. <em>One tested system.</em></h1>
    <p class="sub">A four-person DEPI Software Testing capstone, with responsibilities grounded in the delivered project.</p>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:40px">
      <div class="card" style="height:182px"><div style="font-size:18px;color:var(--clay);font-weight:900">01</div><h3 style="font-size:30px;margin-top:6px">Alaa Shehata</h3><div style="font-size:15px;color:var(--pine);font-weight:900;letter-spacing:.12em;margin-top:5px">PROJECT LEAD &amp; MAINTAINER</div><p style="font-size:20px;color:var(--muted);margin-top:12px">Architecture, backend services, Android, testing strategy and release engineering.</p></div>
      <div class="card" style="height:182px"><div style="font-size:18px;color:var(--clay);font-weight:900">02</div><h3 style="font-size:30px;margin-top:6px">Ebrahim Ahmed</h3><div style="font-size:15px;color:var(--pine);font-weight:900;letter-spacing:.12em;margin-top:5px">BACKEND ENGINEERING</div><p style="font-size:20px;color:var(--muted);margin-top:12px">Daily-notes API, validation, record history and structured-signal contracts.</p></div>
      <div class="card" style="height:182px"><div style="font-size:18px;color:var(--clay);font-weight:900">03</div><h3 style="font-size:30px;margin-top:6px">Mahmoud Hewidy</h3><div style="font-size:15px;color:var(--pine);font-weight:900;letter-spacing:.12em;margin-top:5px">FRONTEND ENGINEERING</div><p style="font-size:20px;color:var(--muted);margin-top:12px">React / TypeScript workflows, accessibility and Arabic RTL experience.</p></div>
      <div class="card" style="height:182px"><div style="font-size:18px;color:var(--clay);font-weight:900">04</div><h3 style="font-size:30px;margin-top:6px">Mohamed Hemdan</h3><div style="font-size:15px;color:var(--pine);font-weight:900;letter-spacing:.12em;margin-top:5px">BACKEND &amp; SECURITY</div><p style="font-size:20px;color:var(--muted);margin-top:12px">Authentication, JWT security, care plans and append-only audit logging.</p></div>
    </div>
    <div style="display:flex;align-items:center;gap:52px;background:var(--soft);border:1px solid var(--border);border-radius:18px;padding:20px 28px;margin-top:26px">
      <div><div style="font-size:13px;color:var(--clay);font-weight:900;letter-spacing:.13em">SUPERVISOR</div><b style="font-size:22px">Mina Yonan</b></div>
      <div><div style="font-size:13px;color:var(--clay);font-weight:900;letter-spacing:.13em">TRAINING PARTNER</div><b style="font-size:22px">GlobalKnowledge</b></div>
      <div><div style="font-size:13px;color:var(--clay);font-weight:900;letter-spacing:.13em">GROUP CODE</div><b style="font-size:22px;color:var(--ink)">ONL5_SWD6_S2</b></div>
    </div>
  </div>
  <div class="foot"><div class="brand"><img src="../brand/the-gather/logo-horizontal-en.svg" alt="Rafeek"></div><div class="meta"><span class="spk">Alaa Shehata</span><span>Team</span><span class="num">02 / 20</span></div></div>
  <div class="notes">TEAM — 1:15. “I’m Alaa Shehata, project lead. Ebrahim focused on the daily-notes backend and its validation and history contracts. Mahmoud built the React and TypeScript caregiver experience, including accessibility and RTL. Mohamed worked on authentication, security, care plans and audit logging. Our supervisor is Mina Yonan, our training partner is GlobalKnowledge, and our official DEPI group code is ONL5_SWD6_S2. We also used GitHub as our shared development workspace: branches, pull requests, issues and reviews helped us coordinate work, track changes and stay on the same page.” TAKEAWAY: Four distinct contributions, coordinated through one shared repository and review workflow. TRANSITION: “Now, what problem does Rafeek address?”</div>
</section></div>''',
r'''<!-- ================= SLIDE 03 · PROBLEM ================= -->
<div class="frame" id="f3"><section class="slide soft" data-speaker="Alaa Shehata" data-time="1:00">
  <div class="pad">
    <div class="kicker">The problem</div>
    <h1 class="head" style="font-size:70px">Care is continuous.<br><em>Documentation is fragmented.</em></h1>
    <p class="sub">The challenge is preserving context from one day, caregiver or handover to the next.</p>
    <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:30px;margin-top:60px">
      <div class="card" style="height:330px;padding:34px"><div style="font-size:25px;font-weight:900;color:var(--clay)">01</div><h3 style="font-size:34px;margin-top:26px">Scattered observations</h3><p style="font-size:23px;line-height:1.5;color:var(--muted);margin-top:22px">Important details are spread across notebooks, messages and memory — rather than one consistent record.</p></div>
      <div class="card" style="height:330px;padding:34px"><div style="font-size:25px;font-weight:900;color:var(--clay)">02</div><h3 style="font-size:34px;margin-top:26px">Incomplete handovers</h3><p style="font-size:23px;line-height:1.5;color:var(--muted);margin-top:22px">The next caregiver may receive only part of what was observed earlier in the day or week.</p></div>
      <div class="card" style="height:330px;padding:34px"><div style="font-size:25px;font-weight:900;color:var(--clay)">03</div><h3 style="font-size:34px;margin-top:26px">Hard-to-reconstruct history</h3><p style="font-size:23px;line-height:1.5;color:var(--muted);margin-top:22px">Inconsistent entries and overwritten changes make it difficult to review what happened over time.</p></div>
    </div>
    <div class="strip" style="margin-top:42px;text-align:center"><b>The gap is not a lack of care — it is the lack of one consistent, reviewable record.</b></div>
  </div>
  <div class="foot"><div class="brand"><img src="../brand/the-gather/logo-horizontal-en.svg" alt="Rafeek"></div><div class="meta"><span class="spk">Alaa Shehata</span><span>The problem</span><span class="num">03 / 20</span></div></div>
  <div class="notes">PROBLEM — 1:00. “Everyday care creates a continuous stream of small observations. But those details can be scattered across notes, messages and memory. When a caregiver hands over to someone else, context may be incomplete. And when entries are inconsistent or silently overwritten, it becomes difficult to reconstruct the history. We are not claiming a measured prevalence rate here; we are describing the documentation problem our system is designed to address.” TAKEAWAY: Fragmented records make continuity harder. TRANSITION: “Rafeek brings those observations into one place.”</div>
</section></div>''',
r'''<!-- ================= SLIDE 04 · SOLUTION ================= -->
<div class="frame" id="f4"><section class="slide" data-speaker="Alaa Shehata" data-time="1:00">
  <div class="pad">
    <div class="kicker">The solution</div>
    <h1 class="head" style="font-size:72px">One structured record for <em>every care day.</em></h1>
    <p class="sub">Rafeek brings observations together and keeps their history available for caregiver review.</p>
    <div class="flow" style="margin-top:62px">
      <div class="stage"><div class="n">01</div><h3>Record</h3><p>Capture structured observations and the caregiver’s own words.</p></div>
      <div class="stage"><div class="n">02</div><h3>Preserve</h3><p>Keep the original note; append corrections instead of overwriting it.</p></div>
      <div class="stage"><div class="n">03</div><h3>Retrieve</h3><p>Search and filter a recipient’s history by date and record type.</p></div>
      <div class="stage"><div class="n">04</div><h3>Hand over</h3><p>Share a clearer, bilingual record of what was observed and changed.</p></div>
    </div>
    <div style="display:flex;align-items:center;gap:28px;background:var(--soft);border:1px solid var(--border);border-radius:18px;padding:24px 30px;margin-top:64px">
      <span style="font-size:17px;color:var(--pine);font-weight:900;letter-spacing:.13em;white-space:nowrap">CARE-SUPPORT DOCUMENTATION</span>
      <span style="font-size:21px;color:var(--muted)">Rafeek supports recording and reviewing care — it is not a diagnostic system or medical advice.</span>
    </div>
  </div>
  <div class="foot"><div class="brand"><img src="../brand/the-gather/logo-horizontal-en.svg" alt="Rafeek"></div><div class="meta"><span class="spk">Alaa Shehata</span><span>The solution</span><span class="num">04 / 20</span></div></div>
  <div class="notes">SOLUTION — 1:00. “Rafeek is built around one repeatable cycle. A caregiver records observations in structured fields and their own words. The original record is preserved, while corrections are appended and remain traceable. The caregiver can then retrieve a recipient’s history by date and review the changes. The goal is a clearer record for the next handover, while keeping the caregiver in control.” TAKEAWAY: One record, with a history that can be reviewed. TRANSITION: “Here are the main capabilities that make that possible.”</div>
</section></div>''',
r'''<!-- ================= SLIDE 05 · CAPABILITIES ================= -->
<div class="frame" id="f5"><section class="slide soft" data-speaker="Alaa Shehata" data-time="1:00">
  <div class="pad">
    <div class="kicker">What the system offers</div>
    <h1 class="head" style="font-size:72px">A caregiver workspace built <em>around the daily record.</em></h1>
    <p class="sub">The features follow the life of a care entry — from capture to review.</p>
    <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:36px">
      <div class="card" style="height:190px"><div style="color:var(--clay);font-size:17px;font-weight:900">01</div><h3 style="font-size:27px;margin-top:8px">Daily observations</h3><p style="font-size:19px;color:var(--muted);line-height:1.4;margin-top:10px">Mood, appetite, sleep, mobility, medication status, pain, falls and free text.</p></div>
      <div class="card" style="height:190px"><div style="color:var(--clay);font-size:17px;font-weight:900">02</div><h3 style="font-size:27px;margin-top:8px">Arabic &amp; English</h3><p style="font-size:19px;color:var(--muted);line-height:1.4;margin-top:10px">RTL / LTR layouts and mixed-language text in the same record.</p></div>
      <div class="card" style="height:190px"><div style="color:var(--clay);font-size:17px;font-weight:900">03</div><h3 style="font-size:27px;margin-top:8px">Recipient history</h3><p style="font-size:19px;color:var(--muted);line-height:1.4;margin-top:10px">A searchable, filterable timeline organised by recipient and date.</p></div>
      <div class="card" style="height:190px"><div style="color:var(--clay);font-size:17px;font-weight:900">04</div><h3 style="font-size:27px;margin-top:8px">Traceable corrections</h3><p style="font-size:19px;color:var(--muted);line-height:1.4;margin-top:10px">Original notes stay intact; addenda and typed corrections remain visible.</p></div>
      <div class="card" style="height:190px"><div style="color:var(--clay);font-size:17px;font-weight:900">05</div><h3 style="font-size:27px;margin-top:8px">Medication tracking</h3><p style="font-size:19px;color:var(--muted);line-height:1.4;margin-top:10px">Recipient medication records and per-dose intake events.</p></div>
      <div class="card" style="height:190px"><div style="color:var(--clay);font-size:17px;font-weight:900">06</div><h3 style="font-size:27px;margin-top:8px">Deterministic safety cues</h3><p style="font-size:19px;color:var(--muted);line-height:1.4;margin-top:10px">Reproducible backend rules surface signals for caregiver review.</p></div>
    </div>
    <p style="font-size:17px;color:var(--muted);margin-top:24px">Synthetic data only · care-support documentation · caregivers remain responsible for review and decisions.</p>
  </div>
  <div class="foot"><div class="brand"><img src="../brand/the-gather/logo-horizontal-en.svg" alt="Rafeek"></div><div class="meta"><span class="spk">Alaa Shehata</span><span>Capabilities</span><span class="num">05 / 20</span></div></div>
  <div class="notes">CAPABILITIES — 1:00. “The core workflow is supported by six capabilities. Caregivers can capture the main daily observations, record in Arabic or English, and search a recipient-specific timeline. The original record is retained when corrections are added. Medication tracking is recorded as medication and intake events. Deterministic backend rules can surface safety cues for caregiver review; they are not a diagnosis or a substitute for clinical judgement.” TAKEAWAY: Rafeek connects capture, history and review. TRANSITION: “Now let’s look at the technology behind the connected backend.”</div>
</section></div>''',
r'''<!-- ================= SLIDE 06 · TECHNOLOGY STACK ================= -->
<div class="frame" id="f6"><section class="slide" data-speaker="Mahmoud Hewidy" data-time="1:00">
  <div class="pad">
    <div class="kicker">Technology stack</div>
    <h1 class="head" style="font-size:72px">Java is the foundation of the <em>connected backend.</em></h1>
    <p class="sub">The backend is the focus here — clients provide the caregiver experience around it.</p>
    <div style="display:grid;grid-template-columns:1.45fr 1fr;gap:28px;margin-top:36px">
      <div style="background:var(--pine-dark);border-radius:24px;padding:34px 40px;color:#fff;min-height:430px">
        <div style="font-size:16px;color:var(--clay-light);font-weight:900;letter-spacing:.18em">BACKEND · PRIMARY FOCUS</div>
        <div style="display:flex;align-items:baseline;gap:34px;margin-top:22px"><strong style="font-size:68px">JAVA 21</strong><span style="font-size:30px;color:#DCE5D6;font-weight:700">Spring Boot 3.3.4</span></div>
        <div style="height:2px;background:rgba(255,255,255,.2);margin:26px 0"></div>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:26px 22px">
          <div><small style="color:var(--clay-light);font-weight:900;letter-spacing:.13em">SECURITY</small><p style="font-size:22px;margin-top:8px">Spring Security<br>JWT</p></div>
          <div><small style="color:var(--clay-light);font-weight:900;letter-spacing:.13em">PERSISTENCE</small><p style="font-size:22px;margin-top:8px">Spring Data JPA<br>Hibernate</p></div>
          <div><small style="color:var(--clay-light);font-weight:900;letter-spacing:.13em">DATABASE</small><p style="font-size:22px;margin-top:8px">PostgreSQL<br>Flyway migrations</p></div>
          <div><small style="color:var(--clay-light);font-weight:900;letter-spacing:.13em">BUILD &amp; TEST</small><p style="font-size:22px;margin-top:8px">Maven · JUnit 5<br>JaCoCo</p></div>
        </div>
      </div>
      <div style="background:var(--soft);border:1px solid var(--border);border-radius:24px;padding:34px 34px">
        <div style="font-size:16px;color:var(--pine);font-weight:900;letter-spacing:.18em">CLIENT APPLICATIONS</div>
        <div style="margin-top:32px"><div style="font-size:15px;color:var(--clay);font-weight:900;letter-spacing:.15em">WEB</div><h3 style="font-size:30px;margin-top:7px">React 18</h3><p style="font-size:21px;color:var(--muted);margin-top:5px">TypeScript · connected REST client</p></div>
        <div style="border-top:1px solid var(--border);margin:30px 0"></div>
        <div><div style="font-size:15px;color:var(--clay);font-weight:900;letter-spacing:.15em">ANDROID</div><h3 style="font-size:28px;margin-top:7px">Kotlin · Jetpack Compose</h3><p style="font-size:20px;color:var(--muted);margin-top:5px">Room database · local-first standalone app</p></div>
      </div>
    </div>
    <div style="display:flex;align-items:center;justify-content:space-between;background:#fff;border:1px solid var(--border);border-radius:14px;padding:18px 28px;margin-top:28px;font-size:20px"><b style="color:var(--pine)">WEB</b><b>→ REST API → JAVA BACKEND → POSTGRESQL</b><span style="color:var(--muted)">Android runs independently with Room.</span></div>
  </div>
  <div class="foot"><div class="brand"><img src="../brand/the-gather/logo-horizontal-en.svg" alt="Rafeek"></div><div class="meta"><span class="spk">Mahmoud Hewidy</span><span>Technology</span><span class="num">06 / 20</span></div></div>
  <div class="notes">TECHNOLOGY — 1:00. “The main backend is built with Java 21 and Spring Boot 3.3.4. Spring Security and JWT handle authentication; Spring Data JPA and Hibernate handle persistence; PostgreSQL stores the backend records, with Flyway managing schema changes. Maven builds the project, JUnit 5 runs the tests, and JaCoCo measures coverage. The web client is React and TypeScript and talks to the backend through the REST API. The Android application is Kotlin and Jetpack Compose, with a standalone local-first Room database. Next, we’ll follow the application architecture and testing strategy.” TAKEAWAY: Java / Spring Boot is the connected backend core. TRANSITION: “Next, we follow the application architecture and testing strategy.”</div>
</section></div>'''
]

text=html_path.read_text()
for i,block in enumerate(slides,1):
    marker=f"<!-- ================= SLIDE {i:02d} ·"
    start=text.find(marker)
    if start<0: raise RuntimeError(f"Missing old slide marker {i}")
    nxt=text.find("<!-- ================= SLIDE ",start+len(marker))
    if nxt<0: raise RuntimeError(f"Missing next slide marker after {i}")
    text=text[:start]+block+"\n\n"+text[nxt:]
text=text.replace("<title>Rafeek — رفيق · Startup Pitch Deck · DEPI Capstone</title>",
                  "<title>Rafeek — رفيق · DEPI Software Testing Capstone</title>")
text=text.replace("DEPI Software Testing Capstone 2026</title>","DEPI Software Testing Capstone</title>")
html_path.write_text(text)
print("Updated HTML opening slides 1–6.")

# Update presenter notes and the spoken script while retaining existing later-slide notes.
notes_path=pitch/"presenter-notes.md"
old_notes=notes_path.read_text()
start7=old_notes.find("## Slide 07")
later=old_notes[start7:] if start7>=0 else ""
notes_head="""# Rafeek — DEPI Presentation Presenter Notes

**DEPI Software Testing Track · Capstone · 20 slides**

Companion to rafeek-pitch-deck.html and rafeek-pitch-deck.pptx. Press **N** in the browser deck for speaker notes.

## Run of show

| # | Slide | Speaker | Time |
|---|---|---|---|
| 01 | Cover & introduction | Alaa Shehata | 0:30 |
| 02 | Team & supervision | Alaa Shehata | 1:15 |
| 03 | The problem | Alaa Shehata | 1:00 |
| 04 | The solution | Alaa Shehata | 1:00 |
| 05 | Core capabilities | Alaa Shehata | 1:00 |
| 06 | Technology stack | Mahmoud Hewidy | 1:00 |

Alaa opens on slides 1–5. Mahmoud takes slides 6–8; Ebrahim presents slides 9–10 and returns on slide 15; Mohamed presents slides 11–12 and slide 14; Mahmoud presents slides 17–18. Alaa returns on slides 13, 16, 19 and 20.

---

## Slide 01 — Cover & introduction

**Speaker:** Alaa Shehata · **Time:** 0:30

“Good morning. We are presenting Rafeek — رفيق — a bilingual daily-care documentation and continuity platform built as our DEPI Software Testing capstone. Rafeek means companion: the goal is to help caregivers keep everyday observations together, so important context is easier to review and hand over.”

**Takeaway:** Rafeek keeps daily care observations in one consistent record.

## Slide 02 — Team & supervision

**Speaker:** Alaa Shehata · **Time:** 1:15

“I’m Alaa Shehata, project lead. Ebrahim focused on the daily-notes backend and its validation and history contracts. Mahmoud built the React and TypeScript caregiver experience, including accessibility and RTL. Mohamed worked on authentication, security, care plans and audit logging. Our supervisor is Mina Yonan, and our training partner is GlobalKnowledge. Our official DEPI group code is ONL5_SWD6_S2.”

**Team contributions:** Alaa Shehata — project lead and maintainer; Ebrahim Ahmed — backend engineering; Mahmoud Hewidy — frontend engineering; Mohamed Hemdan — backend and security.

## Slide 03 — The problem

**Speaker:** Alaa Shehata · **Time:** 1:00

“Everyday care creates a continuous stream of small observations. But those details can be scattered across notes, messages and memory. When a caregiver hands over to someone else, context may be incomplete. And when entries are inconsistent or silently overwritten, it becomes difficult to reconstruct the history. We are not claiming a measured prevalence rate here; we are describing the documentation problem our system is designed to address.”

**Takeaway:** Fragmented records make continuity harder.

## Slide 04 — The solution

**Speaker:** Alaa Shehata · **Time:** 1:00

“Rafeek is built around one repeatable cycle. A caregiver records observations in structured fields and their own words. The original record is preserved, while corrections are appended and remain traceable. The caregiver can then retrieve a recipient’s history by date and review the changes. The goal is a clearer record for the next handover, while keeping the caregiver in control.”

**Takeaway:** One record, with a history that can be reviewed.

## Slide 05 — Core capabilities

**Speaker:** Alaa Shehata · **Time:** 1:00

“The core workflow is supported by six capabilities. Caregivers can capture the main daily observations, record in Arabic or English, and search a recipient-specific timeline. The original record is retained when corrections are added. Medication tracking is recorded as medication and intake events. Deterministic backend rules can surface safety cues for caregiver review; they are not a diagnosis or a substitute for clinical judgement.”

**Takeaway:** Rafeek connects capture, history and review.

## Slide 06 — Technology stack

**Speaker:** Mahmoud Hewidy · **Time:** 1:00

“The main backend is built with Java 21 and Spring Boot 3.3.4. Spring Security and JWT handle authentication; Spring Data JPA and Hibernate handle persistence; PostgreSQL stores the backend records, with Flyway managing schema changes. Maven builds the project, JUnit 5 runs the tests, and JaCoCo measures coverage. The web client is React and TypeScript and talks to the backend through the REST API. The Android application is Kotlin and Jetpack Compose, with a standalone local-first Room database. Next, we’ll follow the application architecture and testing strategy.”

**Takeaway:** Java / Spring Boot is the connected backend core.

**Transition:** “Next, we follow the daily-note experience and the guarantees that keep its history reliable.”

---

"""
notes_path.write_text(notes_head+later)

script_path=pitch/"speaking-script.md"
old_script=script_path.read_text()
slide7=old_script.find("### [SLIDE 7")
later_script=old_script[slide7:] if slide7>=0 else ""
script_head="""# Rafeek — DEPI Four-Speaker Presentation Script

**Software Testing Track · Capstone**

## Opening section — Alaa Shehata (slides 1–5)

### [SLIDE 1 — cover · 0:30]

Good morning. We are presenting Rafeek — رفيق — a bilingual daily-care documentation and continuity platform built as our DEPI Software Testing capstone.

Rafeek means companion: the goal is to help caregivers keep everyday observations together, so important context is easier to review and hand over.

### [SLIDE 2 — team & supervision · 1:15]

I’m Alaa Shehata, project lead. Ebrahim focused on the daily-notes backend and its validation and history contracts. Mahmoud built the React and TypeScript caregiver experience, including accessibility and RTL. Mohamed worked on authentication, security, care plans and audit logging.

Our supervisor is Mina Yonan, and our training partner is GlobalKnowledge. Our official DEPI group code is ONL5_SWD6_S2.

### [SLIDE 3 — the problem · 1:00]

Everyday care creates a continuous stream of small observations. But those details can be scattered across notes, messages and memory. When a caregiver hands over to someone else, context may be incomplete. And when entries are inconsistent or silently overwritten, it becomes difficult to reconstruct the history.

We are not claiming a measured prevalence rate here; we are describing the documentation problem our system is designed to address.

### [SLIDE 4 — the solution · 1:00]

Rafeek is built around one repeatable cycle. A caregiver records observations in structured fields and their own words. The original record is preserved, while corrections are appended and remain traceable. The caregiver can then retrieve a recipient’s history by date and review the changes.

The goal is a clearer record for the next handover, while keeping the caregiver in control.

### [SLIDE 5 — core capabilities · 1:00]

The core workflow is supported by six capabilities. Caregivers can capture the main daily observations, record in Arabic or English, and search a recipient-specific timeline. The original record is retained when corrections are added. Medication tracking is recorded as medication and intake events.

Deterministic backend rules can surface safety cues for caregiver review; they are not a diagnosis or a substitute for clinical judgement.

## ACT II — MAHMOUD HEWIDY: TECHNOLOGY, ARCHITECTURE AND TESTING (slides 6–8)

### [SLIDE 6 — technology stack · 1:00]

**MAHMOUD:** “The main backend is built with Java 21 and Spring Boot 3.3.4. Spring Security and JWT handle authentication; Spring Data JPA and Hibernate handle persistence; PostgreSQL stores the backend records, with Flyway managing schema changes. Maven builds the project, JUnit 5 runs the tests, and JaCoCo measures coverage.

The web client is React and TypeScript and talks to the backend through the REST API. The Android application is Kotlin and Jetpack Compose, with a standalone local-first Room database.

Next, we’ll follow the application architecture and testing strategy.

---

"""
script_path.write_text(script_head+later_script)
print("Updated presenter notes and speaking script.")
