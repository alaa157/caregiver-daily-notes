from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
PITCH = ROOT / "docs" / "pitch"
HTML = PITCH / "rafeek-pitch-deck.html"

slides = [
r'''<!-- ================= SLIDE 07 · APPLICATION ARCHITECTURE ================= -->
<div class="frame" id="f7"><section class="slide" data-speaker="Mahmoud Hewidy" data-time="1:00">
  <div class="pad">
    <div class="kicker">Application architecture</div>
    <h1 class="head" style="font-size:68px">One connected path. <em>One standalone client.</em></h1>
    <p class="sub">The live product walkthrough follows the connected web path.</p>
    <div style="display:grid;grid-template-columns:1.9fr .95fr;gap:28px;margin-top:52px">
      <div class="card" style="padding:34px 38px;background:var(--soft)">
        <div style="font-size:16px;color:var(--pine);font-weight:900;letter-spacing:.14em">CONNECTED WEB APPLICATION</div>
        <div style="display:flex;align-items:center;gap:18px;margin-top:42px">
          <div class="card" style="flex:1;text-align:center;padding:26px 18px"><div style="font-size:15px;color:var(--clay);font-weight:900">WEB CLIENT</div><h3 style="font-size:30px;margin-top:14px">React 18</h3><p style="font-size:19px;color:var(--muted)">TypeScript</p></div>
          <div style="font-size:38px;color:var(--clay)">→</div>
          <div class="card" style="flex:1;text-align:center;padding:26px 18px"><div style="font-size:15px;color:var(--clay);font-weight:900">API</div><h3 style="font-size:30px;margin-top:14px">REST</h3><p style="font-size:19px;color:var(--muted)">HTTPS · JWT</p></div>
          <div style="font-size:38px;color:var(--clay)">→</div>
          <div class="card" style="flex:1;text-align:center;padding:26px 18px"><div style="font-size:15px;color:var(--clay);font-weight:900">BACKEND</div><h3 style="font-size:30px;margin-top:14px">Java 21</h3><p style="font-size:19px;color:var(--muted)">Spring Boot</p></div>
        </div>
        <div style="text-align:center;margin-top:20px;font-size:28px;color:var(--pine)">↓</div>
        <div class="card" style="margin:0 auto;width:42%;text-align:center;padding:18px 20px;background:var(--pine);color:white;border-color:var(--pine)"><h3 style="font-size:26px;color:white">PostgreSQL</h3><p style="font-size:17px;color:#DCE5D6">Persistent records</p></div>
        <p style="font-size:18px;color:var(--muted);margin-top:28px;text-align:center">Validation · ownership · rules · audit · persistence</p>
      </div>
      <div class="card" style="padding:34px 34px;background:#fff">
        <div style="font-size:16px;color:var(--clay);font-weight:900;letter-spacing:.14em">STANDALONE ANDROID</div>
        <h3 style="font-size:31px;margin-top:38px">Kotlin</h3>
        <h3 style="font-size:26px">Jetpack Compose</h3>
        <div style="height:1px;background:var(--border);margin:28px 0"></div>
        <p style="font-size:22px;color:var(--muted)">Room · local-first storage</p>
        <p style="font-size:18px;color:var(--muted);margin-top:28px">Independent from the connected web backend.</p>
      </div>
    </div>
  </div>
  <div class="foot"><div class="brand"><img src="../brand/the-gather/logo-horizontal-en.svg" alt="Rafeek"></div><div class="meta"><span class="spk">Mahmoud Hewidy</span><span>Architecture</span><span class="num">07 / 20</span></div></div>
  <div class="notes">APPLICATION ARCHITECTURE — 1:00. React / TypeScript → REST API → Java 21 / Spring Boot → PostgreSQL. Authentication, validation, ownership, business rules and persistence run through the connected web backend. Android is a separate local-first Kotlin / Jetpack Compose / Room application.</div>
</section></div>''',
r'''<!-- ================= SLIDE 08 · TESTING STRATEGY ================= -->
<div class="frame" id="f8"><section class="slide soft" data-speaker="Mahmoud Hewidy" data-time="1:15">
  <div class="pad">
    <div class="kicker">Testing approach</div>
    <h1 class="head" style="font-size:72px">Start with risk. <em>Verify at every layer.</em></h1>
    <p class="sub">We test not only whether a feature works, but whether its important guarantees hold.</p>
    <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin-top:52px">
      <div class="card" style="height:260px"><div style="font-size:20px;color:var(--clay);font-weight:900">01</div><div style="font-size:15px;color:var(--pine);font-weight:900;letter-spacing:.08em;margin-top:18px">UNIT · JUNIT 5</div><h3 style="font-size:31px;margin-top:14px">Logic</h3><p style="font-size:20px;color:var(--muted);margin-top:14px">Deterministic rules, edge cases and expected outcomes.</p></div>
      <div class="card" style="height:260px"><div style="font-size:20px;color:var(--clay);font-weight:900">02</div><div style="font-size:15px;color:var(--pine);font-weight:900;letter-spacing:.08em;margin-top:18px">INTEGRATION · JUNIT</div><h3 style="font-size:31px;margin-top:14px">Persistence</h3><p style="font-size:20px;color:var(--muted);margin-top:14px">Spring context, repositories, migrations and database behaviour.</p></div>
      <div class="card" style="height:260px"><div style="font-size:20px;color:var(--clay);font-weight:900">03</div><div style="font-size:15px;color:var(--pine);font-weight:900;letter-spacing:.08em;margin-top:18px">API · POSTMAN</div><h3 style="font-size:31px;margin-top:14px">Contracts</h3><p style="font-size:20px;color:var(--muted);margin-top:14px">HTTP status, validation, authentication and ownership.</p></div>
      <div class="card" style="height:260px"><div style="font-size:20px;color:var(--clay);font-weight:900">04</div><div style="font-size:15px;color:var(--pine);font-weight:900;letter-spacing:.08em;margin-top:18px">BROWSER · SELENIUM</div><h3 style="font-size:31px;margin-top:14px">User journey</h3><p style="font-size:20px;color:var(--muted);margin-top:14px">Visible workflows, language direction and responsive layouts.</p></div>
    </div>
    <div class="strip" style="margin-top:34px;text-align:center"><b>Risk targets:</b> silent edits · cross-caregiver access · duplicate writes · unsafe or missing safety cues</div>
  </div>
  <div class="foot"><div class="brand"><img src="../brand/the-gather/logo-horizontal-en.svg" alt="Rafeek"></div><div class="meta"><span class="spk">Mahmoud Hewidy</span><span>Testing approach</span><span class="num">08 / 20</span></div></div>
  <div class="notes">TESTING STRATEGY — 1:15. Mahmoud explains the risk-led approach: cross-caregiver access, duplicate writes, preserving original notes, persistence, deterministic safety cues and bilingual/responsive workflows. Map risks to JUnit logic, JUnit integration, Postman and Selenium. Hand over to Ebrahim.</div>
</section></div>''',
r'''<!-- ================= SLIDE 09 · JAVA CLASS DIAGRAM AND OOP ================= -->
<div class="frame" id="f9"><section class="slide" data-speaker="Ebrahim Ahmed" data-time="1:30">
  <div class="pad">
    <div class="kicker">Java class diagram</div>
    <h1 class="head" style="font-size:68px">The classes behind <em>one daily note.</em></h1>
    <p class="sub">A high-level map of responsibilities, relationships and object-oriented design.</p>
    <img src="assets/backend-class-diagram.png" alt="Rafeek Java backend class diagram showing controller, service, repository, audit, entities and OOP relationships" style="position:absolute;left:50px;top:250px;width:1120px;height:auto">
    <div class="card" style="position:absolute;right:92px;top:252px;width:490px;height:565px;padding:30px;background:var(--soft)">
      <div style="font-size:16px;color:var(--pine);font-weight:900;letter-spacing:.12em">FOLLOW ONE REQUEST</div>
      <div style="margin-top:24px"><b style="color:var(--clay)">CONTROLLER</b><p style="font-size:20px;color:var(--muted);margin-top:5px">Receives the REST request.</p></div>
      <div style="margin-top:20px"><b style="color:var(--clay)">SERVICE</b><p style="font-size:20px;color:var(--muted);margin-top:5px">Applies identity, validation and ownership rules.</p></div>
      <div style="margin-top:20px"><b style="color:var(--clay)">REPOSITORY</b><p style="font-size:20px;color:var(--muted);margin-top:5px">Reads and saves the note.</p></div>
      <div style="margin-top:20px"><b style="color:var(--clay)">AUDIT SERVICE</b><p style="font-size:20px;color:var(--muted);margin-top:5px">Records the event with the successful change.</p></div>
      <div style="height:1px;background:var(--border);margin:20px 0"></div>
      <b style="font-size:17px;color:var(--pine)">THREE OOP IDEAS</b>
      <p style="font-size:18px;color:var(--muted);margin-top:10px"><b>Encapsulation:</b> entity state stays controlled.</p>
      <p style="font-size:18px;color:var(--muted);margin-top:7px"><b>Inheritance:</b> DailyNote reuses shared observation fields.</p>
      <p style="font-size:18px;color:var(--muted);margin-top:7px"><b>Abstraction:</b> the repository interface hides database details.</p>
    </div>
  </div>
  <div class="foot"><div class="brand"><img src="../brand/the-gather/logo-horizontal-en.svg" alt="Rafeek"></div><div class="meta"><span class="spk">Ebrahim Ahmed</span><span>Java / OOP overview</span><span class="num">09 / 20</span></div></div>
  <div class="notes">JAVA CLASS DIAGRAM — 1:30. Ebrahim gives an overview, not a code walkthrough. Follow NoteController → DailyNoteService → DailyNoteRepository → DailyNote. Explain that AuditService records an AuditEvent as part of the successful write. Caregiver owns recipients; daily notes are associated with caregiver and recipient. Explain encapsulation (controlled entity state), inheritance (DailyNote reuses ObservationColumns), and abstraction (the repository interface hides database details). No IDE or source-code display.</div>
</section></div>''',

r'''<!-- ================= SLIDE 10 · END-TO-END SYSTEM FLOW ================= -->
<div class="frame" id="f10"><section class="slide soft" data-speaker="Ebrahim Ahmed" data-time="2:30">
  <div class="pad">
    <div class="kicker">How the system protects a daily note</div>
    <h1 class="head" style="font-size:68px">From caregiver action to <em>a reliable record.</em></h1>
    <p class="sub">The full path connects the web client, backend responsibilities, database and audit history.</p>
    <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:42px">
      <div class="card" style="height:205px;padding:24px"><div style="font-size:18px;color:var(--clay);font-weight:900">01</div><h3 style="font-size:25px;margin-top:14px">Web request</h3><p style="font-size:19px;line-height:1.35;color:var(--muted);margin-top:10px">React sends the caregiver's note through the REST API.</p></div>
      <div class="card" style="height:205px;padding:24px"><div style="font-size:18px;color:var(--clay);font-weight:900">02</div><h3 style="font-size:25px;margin-top:14px">Identity</h3><p style="font-size:19px;line-height:1.35;color:var(--muted);margin-top:10px">The signed-in caregiver is established by authentication.</p></div>
      <div class="card" style="height:205px;padding:24px"><div style="font-size:18px;color:var(--clay);font-weight:900">03</div><h3 style="font-size:25px;margin-top:14px">Validation &amp; ownership</h3><p style="font-size:19px;line-height:1.35;color:var(--muted);margin-top:10px">The request and recipient relationship are checked.</p></div>
      <div class="card" style="height:205px;padding:24px"><div style="font-size:18px;color:var(--clay);font-weight:900">04</div><h3 style="font-size:25px;margin-top:14px">Save &amp; audit</h3><p style="font-size:19px;line-height:1.35;color:var(--muted);margin-top:10px">The note and its audit event are committed together.</p></div>
      <div class="card" style="height:205px;padding:24px"><div style="font-size:18px;color:var(--clay);font-weight:900">05</div><h3 style="font-size:25px;margin-top:14px">Safe retry</h3><p style="font-size:19px;line-height:1.35;color:var(--muted);margin-top:10px">A matching retry returns the saved result, not a duplicate.</p></div>
      <div class="card" style="height:205px;padding:24px;background:var(--soft)"><div style="font-size:18px;color:var(--clay);font-weight:900">06</div><h3 style="font-size:25px;margin-top:14px">Traceable correction</h3><p style="font-size:19px;line-height:1.35;color:var(--muted);margin-top:10px">A later correction is separate; the original remains intact.</p></div>
    </div>
    <div class="strip" style="margin-top:24px;text-align:center"><b>Web:</b> React → REST API → Java / Spring Boot → PostgreSQL &nbsp; · &nbsp; <b>Android:</b> standalone Kotlin / Room app</div>
  </div>
  <div class="foot"><div class="brand"><img src="../brand/the-gather/logo-horizontal-en.svg" alt="Rafeek"></div><div class="meta"><span class="spk">Ebrahim Ahmed</span><span>System workflow</span><span class="num">10 / 20</span></div></div>
  <div class="notes">SYSTEM FLOW — 2:30. Ebrahim explains the complete connected web path: React client → REST API → authentication/controller → DailyNoteService → DailyNoteRepository → PostgreSQL. The service validates the request and date, uses the authenticated caregiver identity, checks recipient ownership, handles matching retries safely, and writes the note and audit event in one transaction. A correction is a separate append-only history entry. Android is a standalone local-first Kotlin / Room app, not a second connected client to this backend. Explain the system responsibilities, not source code or method bodies.</div>
</section></div>''',

r'''<!-- ================= SLIDE 11 · DATABASE OVERVIEW ================= -->
<div class="frame" id="f11"><section class="slide" data-speaker="Mohamed Hemdan" data-time="0:45">
  <div class="pad">
    <div class="kicker">Database overview</div>
    <h1 class="head" style="font-size:72px">PostgreSQL stores <em>the connected record.</em></h1>
    <p class="sub">The persistence layer protects ownership, history and consistency.</p>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:48px">
      <div class="card" style="height:190px"><div style="font-size:18px;color:var(--clay);font-weight:900">01</div><h3 style="font-size:30px;margin-top:12px">PostgreSQL</h3><p style="font-size:21px;color:var(--muted);margin-top:8px">Relational storage for caregivers, recipients, notes and related records.</p></div>
      <div class="card" style="height:190px"><div style="font-size:18px;color:var(--clay);font-weight:900">02</div><h3 style="font-size:30px;margin-top:12px">JPA / Hibernate</h3><p style="font-size:21px;color:var(--muted);margin-top:8px">Maps Java entities to relational tables and manages persistence.</p></div>
      <div class="card" style="height:190px"><div style="font-size:18px;color:var(--clay);font-weight:900">03</div><h3 style="font-size:30px;margin-top:12px">Flyway migrations</h3><p style="font-size:21px;color:var(--muted);margin-top:8px">Versioned schema changes that can be applied and reviewed consistently.</p></div>
      <div class="card" style="height:190px"><div style="font-size:18px;color:var(--clay);font-weight:900">04</div><h3 style="font-size:30px;margin-top:12px">Data integrity</h3><p style="font-size:21px;color:var(--muted);margin-top:8px">Keys, constraints and transactions protect related records.</p></div>
    </div>
    <div class="strip" style="margin-top:34px;text-align:center"><b>12 tables</b> in the full Flyway schema. The next slide presents the 9 core tables.</div>
  </div>
  <div class="foot"><div class="brand"><img src="../brand/the-gather/logo-horizontal-en.svg" alt="Rafeek"></div><div class="meta"><span class="spk">Mohamed Hemdan</span><span>Database</span><span class="num">11 / 20</span></div></div>
  <div class="notes">DATABASE OVERVIEW — 0:45. Mohamed explains PostgreSQL, JPA/Hibernate, Flyway, constraints and transactions. Full backend schema: 12 tables.</div>
</section></div>''',
r'''<!-- ================= SLIDE 12 · DATABASE ERD ================= -->
<div class="frame" id="f12"><section class="slide" data-speaker="Mohamed Hemdan" data-time="1:15">
  <div class="pad">
    <div class="kicker">PostgreSQL entity relationships</div>
    <h1 class="head" style="font-size:68px">Nine core tables. <em>One connected data model.</em></h1>
    <p class="sub">A simplified view of the backend Flyway schema — supporting tables are omitted for readability.</p>
    <img src="assets/backend-postgresql-erd.png" alt="Rafeek PostgreSQL entity relationship diagram" style="position:absolute;left:65px;top:246px;width:1280px;height:auto">
    <div class="card" style="position:absolute;right:105px;top:255px;width:420px;height:560px;padding:32px;background:var(--soft)">
      <div style="font-size:16px;color:var(--pine);font-weight:900;letter-spacing:.14em">FOLLOW THE LINKS</div>
      <div style="margin-top:34px"><b style="color:var(--clay)">CAREGIVER</b><p style="font-size:21px;color:var(--muted);margin-top:6px">Owns recipients and their records.</p></div>
      <div style="margin-top:28px"><b style="color:var(--clay)">DAILY NOTES</b><p style="font-size:21px;color:var(--muted);margin-top:6px">One note per recipient per date.</p></div>
      <div style="margin-top:28px"><b style="color:var(--clay)">CORRECTIONS</b><p style="font-size:21px;color:var(--muted);margin-top:6px">Append-only batches and events preserve history.</p></div>
      <div style="margin-top:28px"><b style="color:var(--clay)">MEDICATIONS</b><p style="font-size:21px;color:var(--muted);margin-top:6px">Intake events link to medication and recipient.</p></div>
      <p style="font-size:17px;color:var(--muted);margin-top:32px">3 supporting tables not shown · 12 total</p>
    </div>
  </div>
  <div class="foot"><div class="brand"><img src="../brand/the-gather/logo-horizontal-en.svg" alt="Rafeek"></div><div class="meta"><span class="spk">Mohamed Hemdan</span><span>Database ERD</span><span class="num">12 / 20</span></div></div>
  <div class="notes">POSTGRESQL ERD — 1:15. Ebrahim follows caregiver → recipient → daily notes, correction batches/events, care plans and medications/intake events. The diagram shows nine core tables; three supporting tables are omitted for readability.</div>
</section></div>''',
r'''<!-- ================= SLIDE 13 · QUALITY RESULTS ================= -->
<div class="frame" id="f13"><section class="slide dark" data-speaker="Mohamed Hemdan" data-time="1:30">
  <div class="pad" style="padding-top:72px">
    <div class="kicker">Quality · Evidence</div>
    <h1 class="head" style="font-size:72px;color:#fff">Measured quality. <em>Documented evidence.</em></h1>
    <p class="sub">Executed test results and measured backend coverage.</p>
    <div style="display:grid;grid-template-columns:1fr 1fr;grid-template-rows:250px 250px;gap:22px 24px;margin-top:38px">
      <div class="card" style="padding:28px 32px;background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.18)">
        <div style="display:flex;justify-content:space-between;align-items:center"><div style="font-size:18px;color:var(--clay-light);font-weight:900;letter-spacing:.08em">BACKEND · JUNIT</div><div style="font-size:14px;font-weight:900;color:var(--clay-light);border:1px solid rgba(224,160,140,.45);border-radius:20px;padding:7px 13px">EXECUTED · PASSING</div></div>
        <div style="font-size:72px;line-height:1;font-weight:900;color:#fff;margin-top:18px">700 / 700</div>
        <div style="font-size:22px;color:#DCE5D6;font-weight:700;margin-top:10px">JUnit tests passed</div>
        <div style="font-size:18px;color:#C3CFC5;margin-top:12px">0 failures · 0 errors · JUnit 5 + Spring Boot Test</div>
      </div>
      <div class="card" style="padding:28px 32px;background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.18)">
        <div style="font-size:18px;color:var(--clay-light);font-weight:900;letter-spacing:.08em">JaCoCo · BACKEND COVERAGE</div>
        <div style="display:grid;grid-template-columns:230px 1fr;gap:25px;align-items:center;margin-top:23px">
          <div><div style="font-size:68px;line-height:1;font-weight:900;color:#fff">93.2%</div><div style="font-size:17px;color:#DCE5D6;font-weight:800;margin-top:8px">LINE COVERAGE</div></div>
          <div style="display:grid;grid-template-columns:1fr 1fr;row-gap:20px;column-gap:16px;font-size:18px;color:#DCE5D6"><div>INSTRUCTION<br><b style="font-size:23px;color:#fff">92.5%</b></div><div>BRANCH<br><b style="font-size:23px;color:#fff">76.5%</b></div><div>METHOD<br><b style="font-size:23px;color:#fff">93.8%</b></div><div>CLASS<br><b style="font-size:23px;color:#fff">99.5%</b></div></div>
        </div>
      </div>
      <div class="card" style="padding:28px 32px;background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.18)">
        <div style="display:flex;justify-content:space-between;align-items:center"><div style="font-size:18px;color:var(--clay-light);font-weight:900;letter-spacing:.08em">API · POSTMAN</div><div style="font-size:14px;font-weight:900;color:var(--clay-light);border:1px solid rgba(224,160,140,.45);border-radius:20px;padding:7px 13px">EXECUTED · PASSING</div></div>
        <div style="font-size:72px;line-height:1;font-weight:900;color:#fff;margin-top:18px">95 / 95</div>
        <div style="font-size:22px;color:#DCE5D6;font-weight:700;margin-top:10px">API requests passed</div>
        <div style="font-size:18px;color:#C3CFC5;margin-top:12px">95 test scripts · 129 assertions · 0 failures</div>
      </div>
      <div class="card" style="padding:28px 32px;background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.18)">
        <div style="display:flex;justify-content:space-between;align-items:center"><div style="font-size:18px;color:var(--clay-light);font-weight:900;letter-spacing:.08em">BROWSER · SELENIUM</div><div style="font-size:14px;font-weight:900;color:#DCE5D6;border:1px solid rgba(195,207,197,.4);border-radius:20px;padding:7px 13px">PINNED REVISION</div></div>
        <div style="display:flex;align-items:baseline;gap:22px;margin-top:18px"><div style="font-size:72px;line-height:1;font-weight:900;color:#fff">216</div><div style="font-size:23px;color:#DCE5D6;font-weight:700">passed · 8 profiles</div></div>
        <div style="font-size:18px;line-height:1.35;color:#C3CFC5;margin-top:18px">Historical Task 9 run on a pinned earlier revision — not current-branch evidence.</div>
      </div>
    </div>
    <div style="font-size:17px;line-height:1.35;color:#C3CFC5;margin-top:22px"><b style="color:var(--clay-light)">EVIDENCE SCOPE:</b> JUnit and Postman are passing snapshots; JaCoCo is a separate coverage report; Selenium remains tied to a pinned earlier revision.</div>
  </div>
  <div class="foot"><div class="brand"><img src="../brand/the-gather/logo-white.svg" alt="Rafeek"></div><div class="meta"><span class="spk">Mohamed Hemdan</span><span>Quality evidence</span><span class="num">13 / 20</span></div></div>
  <div class="notes">QUALITY RESULTS — 1:30. Mohamed explains the 700/700 backend JUnit result, JaCoCo metrics, expanded Postman CI result (95 requests / 129 assertions) and the Selenium pinned-revision caveat. Connect the 700 accumulated backend regression tests to the test-first mindset learned in the DEPI initiative classes. Do not double-count live JUnit examples.</div>
</section></div>''',
r'''<!-- ================= SLIDE 14 · JUNIT LOGIC LIVE ================= -->
<div class="frame" id="f14"><section class="slide dark" data-speaker="Mohamed Hemdan" data-time="1:45">
  <div class="pad" style="padding-top:100px">
    <div class="kicker">Live demonstration 01 · JUnit 5</div>
    <h1 class="head" style="font-size:82px;color:#fff">Logic testing.</h1>
    <p class="sub">A focused test of deterministic backend rules.</p>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:32px;margin-top:70px">
      <div class="card" style="background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.18);padding:36px"><div style="color:var(--clay-light);font-weight:900;font-size:16px">LIVE HANDOFF</div><h3 style="font-size:34px;color:#fff;margin-top:20px">Run the prepared JUnit scenario</h3><p style="font-size:23px;color:#C3CFC5;margin-top:18px">Show the execution summary and passing result; keep source files closed.</p></div>
      <div class="card" style="padding:36px"><div style="color:var(--pine);font-weight:900;font-size:16px">WHAT TO WATCH</div><h3 style="font-size:34px;margin-top:20px">Expected behaviour</h3><p style="font-size:23px;color:var(--muted);margin-top:18px">Threshold boundaries, distinct dates, explicit versus missing values, and the test result.</p></div>
    </div>
    <p style="font-size:20px;color:#C3CFC5;margin-top:50px">Presenter: Mohamed Hemdan · no source code is embedded in this slide.</p>
  </div>
  <div class="foot"><div class="brand"><img src="../brand/the-gather/logo-white.svg" alt="Rafeek"></div><div class="meta"><span class="spk">Mohamed Hemdan</span><span>JUnit logic</span><span class="num">14 / 20</span></div></div>
  <div class="notes">JUNIT LOGIC — 1:45. Mohamed runs the prepared logic-test scenario and shows the passing summary. Explain the boundary values, distinct dates and missing-versus-explicit inputs as expected behaviours only; these are configured rules, not clinical validation.</div>
</section></div>''',
r'''<!-- ================= SLIDE 15 · JUNIT INTEGRATION LIVE ================= -->
<div class="frame" id="f15"><section class="slide dark" data-speaker="Ebrahim Ahmed" data-time="1:45">
  <div class="pad" style="padding-top:100px">
    <div class="kicker">Live demonstration 02 · JUnit integration</div>
    <h1 class="head" style="font-size:82px;color:#fff">Database integration.</h1>
    <p class="sub">Show that saved medication details remain correct when retrieved.</p>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:32px;margin-top:70px">
      <div class="card" style="background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.18);padding:36px"><div style="color:var(--clay-light);font-weight:900;font-size:16px">LIVE HANDOFF</div><h3 style="font-size:34px;color:#fff;margin-top:20px">Run the prepared integration test</h3><p style="font-size:23px;color:#C3CFC5;margin-top:18px">Show only the execution summary and passing result.</p></div>
      <div class="card" style="padding:36px"><div style="color:var(--pine);font-weight:900;font-size:16px">WHAT TO WATCH</div><h3 style="font-size:34px;margin-top:20px">Saved data is retained</h3><p style="font-size:23px;color:var(--muted);margin-top:18px">The saved event retains its caregiver, recipient, medication, intake status, verification status and time.</p></div>
    </div>
    <p style="font-size:20px;color:#C3CFC5;margin-top:50px">Presenter: Ebrahim Ahmed · isolated test data only.</p>
  </div>
  <div class="foot"><div class="brand"><img src="../brand/the-gather/logo-white.svg" alt="Rafeek"></div><div class="meta"><span class="spk">Ebrahim Ahmed</span><span>JUnit integration</span><span class="num">15 / 20</span></div></div>
  <div class="notes">JUNIT DATABASE INTEGRATION — 1:45. Ebrahim runs the prepared integration scenario and shows the passing summary. Explain only the outcome: the saved event retains the correct caregiver, recipient, medication, intake status, verification status and time. Do not open or explain source code.</div>
</section></div>''',
r'''<!-- ================= SLIDE 16 · POSTMAN LIVE ================= -->
<div class="frame" id="f16"><section class="slide dark" data-speaker="Alaa Shehata" data-time="2:15">
  <div class="pad" style="padding-top:100px">
    <div class="kicker">Live demonstration 03 · API · Postman</div>
    <h1 class="head" style="font-size:82px;color:#fff">API testing with Postman.</h1>
    <p class="sub">Run three selected requests in Postman's desktop Collection Runner.</p>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:32px;margin-top:70px">
      <div class="card" style="background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.18);padding:36px"><div style="color:var(--clay-light);font-weight:900;font-size:16px">LIVE HANDOFF</div><h3 style="font-size:34px;color:#fff;margin-top:20px">Three requests, in order</h3><p style="font-size:23px;color:#C3CFC5;margin-top:18px">Register caregiver A → Create recipient → reject blank name.</p></div>
      <div class="card" style="padding:36px"><div style="color:var(--pine);font-weight:900;font-size:16px">EXPECTED RESULTS</div><h3 style="font-size:34px;margin-top:20px">201 · 201 · 422</h3><p style="font-size:23px;color:var(--muted);margin-top:18px">Registration returns a token; recipient is ACTIVE; blank name is rejected.</p></div>
    </div>
    <p style="font-size:20px;color:#C3CFC5;margin-top:50px">Presenter: Alaa Shehata · synthetic data and a disposable database only.</p>
  </div>
  <div class="foot"><div class="brand"><img src="../brand/the-gather/logo-white.svg" alt="Rafeek"></div><div class="meta"><span class="spk">Alaa Shehata</span><span>Postman API</span><span class="num">16 / 20</span></div></div>
  <div class="notes">POSTMAN API — 2:15. Alaa uses desktop Collection Runner, not Newman. Select only three requests in order: Register caregiver A (201; saves the JWT token), Create recipient (201; ACTIVE recipient), and Create recipient - blank name rejected (422 expected). Set baseUrl to the backend origin without /api; request URLs append /api. Use synthetic data and a disposable database. The 95-request / 129-assertion Newman CI result is separate from this live three-request demonstration.</div>
</section></div>''',
r'''<!-- ================= SLIDE 17 · SELENIUM LIVE ================= -->
<div class="frame" id="f17"><section class="slide dark" data-speaker="Mahmoud Hewidy" data-time="2:00">
  <div class="pad" style="padding-top:100px">
    <div class="kicker">Live demonstration 04 · Browser · Selenium</div>
    <h1 class="head" style="font-size:82px;color:#fff">Browser testing with Selenium.</h1>
    <p class="sub">Move from API contracts to the caregiver's visible experience.</p>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:32px;margin-top:70px">
      <div class="card" style="background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.18);padding:36px"><div style="color:var(--clay-light);font-weight:900;font-size:16px">LIVE HANDOFF</div><h3 style="font-size:34px;color:#fff;margin-top:20px">Run one browser scenario</h3><p style="font-size:23px;color:#C3CFC5;margin-top:18px">Launch the Java Selenium test and follow the browser as it performs the workflow.</p></div>
      <div class="card" style="padding:36px"><div style="color:var(--pine);font-weight:900;font-size:16px">WHAT TO WATCH</div><h3 style="font-size:34px;margin-top:20px">Visible behaviour</h3><p style="font-size:23px;color:var(--muted);margin-top:18px">The browser journey, language and viewport profile, and final JUnit/Surefire result.</p></div>
    </div>
    <div class="strip" style="margin-top:36px;background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.18);color:#C3CFC5"><b style="color:#fff">Evidence note:</b> the recorded 216 executions are tied to a pinned earlier Task 9 revision.</div>
  </div>
  <div class="foot"><div class="brand"><img src="../brand/the-gather/logo-white.svg" alt="Rafeek"></div><div class="meta"><span class="spk">Mahmoud Hewidy</span><span>Selenium</span><span class="num">17 / 20</span></div></div>
  <div class="notes">SELENIUM — 2:00. Mahmoud demonstrates MT-14 lost-confirmation retry. Suite: 27 scenarios, English/Arabic, four viewport widths. Historical 216 executions belong to pinned revision 30b01f08…, not current branch.</div>
</section></div>''',
r'''<!-- ================= SLIDE 18 · DEFECT REGISTER & MANUAL TEST ================= -->
<div class="frame" id="f18"><section class="slide" data-speaker="Mahmoud Hewidy" data-time="2:00">
  <div class="pad">
    <div class="kicker">Defect register & report</div>
    <h1 class="head" style="font-size:68px">A test result becomes useful when <em>it is reproducible.</em></h1>
    <p class="sub">Use the formal report to show how issues were recorded, fixed and verified.</p>
    <div style="display:grid;grid-template-columns:300px 1fr;gap:24px;margin-top:34px;align-items:stretch">
      <div class="card" style="background:var(--pine);color:white;padding:28px;text-align:center;display:flex;flex-direction:column;justify-content:center;align-items:center">
        <div style="font-size:82px;font-weight:900;line-height:1">14</div>
        <div style="font-size:23px;font-weight:700;margin-top:12px;color:white">documented defects</div>
        <div style="font-size:17px;color:#DCE5D6;margin-top:14px">Current defect register</div>
      </div>
      <div class="card" style="padding:30px;background:var(--soft);display:flex;flex-direction:column;justify-content:center">
        <div style="font-size:16px;color:var(--clay);font-weight:900;letter-spacing:.1em">REPORT WALKTHROUGH · DEF-004</div>
        <h3 style="font-size:28px;line-height:1.2;margin-top:14px">Typed correction on a note with never-recorded fields</h3>
        <p style="font-size:18px;color:var(--muted);line-height:1.4;margin-top:13px">Historic issue: HTTP 500 when correcting a note with a Not recorded observation. Fixed with canonical defaults for null observation states; verified by 18/18 focused controller tests and the 700/700 backend suite.</p>
      </div>
    </div>
    <div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:24px">
      <div class="card" style="height:150px;padding:20px;display:flex;flex-direction:column;justify-content:space-between"><b style="font-size:19px;color:var(--clay)">01 · DOCUMENT</b><p style="font-size:18px;line-height:1.35;color:var(--muted)">Record the environment, severity, component and clear reproduction steps.</p></div>
      <div class="card" style="height:150px;padding:20px;display:flex;flex-direction:column;justify-content:space-between"><b style="font-size:19px;color:var(--clay)">02 · CAPTURE</b><p style="font-size:18px;line-height:1.35;color:var(--muted)">Keep expected versus actual behaviour and supporting evidence together.</p></div>
      <div class="card" style="height:150px;padding:20px;display:flex;flex-direction:column;justify-content:space-between"><b style="font-size:19px;color:var(--clay)">03 · TRACK</b><p style="font-size:18px;line-height:1.35;color:var(--muted)">Record the root cause, fix, verification and honest status.</p></div>
    </div>
    <div class="strip" style="margin-top:20px;text-align:center;padding:14px 20px"><b>Open:</b> docs/testing/rafeek-defects-report.pdf · <b>Register:</b> docs/pitch/assets/defect-register.csv</div>
  </div>
  <div class="foot"><div class="brand"><img src="../brand/the-gather/logo-horizontal-en.svg" alt="Rafeek"></div><div class="meta"><span class="spk">Mahmoud Hewidy</span><span>Defect report</span><span class="num">18 / 20</span></div></div>
  <div class="notes">DEFECT REPORT — 2:00. Mahmoud opens docs/testing/rafeek-defects-report.pdf. Fourteen findings: 12 fixed/verified, 2 closed with limitations recorded. Use DEF-004 as a historical example; do not stage the old HTTP 500 or claim an unrun manual retest.</div>
</section></div>''',
r'''<!-- ================= SLIDE 19 · WEB APP DEMO ================= -->
<div class="frame" id="f19"><section class="slide dark" data-speaker="Alaa Shehata" data-time="4:15">
  <div class="pad" style="padding-top:85px">
    <div class="kicker">Final live demonstration</div>
    <h1 class="head" style="font-size:70px;color:#fff">See the record move through <em>the real application.</em></h1>
    <p class="sub">Web client → REST API → Java backend → PostgreSQL</p>
    <div style="display:flex;align-items:center;gap:12px;margin-top:58px">
      <div class="card" style="flex:1;height:180px;padding:18px 12px;display:flex;flex-direction:column;justify-content:space-between;text-align:center;background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.18)"><div style="color:var(--clay-light);font-size:18px;font-weight:900;text-align:left">01</div><h3 style="font-size:24px;line-height:1.15;color:white;margin:0;min-height:64px;display:flex;align-items:center;justify-content:center">Sign in</h3></div>
      <div style="font-size:28px;color:var(--clay-light)">→</div>
      <div class="card" style="flex:1;height:180px;padding:18px 12px;display:flex;flex-direction:column;justify-content:space-between;text-align:center;background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.18)"><div style="color:var(--clay-light);font-size:18px;font-weight:900;text-align:left">02</div><h3 style="font-size:24px;line-height:1.15;color:white;margin:0;min-height:64px;display:flex;align-items:center;justify-content:center">Select recipient</h3></div>
      <div style="font-size:28px;color:var(--clay-light)">→</div>
      <div class="card" style="flex:1;height:180px;padding:18px 12px;display:flex;flex-direction:column;justify-content:space-between;text-align:center;background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.18)"><div style="color:var(--clay-light);font-size:18px;font-weight:900;text-align:left">03</div><h3 style="font-size:24px;line-height:1.15;color:white;margin:0;min-height:64px;display:flex;align-items:center;justify-content:center">Create note</h3></div>
      <div style="font-size:28px;color:var(--clay-light)">→</div>
      <div class="card" style="flex:1;height:180px;padding:18px 12px;display:flex;flex-direction:column;justify-content:space-between;text-align:center;background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.18)"><div style="color:var(--clay-light);font-size:18px;font-weight:900;text-align:left">04</div><h3 style="font-size:24px;line-height:1.15;color:white;margin:0;min-height:64px;display:flex;align-items:center;justify-content:center">Save &amp; retrieve</h3></div>
      <div style="font-size:28px;color:var(--clay-light)">→</div>
      <div class="card" style="flex:1;height:180px;padding:18px 12px;display:flex;flex-direction:column;justify-content:space-between;text-align:center;background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.18)"><div style="color:var(--clay-light);font-size:18px;font-weight:900;text-align:left">05</div><h3 style="font-size:24px;line-height:1.15;color:white;margin:0;min-height:64px;display:flex;align-items:center;justify-content:center">Add correction</h3></div>
      <div style="font-size:28px;color:var(--clay-light)">→</div>
      <div class="card" style="flex:1;height:180px;padding:18px 12px;display:flex;flex-direction:column;justify-content:space-between;text-align:center;background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.18)"><div style="color:var(--clay-light);font-size:18px;font-weight:900;text-align:left">06</div><h3 style="font-size:24px;line-height:1.15;color:white;margin:0;min-height:64px;display:flex;align-items:center;justify-content:center">Review history</h3></div>
    </div>
    <div class="card" style="display:grid;grid-template-columns:190px 1fr;align-items:center;gap:24px;margin-top:48px;padding:28px 36px;background:#F4F6F1">
      <div style="font-size:16px;color:var(--pine);font-weight:900;letter-spacing:.15em">THE PROOF</div>
      <p style="font-size:28px;line-height:1.25;color:var(--ink);font-weight:700;margin:0">The original note remains intact. The correction is separate, visible and traceable.</p>
    </div>
    <p style="font-size:19px;color:#C3CFC5;margin-top:24px;text-align:center">Synthetic accounts and data only · No external provider calls.</p>
  </div>
  <div class="foot"><div class="meta"><span class="spk">Alaa Shehata</span></div><div class="meta"><span>Rafeek · رفيق</span><span class="num">19 / 20</span></div></div>
  <div class="notes">WEB APPLICATION DEMO — 4:15. Alaa uses synthetic data: sign in, select recipient, create note, save/retrieve, add correction, reopen history and prove the original is intact while the correction appears separately. No external AI provider calls.</div>
</section></div>''',
r'''<!-- ================= SLIDE 20 · DEDICATED CLOSING ================= -->
<div class="frame" id="f20"><section class="slide dark" data-speaker="Alaa Shehata" data-time="0:30">
  <div style="position:absolute;inset:0;display:grid;grid-template-columns:54% 46%;height:100%;">
    <div style="background:#1D4635;padding:72px 66px;display:flex;flex-direction:column;">
      <img src="assets/logo-white.png" alt="Rafeek" style="width:245px;height:auto;object-fit:contain;align-self:flex-start">
      <div style="font-size:15px;letter-spacing:.14em;color:#E0A08C;font-weight:900;margin-top:90px">DEPI · SOFTWARE TESTING CAPSTONE</div>
      <h1 style="font-size:57px;line-height:1.06;color:#fff;font-weight:900;margin:32px 0 0">Care should never</h1>
      <h1 style="font-size:54px;line-height:1.06;color:#E0A08C;font-weight:900;margin:8px 0 0">get lost in the handover.</h1>
      <p style="font-size:24px;line-height:1.42;color:#DCE5D6;max-width:650px;margin-top:34px">Rafeek keeps daily observations clear, corrections traceable, and care teams connected through a shared record.</p>
      <div style="height:1px;background:#547564;margin-top:48px;width:100%"></div>
      <div style="font-size:24px;letter-spacing:.16em;color:#E0A08C;font-weight:900;margin-top:28px">THANK YOU</div>
      <div style="font-size:23px;color:#fff;margin-top:12px">Questions &amp; discussion</div>
      <div style="font-size:15px;color:#C3CFC5;font-weight:800;margin-top:auto;letter-spacing:.08em">RA FEEK · رفيق</div>
    </div>
    <div style="background-image:url('assets/closing-hero.png');background-size:cover;background-position:center center;"></div>
  </div>
  <div class="foot"><div class="meta"><span class="spk">Alaa Shehata</span><span>Thank you · Q&amp;A</span></div><div class="meta"><span>Rafeek · رفيق</span><span class="num">20 / 20</span></div></div>
  <div class="notes">CLOSING — 0:30. Alaa delivers the handover line, thanks the supervisor, training partner and team, and invites questions.</div>
</section></div>'''
]

def main():
    html = HTML.read_text(encoding="utf-8")
    marker = "<!-- ================= SLIDE 07"
    start = html.find(marker)
    end_marker = "\n</div></div>\n\n<div id=\"hud\">"
    end = html.find(end_marker, start)
    if start < 0 or end < 0:
        raise RuntimeError("Could not find continuation boundaries in the HTML deck.")
    prefix = html[:start]
    # Keep the approved first six slides visually unchanged; only correct the total count.
    prefix = prefix.replace(" / 15", " / 20").replace(" / 19", " / 20").replace("1 / 15", "1 / 20")
    continuation = "\n\n".join(slides).replace(" / 20", " / 20")
    result = prefix + continuation + html[end:]
    result = result.replace('<span id="counter">1 / 15</span>', '<span id="counter">1 / 20</span>')
    HTML.write_text(result, encoding="utf-8")
    count = result.count('<div class="frame" id="f')
    if count != 20:
        raise RuntimeError(f"Expected 20 HTML frames; found {count}")
    print(f"Updated {HTML} — preserved slides 1–6; replaced slides 7–20.")

if __name__ == "__main__":
    main()
