from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
PITCH = ROOT / "docs" / "pitch"
HTML = PITCH / "rafeek-pitch-deck.html"

slides = [
r'''<!-- ================= SLIDE 07 · APPLICATION ARCHITECTURE ================= -->
<div class="frame" id="f7"><section class="slide" data-speaker="Alaa Shehata" data-time="0:35">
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
  <div class="foot"><div class="brand"><img src="../brand/the-gather/logo-horizontal-en.svg" alt="Rafeek"></div><div class="meta"><span class="spk">Alaa Shehata</span><span>Architecture</span><span class="num">07 / 20</span></div></div>
  <div class="notes">ARCHITECTURE — 0:35. “This is the path we will follow in the live demo: the React web client sends a request through the REST API. The Java Spring Boot backend authenticates the caregiver, validates the request, applies the ownership and business rules, then reads or writes PostgreSQL. The Android app is a separate local-first application using Room; it is not the connected web client. For this presentation, keep your attention on the web-to-backend path.” TAKEAWAY: The connected web flow runs through the Java backend into PostgreSQL. TRANSITION: “Now let's look at the Java classes that make that boundary real.”</div>
</section></div>''',
r'''<!-- ================= SLIDE 08 · JAVA CLASS DIAGRAM ================= -->
<div class="frame" id="f8"><section class="slide" data-speaker="Ebrahim Ahmed" data-time="0:45">
  <div class="pad">
    <div class="kicker">Java class relationships</div>
    <h1 class="head" style="font-size:68px">The classes behind <em>one daily note.</em></h1>
    <p class="sub">A simplified backend view — explain the relationships, not every method.</p>
    <img src="assets/backend-class-diagram.png" alt="Rafeek backend Java class diagram" style="position:absolute;left:74px;top:258px;width:1230px;height:auto">
    <div class="card" style="position:absolute;right:105px;top:258px;width:455px;height:560px;padding:34px;background:var(--soft)">
      <div style="font-size:17px;color:var(--pine);font-weight:900;letter-spacing:.15em">THREE OOP IDEAS</div>
      <div style="margin-top:42px"><b style="color:var(--clay)">01 · ENCAPSULATION</b><p style="font-size:22px;color:var(--muted);margin-top:8px">Entity state stays controlled.</p></div>
      <div style="margin-top:38px"><b style="color:var(--clay)">02 · INHERITANCE</b><p style="font-size:22px;color:var(--muted);margin-top:8px">DailyNote reuses shared observation fields.</p></div>
      <div style="margin-top:38px"><b style="color:var(--clay)">03 · ABSTRACTION</b><p style="font-size:22px;color:var(--muted);margin-top:8px">The repository hides persistence details.</p></div>
      <p style="font-size:19px;color:var(--pine);font-weight:700;margin-top:42px">Controller → service → repository → entity</p>
    </div>
  </div>
  <div class="foot"><div class="brand"><img src="../brand/the-gather/logo-horizontal-en.svg" alt="Rafeek"></div><div class="meta"><span class="spk">Ebrahim Ahmed</span><span>Java / OOP</span><span class="num">08 / 20</span></div></div>
  <div class="notes">CLASS DIAGRAM — 0:45. “Start at the top: NoteController receives the request and delegates the work to DailyNoteService. The service coordinates the repositories and writes the audit event. DailyNoteRepository is an abstraction over persistence. The DailyNote entity is connected to its caregiver and recipient, and it inherits the shared observation fields from ObservationColumns. Those are the three familiar OOP ideas: encapsulation, inheritance and abstraction. This is an overview, not a tour of every class. Alaa will now open the most important class in the IDE.” TAKEAWAY: The service coordinates the domain work; the repository abstracts data access. TRANSITION: “Let's zoom in on DailyNoteService — outside the slide deck.”</div>
</section></div>''',
r'''<!-- ================= SLIDE 09 · DAILY NOTE SERVICE ================= -->
<div class="frame" id="f9"><section class="slide soft" data-speaker="Alaa Shehata" data-time="0:50">
  <div class="pad">
    <div class="kicker">One important backend class</div>
    <h1 class="head" style="font-size:72px">DailyNoteService <em>protects the save.</em></h1>
    <p class="sub">This slide is the map. The presenter leaves the deck to show the real class in the IDE.</p>
    <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:42px">
      <div class="card" style="height:172px"><div style="color:var(--clay);font-weight:900;font-size:18px">01 · IDENTITY</div><h3 style="font-size:26px;margin-top:12px">Authenticated owner</h3><p style="font-size:19px;color:var(--muted);margin-top:8px">Uses the caregiver from the security context.</p></div>
      <div class="card" style="height:172px"><div style="color:var(--clay);font-weight:900;font-size:18px">02 · VALIDATION</div><h3 style="font-size:26px;margin-top:12px">Valid request</h3><p style="font-size:19px;color:var(--muted);margin-top:8px">Checks the date, request and retry key.</p></div>
      <div class="card" style="height:172px"><div style="color:var(--clay);font-weight:900;font-size:18px">03 · SAFE RETRY</div><h3 style="font-size:26px;margin-top:12px">No duplicate saves</h3><p style="font-size:19px;color:var(--muted);margin-top:8px">Replays a matching request; rejects a conflict.</p></div>
      <div class="card" style="height:172px"><div style="color:var(--clay);font-weight:900;font-size:18px">04 · OWNERSHIP</div><h3 style="font-size:26px;margin-top:12px">Correct recipient</h3><p style="font-size:19px;color:var(--muted);margin-top:8px">Confirms the recipient belongs to the caregiver and is active.</p></div>
      <div class="card" style="height:172px"><div style="color:var(--clay);font-weight:900;font-size:18px">05 · PERSISTENCE</div><h3 style="font-size:26px;margin-top:12px">One transaction</h3><p style="font-size:19px;color:var(--muted);margin-top:8px">Saves the note and audit event together.</p></div>
      <div class="card" style="height:172px"><div style="color:var(--clay);font-weight:900;font-size:18px">06 · RECOVERY</div><h3 style="font-size:26px;margin-top:12px">Concurrent retry</h3><p style="font-size:19px;color:var(--muted);margin-top:8px">Recovers the already-committed result safely.</p></div>
    </div>
    <div class="strip" style="margin-top:30px;text-align:center"><b>IDE WALKTHROUGH:</b> create() → recoverCreate() → append()</div>
  </div>
  <div class="foot"><div class="brand"><img src="../brand/the-gather/logo-horizontal-en.svg" alt="Rafeek"></div><div class="meta"><span class="spk">Alaa Shehata</span><span>Backend service</span><span class="num">09 / 20</span></div></div>
  <div class="notes">DAILYNOTESERVICE — 0:50. “This is the service that makes a save more than a database insert. First, it takes the caregiver identity from the authenticated session — not from a client-supplied owner ID. It validates the date and request, then uses an idempotency key so a retry does not create a duplicate. It checks that the recipient belongs to that caregiver and is active. The note and audit event are committed together. And if two identical requests race, the service recovers the committed result instead of creating a second note. Now I’ll leave the slides and show three real parts of the class: create, recoverCreate and append.” LIVE IDE: Open backend/src/main/java/com/caregiver/notes/DailyNoteService.java. Keep the explanation at method level; do not read code line-by-line. TAKEAWAY: The service is where identity, validation, ownership, safe retry and persistence meet. TRANSITION: “The service persists into a relational model — let's see that model.”</div>
</section></div>''',
r'''<!-- ================= SLIDE 10 · DATABASE OVERVIEW ================= -->
<div class="frame" id="f10"><section class="slide" data-speaker="Ebrahim Ahmed" data-time="0:35">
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
  <div class="foot"><div class="brand"><img src="../brand/the-gather/logo-horizontal-en.svg" alt="Rafeek"></div><div class="meta"><span class="spk">Ebrahim Ahmed</span><span>Database</span><span class="num">10 / 20</span></div></div>
  <div class="notes">DATABASE OVERVIEW — 0:35. “The connected backend uses PostgreSQL as its relational store. Spring Data JPA and Hibernate map the Java entities to tables, while Flyway versions the schema so a database can be brought to the expected structure in a repeatable way. Keys, constraints and transactions protect relationships and consistency. The full schema has twelve tables. Rather than walking through every column, we'll show the nine core tables in the next diagram and explain the relationships that matter to the application.” TAKEAWAY: PostgreSQL is the persistent source for the connected web application. TRANSITION: “Here are the main tables and how they relate.”</div>
</section></div>''',
r'''<!-- ================= SLIDE 11 · DATABASE ERD ================= -->
<div class="frame" id="f11"><section class="slide" data-speaker="Ebrahim Ahmed" data-time="0:40">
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
  <div class="foot"><div class="brand"><img src="../brand/the-gather/logo-horizontal-en.svg" alt="Rafeek"></div><div class="meta"><span class="spk">Ebrahim Ahmed</span><span>Database ERD</span><span class="num">11 / 20</span></div></div>
  <div class="notes">ERD — 0:40. “Start with caregivers. A caregiver owns their care recipients; those recipients have daily notes and care-plan versions. Daily notes have append-only correction batches and events, so a correction does not overwrite the original. Medication records have intake events that preserve what was reported and when. The diagram shows nine core tables. Three supporting tables — audit events, safety acknowledgements and recipient creation requests — are intentionally omitted here. We are explaining the main relationships, not every field or foreign key.” TAKEAWAY: Ownership and traceable history are visible in the data relationships. TRANSITION: “Now let's show how we test the guarantees we've just described.”</div>
</section></div>''',
r'''<!-- ================= SLIDE 12 · TESTING APPROACH ================= -->
<div class="frame" id="f12"><section class="slide soft" data-speaker="Mohamed Hemdan" data-time="0:50">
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
  <div class="foot"><div class="brand"><img src="../brand/the-gather/logo-horizontal-en.svg" alt="Rafeek"></div><div class="meta"><span class="spk">Mohamed Hemdan</span><span>Testing approach</span><span class="num">12 / 20</span></div></div>
  <div class="notes">TESTING STRATEGY — 0:50. “We started with risk, not with a tool list. What if an important safety signal disappeared? What if a caregiver could read another caregiver's records? What if a retry created duplicates, or a correction silently changed the original note? We test these risks at several layers. JUnit logic tests verify deterministic rules. JUnit integration tests boot the Spring/JPA layer and verify persistence. Postman exercises the real HTTP API, including authentication and ownership. Selenium drives the browser and checks the user journey. We'll demonstrate each of those tools live, one at a time.” TAKEAWAY: Risk determines what we test and where. TRANSITION: “First, the measurable backend coverage.”</div>
</section></div>''',
r'''<!-- ================= SLIDE 13 · QUALITY RESULTS ================= -->
<div class="frame" id="f13"><section class="slide dark" data-speaker="Mohamed Hemdan" data-time="0:50">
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
          <div><div style="font-size:68px;line-height:1;font-weight:900;color:#fff">93.3%</div><div style="font-size:17px;color:#DCE5D6;font-weight:800;margin-top:8px">LINE COVERAGE</div></div>
          <div style="display:grid;grid-template-columns:1fr 1fr;row-gap:20px;column-gap:16px;font-size:18px;color:#DCE5D6"><div>INSTRUCTION<br><b style="font-size:23px;color:#fff">92.6%</b></div><div>BRANCH<br><b style="font-size:23px;color:#fff">76.7%</b></div><div>METHOD<br><b style="font-size:23px;color:#fff">93.8%</b></div><div>CLASS<br><b style="font-size:23px;color:#fff">99.5%</b></div></div>
        </div>
      </div>
      <div class="card" style="padding:28px 32px;background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.18)">
        <div style="display:flex;justify-content:space-between;align-items:center"><div style="font-size:18px;color:var(--clay-light);font-weight:900;letter-spacing:.08em">API · POSTMAN</div><div style="font-size:14px;font-weight:900;color:var(--clay-light);border:1px solid rgba(224,160,140,.45);border-radius:20px;padding:7px 13px">EXECUTED · PASSING</div></div>
        <div style="font-size:72px;line-height:1;font-weight:900;color:#fff;margin-top:18px">92 / 92</div>
        <div style="font-size:22px;color:#DCE5D6;font-weight:700;margin-top:10px">API requests passed</div>
        <div style="font-size:18px;color:#C3CFC5;margin-top:12px">124 assertions · 0 failures · Postman collection regression</div>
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
  <div class="notes">QUALITY RESULTS — 0:50. “This slide puts the evidence into one view. The backend JUnit suite recorded 700 tests executed and 700 passed on 2 December, with zero failures and zero errors. The Postman collection recorded 92 requests, 124 assertions and zero failures in the same CI snapshot. JaCoCo is a separate coverage report last verified on 19 November: 93.3 percent line, 92.6 percent instruction, 76.7 percent branch, 93.8 percent method and 99.5 percent class coverage. The Selenium snapshot has 216 passing executions across eight profiles, but it belongs to a pinned earlier Task 9 revision, not the current presentation branch. Keep those evidence scopes separate. Coverage measures exercised code; it is not proof that every behaviour is correct.” TRANSITION: “Let's run representative examples from these layers.”</div>
</section></div>''',
r'''<!-- ================= SLIDE 14 · JUNIT LOGIC LIVE ================= -->
<div class="frame" id="f14"><section class="slide dark" data-speaker="Mohamed Hemdan" data-time="0:45">
  <div class="pad" style="padding-top:100px">
    <div class="kicker">Live demonstration 01 · JUnit 5</div>
    <h1 class="head" style="font-size:82px;color:#fff">Logic testing.</h1>
    <p class="sub">A focused test of deterministic backend rules.</p>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:32px;margin-top:70px">
      <div class="card" style="background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.18);padding:36px"><div style="color:var(--clay-light);font-weight:900;font-size:16px">LIVE HANDOFF</div><h3 style="font-size:34px;color:#fff;margin-top:20px">Open the test in the IDE</h3><p style="font-size:23px;color:#C3CFC5;margin-top:18px">Run the selected JUnit class and inspect its assertions.</p></div>
      <div class="card" style="padding:36px"><div style="color:var(--pine);font-weight:900;font-size:16px">WHAT TO WATCH</div><h3 style="font-size:34px;margin-top:20px">Expected behaviour</h3><p style="font-size:23px;color:var(--muted);margin-top:18px">Threshold boundaries, distinct dates, explicit versus missing values, and the test result.</p></div>
    </div>
    <p style="font-size:20px;color:#C3CFC5;margin-top:50px">Presenter: Mohamed Hemdan · no source code is embedded in this slide.</p>
  </div>
  <div class="foot"><div class="brand"><img src="../brand/the-gather/logo-white.svg" alt="Rafeek"></div><div class="meta"><span class="spk">Mohamed Hemdan</span><span>JUnit logic</span><span class="num">14 / 20</span></div></div>
  <div class="notes">LIVE JUNIT LOGIC — 0:45. “We're leaving the deck now. In the IDE, open SafetySignalEvaluatorTest and run it with JUnit. I'll point to one boundary example: the high-pain rule should stay false below the configured threshold and turn on at or above it. Then show one repeated-missed-medication test, where separate dates count but duplicate reports on the same date do not. The important result is that the test checks the deterministic rule directly; it is not a clinical validation of the threshold.” COMMAND FOR PRESENTER: mvn -f backend/pom.xml -Dtest=SafetySignalEvaluatorTest test. Return to the deck after showing the green test summary. TRANSITION: “The next test crosses the service boundary and persists real entities.”</div>
</section></div>''',
r'''<!-- ================= SLIDE 15 · JUNIT INTEGRATION LIVE ================= -->
<div class="frame" id="f15"><section class="slide dark" data-speaker="Ebrahim Ahmed" data-time="0:45">
  <div class="pad" style="padding-top:100px">
    <div class="kicker">Live demonstration 02 · JUnit integration</div>
    <h1 class="head" style="font-size:82px;color:#fff">Database integration.</h1>
    <p class="sub">Show that the entity and repository persist the right data and relationships.</p>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:32px;margin-top:70px">
      <div class="card" style="background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.18);padding:36px"><div style="color:var(--clay-light);font-weight:900;font-size:16px">LIVE HANDOFF</div><h3 style="font-size:34px;color:#fff;margin-top:20px">Run the repository test</h3><p style="font-size:23px;color:#C3CFC5;margin-top:18px">Show the Spring test context, Flyway setup and JUnit summary.</p></div>
      <div class="card" style="padding:36px"><div style="color:var(--pine);font-weight:900;font-size:16px">WHAT TO WATCH</div><h3 style="font-size:34px;margin-top:20px">Persist, clear, reload</h3><p style="font-size:23px;color:var(--muted);margin-top:18px">The event returns with its caregiver, recipient, medication, state and timestamps.</p></div>
    </div>
    <p style="font-size:20px;color:#C3CFC5;margin-top:50px">Presenter: Ebrahim Ahmed · isolated H2 database in PostgreSQL compatibility mode.</p>
  </div>
  <div class="foot"><div class="brand"><img src="../brand/the-gather/logo-white.svg" alt="Rafeek"></div><div class="meta"><span class="spk">Ebrahim Ahmed</span><span>JUnit integration</span><span class="num">15 / 20</span></div></div>
  <div class="notes">LIVE JUNIT INTEGRATION — 0:45. “This test goes beyond a pure business rule. Open MedicationIntakeEventRepositoryTest and run it. The test boots the JPA repository slice, applies Flyway migrations against an isolated H2 database in PostgreSQL mode, writes an intake event, clears the persistence context, then reloads the row. Show that the caregiver, recipient and medication links are preserved, along with the intake and verification states and timestamp. This demonstrates persistence and mapping behaviour without relying on the live demo database.” COMMAND FOR PRESENTER: mvn -f backend/pom.xml -Dtest=MedicationIntakeEventRepositoryTest test. TRANSITION: “Next, we leave JUnit and exercise the real HTTP API in Postman.”</div>
</section></div>''',
r'''<!-- ================= SLIDE 16 · POSTMAN LIVE ================= -->
<div class="frame" id="f16"><section class="slide dark" data-speaker="Mohamed Hemdan" data-time="1:00">
  <div class="pad" style="padding-top:100px">
    <div class="kicker">Live demonstration 03 · API · Postman</div>
    <h1 class="head" style="font-size:82px;color:#fff">API testing with Postman.</h1>
    <p class="sub">Run the collection in Postman's desktop Collection Runner.</p>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:32px;margin-top:70px">
      <div class="card" style="background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.18);padding:36px"><div style="color:var(--clay-light);font-weight:900;font-size:16px">LIVE HANDOFF</div><h3 style="font-size:34px;color:#fff;margin-top:20px">Open the Rafeek collection</h3><p style="font-size:23px;color:#C3CFC5;margin-top:18px">Set the local base URL and run the folders in their documented order.</p></div>
      <div class="card" style="padding:36px"><div style="color:var(--pine);font-weight:900;font-size:16px">WHAT TO WATCH</div><h3 style="font-size:34px;margin-top:20px">Real HTTP evidence</h3><p style="font-size:23px;color:var(--muted);margin-top:18px">Requests, response codes, test scripts and assertions — including auth and caregiver isolation.</p></div>
    </div>
    <p style="font-size:20px;color:#C3CFC5;margin-top:50px">Presenter: Mohamed Hemdan · use synthetic data and a disposable database only.</p>
  </div>
  <div class="foot"><div class="brand"><img src="../brand/the-gather/logo-white.svg" alt="Rafeek"></div><div class="meta"><span class="spk">Mohamed Hemdan</span><span>Postman API</span><span class="num">16 / 20</span></div></div>
  <div class="notes">LIVE POSTMAN — 1:00. “Now we'll test the API the way an engineer or QA tester can inspect it interactively. Open Postman, import rafeek-api.postman_collection.json, set baseUrl to the local backend, then launch Collection Runner. Keep the request order unchanged because later requests reuse tokens and resource IDs created earlier. Show the authentication, recipients, daily notes and security folders. Point out both positive and negative assertions: a request can pass by receiving the expected 401, 404, 409 or validation response. The caregiver-isolation scenario is especially important: another caregiver's record must not be exposed. The current collection has eight folders. In CI, the recorded 2 December snapshot was 92 requests, 124 assertions and zero failures; for the live demonstration, use Postman desktop Collection Runner.” LIVE SETUP: start Spring Boot against a disposable PostgreSQL database, import the collection, set baseUrl, run folders 1–8 in order. BYOK folder runs fail-closed without a real provider key; do not configure a paid key for the demo. TRANSITION: “The API is one layer. Now let's watch a real browser user journey.”</div>
</section></div>''',
r'''<!-- ================= SLIDE 17 · SELENIUM LIVE ================= -->
<div class="frame" id="f17"><section class="slide dark" data-speaker="Mahmoud Hewidy" data-time="1:00">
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
  <div class="notes">LIVE SELENIUM — 1:00. “Selenium verifies the user experience in a real browser rather than calling the API directly. The Java suite contains 27 scenarios across English and Arabic and four viewport widths: desktop, tablet and two mobile sizes. For the live segment, run the MT-14 lost-confirmation retry scenario in demo mode and let the audience see the browser interaction. The historical result of 216 executions was recorded on 2 December against the pinned Task 9 application revision, not the latest presentation branch. Do not describe it as current-branch coverage unless we rerun it against the exact target.” LIVE SETUP: JDK 21, Node 20+, Chrome; from docs/testing/selenium run the documented Maven wrapper command for NotesTest#mt14LostConfirmationAndRetry with qa.profiles=ar-320 and qa.demo=true. TRANSITION: “The tools show how we test. Let's finish the testing section with how we record and retest a defect.”</div>
</section></div>''',
r'''<!-- ================= SLIDE 18 · DEFECT REGISTER & MANUAL TEST ================= -->
<div class="frame" id="f18"><section class="slide" data-speaker="Mohamed Hemdan" data-time="1:15">
  <div class="pad">
    <div class="kicker">Defects & manual verification</div>
    <h1 class="head" style="font-size:68px">A test result becomes useful when <em>it is reproducible.</em></h1>
    <p class="sub">Use one real report to show how a finding is recorded, fixed and retested.</p>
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
      <div class="card" style="height:150px;padding:20px;display:flex;flex-direction:column;justify-content:space-between"><b style="font-size:19px;color:var(--clay)">01 · REPRODUCE</b><p style="font-size:18px;line-height:1.35;color:var(--muted)">Create a synthetic note with an observation still marked Not recorded.</p></div>
      <div class="card" style="height:150px;padding:20px;display:flex;flex-direction:column;justify-content:space-between"><b style="font-size:19px;color:var(--clay)">02 · COMPARE</b><p style="font-size:18px;line-height:1.35;color:var(--muted)">Record expected versus actual behaviour and capture response or screen evidence.</p></div>
      <div class="card" style="height:150px;padding:20px;display:flex;flex-direction:column;justify-content:space-between"><b style="font-size:19px;color:var(--clay)">03 · RETEST</b><p style="font-size:18px;line-height:1.35;color:var(--muted)">Save a typed correction; confirm the original stays unchanged in history.</p></div>
    </div>
    <div class="strip" style="margin-top:20px;text-align:center;padding:14px 20px"><b>Open:</b> docs/pitch/assets/defect-register.csv · <b>Full reports:</b> docs/testing/defects/</div>
  </div>
  <div class="foot"><div class="brand"><img src="../brand/the-gather/logo-horizontal-en.svg" alt="Rafeek"></div><div class="meta"><span class="spk">Mohamed Hemdan</span><span>Defects / manual test</span><span class="num">18 / 20</span></div></div>
  <div class="notes">DEFECTS + MANUAL TEST — 1:15. “We close testing with the report, because a test finding is only actionable when another person can reproduce it. The current register has fourteen documented defects. Open the CSV and point out the fields: ID, severity, component, summary, status and the full report path. Let's use DEF-004 as an example. A typed correction on a note with never-recorded fields previously returned HTTP 500. The report records the setup, exact reproduction, expected and actual results, root cause, fix and verification. This bug is already fixed; do not pretend to reproduce the old failure. Instead, demonstrate a manual regression check with synthetic data: open a note where one observation is not recorded, add a typed correction, save it, reopen the note, confirm the original remains intact and the correction appears as a separate event. Capture the actual result in a manual test record. If it passes, record PASS. If it fails, record exact expected/actual behaviour and evidence, then link a new defect. The issue's historic status remains fixed; the live check validates today's build.” LIVE MANUAL STEPS: (1) open the prepared synthetic recipient and note; (2) add a correction to one never-recorded field; (3) save and reopen history; (4) verify original and event; (5) update the separate manual test record with build, environment, outcome and evidence. Do not change a historic defect status based on a demo. TRANSITION: “Now we've shown how we test and report the system. Let's use it as a caregiver.”</div>
</section></div>''',
r'''<!-- ================= SLIDE 19 · WEB APP DEMO ================= -->
<div class="frame" id="f19"><section class="slide dark" data-speaker="Mahmoud Hewidy" data-time="2:00">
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
  <div class="foot"><div class="meta"><span class="spk">Mahmoud Hewidy · live demo</span></div><div class="meta"><span>Rafeek · رفيق</span><span class="num">19 / 20</span></div></div>
  <div class="notes">WEB APP DEMO — 2:00. “Now we switch from test evidence to the caregiver workflow. Use the prepared synthetic account and recipient. Sign in, choose the recipient, create a short daily note, save it, and retrieve it from the history. Then add a correction and return to the original note. The final proof is that the original is still there and the correction is separately visible and traceable. Do not use real caregiver or patient data, and do not depend on an external provider call.”</div>
</section></div>'''
,
r'''<!-- ================= SLIDE 20 · DEDICATED CLOSING ================= -->
<div class="frame" id="f20"><section class="slide dark" data-speaker="Alaa Shehata" data-time="0:20">
  <div style="position:absolute;inset:0;display:grid;grid-template-columns:54% 46%;height:100%;">
    <div style="background:#1D4635;padding:72px 66px;display:flex;flex-direction:column;">
      <img src="assets/logo-white.png" alt="Rafeek" style="width:245px;height:auto;object-fit:contain;align-self:flex-start">
      <div style="font-size:15px;letter-spacing:.14em;color:#E0A08C;font-weight:900;margin-top:90px">DEPI · SOFTWARE TESTING CAPSTONE · 2026</div>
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
  <div class="notes">CLOSING — 0:20. Return to the deck after the live application demo. Alaa: “Care should never get lost in the handover. Rafeek keeps daily observations clear, corrections traceable, and care teams connected through a shared record. Thank you — we're happy to take your questions.” Pause. Invite questions. Do not start another demo or return to the workflow slide.</div>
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
