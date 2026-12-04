from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parents[2]
PITCH = ROOT / "docs" / "pitch"
OUT = PITCH / "rafeek-pitch-deck.html"

def frame(number, section, speaker, duration, body, notes, dark=False):
    theme = " dark" if dark else ""
    logo = "logo-white.png" if dark else "logo-horizontal-en.png"
    return """
    <section class="frame" id="f{number}">
      <div class="slide{theme}">
        {body}
        <footer class="foot">
          <img src="assets/{logo}" alt="Rafeek">
          <div class="meta"><span>{section}</span><b>{number:02d} / 12</b></div>
        </footer>
        <aside class="notes"><h2>{speaker} · {duration}</h2><p>{notes}</p></aside>
      </div>
    </section>
    """.format(
        number=number, theme=theme, body=body, logo=logo,
        section=escape(section.upper()), speaker=escape(speaker),
        duration=escape(duration), notes=escape(notes).replace("\n", "<br>")
    )

slides = []

slides.append(frame(1, "Introduction", "Alaa Shehata", "0:30", """
<div class="cover-brand"><img src="assets/logo-white.png" alt="Rafeek"><img class="depi" src="assets/depi-logo.png" alt="DEPI"></div>
<div class="cover-kicker">DEPI SOFTWARE TESTING TRACK · CAPSTONE 2026</div>
<h1 class="cover-title">Testing the behaviours<br>that matter in care</h1>
<p class="cover-sub">Rafeek — رفيق · Bilingual daily-care documentation and continuity</p>
<div class="cover-label">TEAM &amp; TESTING RESPONSIBILITIES</div>
<div class="team-grid">
  <article><small>01</small><b>Alaa Shehata</b><span>Test strategy<br>&amp; backend rules</span></article>
  <article><small>02</small><b>Ebrahim Ahmed</b><span>JUnit integration<br>&amp; persistence</span></article>
  <article><small>03</small><b>Mahmoud Hewidy</b><span>Selenium browser<br>&amp; RTL workflows</span></article>
  <article><small>04</small><b>Mohamed Hemdan</b><span>JUnit logic<br>&amp; API / security</span></article>
</div>
""", "Introduce Rafeek as a bilingual daily-care documentation and continuity platform. Alaa covers risk-led strategy and backend rules; Ebrahim covers JUnit integration and persistence; Mahmoud covers browser automation and RTL; Mohamed covers JUnit logic and API/security. These are presentation responsibilities, not exclusive ownership areas.", True))

slides.append(frame(2, "System under test", "Alaa Shehata", "0:40", """
<div class="pad">
  <div class="kicker">SYSTEM UNDER TEST</div>
  <h1 class="head">One connected web path. One standalone Android app.</h1>
  <p class="sub">The demonstrations focus on the API-backed web experience.</p>
  <div class="architecture">
    <div class="webpath">
      <div class="path-label">CONNECTED WEB APPLICATION</div>
      <div class="nodes">
        <div class="node"><b>WEB CLIENT</b><strong>React 18<br>TypeScript</strong></div><i>→</i>
        <div class="node"><b>REST API</b><strong>HTTP<br>JWT</strong></div><i>→</i>
        <div class="node"><b>JAVA BACKEND</b><strong>Spring Boot<br>validation + ownership</strong></div><i>→</i>
        <div class="node"><b>DATABASE</b><strong>PostgreSQL<br>persistent records</strong></div>
      </div>
      <p>Requests are authenticated, validated and scoped to the caregiver.</p>
    </div>
    <div class="android">
      <b>STANDALONE ANDROID</b><h2>Kotlin<br>Jetpack Compose</h2>
      <p>Room · local-first storage</p><hr><small>Independent from the connected web backend.</small>
    </div>
  </div>
  <div class="center-note">Presentation path: React → REST → Spring Boot → PostgreSQL</div>
</div>
""", "Explain the React / TypeScript web client, REST API, Spring Boot backend and PostgreSQL path. Make clear that the Android app is a separate local-first application backed by Room, not another online client to the Spring backend.", False))

slides.append(frame(3, "Risk analysis", "Mohamed Hemdan", "1:10", """
<div class="pad">
  <div class="kicker">RISK ANALYSIS</div><h1 class="head">Four failures deserve the first test effort.</h1>
  <p class="sub">Risk-based testing starts with the harm a failure could cause.</p>
  <div class="risk-grid">
    <article><small>01</small><h2>A safety cue is lost</h2><p>A deterministic red flag is missed, suppressed or invented.</p><b>GUARD · Rule-focused JUnit tests</b></article>
    <article><small>02</small><h2>A caregiver sees another caregiver's records</h2><p>One caregiver can access another caregiver's recipient or note.</p><b>GUARD · Ownership and JWT isolation tests</b></article>
    <article><small>03</small><h2>A retry creates a duplicate</h2><p>A repeated write creates a second note or event.</p><b>GUARD · Idempotency replay and conflict contracts</b></article>
    <article><small>04</small><h2>The original record changes</h2><p>A correction replaces rather than preserves source content.</p><b>GUARD · Append-only correction and addendum tests</b></article>
  </div>
  <div class="source-line"><b>SOURCE:</b> docs/testing/README.md · §2 Risk focus <span>Use synthetic accounts and records throughout.</span></div>
</div>
""", "Open docs/testing/README.md at §2 Risk focus. Point to the corresponding primary guards in the source risk table. This slide condenses that table to the four risks selected for the presentation: safety cue loss, cross-caregiver access, duplicate writes and silent record alteration.", False))

slides.append(frame(4, "Test strategy", "Mohamed Hemdan", "1:15", """
<div class="pad">
  <div class="kicker">TEST STRATEGY</div><h1 class="head">Map each risk to a test level and a tool.</h1>
  <p class="sub">The formal case shows how a test is specified and evidenced.</p>
  <div class="strategy-layout">
    <table><thead><tr><th>RISK</th><th>TEST LEVEL</th><th>TOOL / PROOF</th></tr></thead>
      <tbody>
        <tr><td>Safety cue lost</td><td>Unit / logic</td><td>JUnit · SafetySignalEvaluatorTest</td></tr>
        <tr><td>Cross-caregiver access</td><td>API / security</td><td>Postman · ownership contract</td></tr>
        <tr><td>Duplicate writes</td><td>Integration / API</td><td>JUnit + Postman · idempotency</td></tr>
        <tr><td>Silent record change</td><td>Regression</td><td>JUnit · append-only correction</td></tr>
      </tbody>
    </table>
    <article class="formal-case">
      <div class="small-pill">FORMAL TEST CASE · PRINTED PDF PAGE 5</div>
      <h2>TC-KEY-006</h2><h3>Typed correction on a note with never-recorded fields</h3>
      <dl>
        <dt>PRECONDITION</dt><dd>Some observations are not recorded.</dd>
        <dt>STEP</dt><dd>POST a typed correction batch; inspect effective observations.</dd>
        <dt>EXPECTED</dt><dd>201; append events; replay values without changing the source.</dd>
        <dt>ACTUAL</dt><dd>Previously 500; fixed; 201 with correct replay.</dd>
      </dl>
    </article>
  </div>
  <div class="center-note">Open docs/testing/rafeek-test-cases.pdf at TC-KEY-006 — printed page 5.</div>
</div>
""", "Open docs/testing/rafeek-test-cases.pdf directly at printed page 5. Show TC-KEY-006 only: precondition, steps, expected result and actual result/evidence. Do not browse the summary, aggregate test registers or coverage section. This test case documents a historical 500 response and the verified fixed 201 response.", False))

slides.append(frame(5, "JUnit logic", "Mohamed Hemdan", "0:45", """
<div class="demo-pad">
  <div class="kicker">LIVE DEMO 01 · JUNIT LOGIC</div>
  <h1 class="head">Does the deterministic rule preserve the signal?</h1>
  <p class="sub">Target: SafetySignalEvaluatorTest.java</p>
  <div class="demo-grid">
    <article class="demo-command"><small>RUN IN THE TERMINAL</small><pre>mvn -f backend/pom.xml<br>-Dtest=SafetySignalEvaluatorTest test</pre><p>Then open the test class.</p></article>
    <article class="demo-observe"><small>WHAT THE AUDIENCE SHOULD SEE</small><ul><li>Pain threshold boundary is explicit.</li><li>Repeated missed medication counts distinct verified dates.</li><li>Two reports on one date do not count as two days.</li></ul><b>Safety cues support caregiver review; they are not diagnoses.</b></article>
  </div>
</div>
""", "Leave the deck and run: mvn -f backend/pom.xml -Dtest=SafetySignalEvaluatorTest test. Open backend/src/test/java/com/caregiver/ai/SafetySignalEvaluatorTest.java. Show the pain threshold boundary, distinct verified dates for repeated missed medication, and the same-date duplicate-report case. Keep the claim narrow: deterministic cues support review and are not diagnoses.", True))

slides.append(frame(6, "JUnit integration", "Ebrahim Ahmed", "0:45", """
<div class="demo-pad">
  <div class="kicker">LIVE DEMO 02 · JUNIT INTEGRATION</div>
  <h1 class="head">Can the repository reload the intake event correctly?</h1>
  <p class="sub">Target: MedicationIntakeEventRepositoryTest.java</p>
  <div class="demo-grid">
    <article class="demo-command"><small>RUN IN THE TERMINAL</small><pre>mvn -f backend/pom.xml<br>-Dtest=MedicationIntakeEventRepositoryTest test</pre><p>Isolated JPA test with Flyway and H2.</p></article>
    <article class="demo-observe"><small>WHAT THE AUDIENCE SHOULD SEE</small><ol><li>Save and flush an intake event.</li><li>Clear the persistence context.</li><li>Reload by caregiver, recipient and medication.</li><li>Verify intake state, verification state and timestamps.</li></ol></article>
  </div>
</div>
""", "Leave the deck and run: mvn -f backend/pom.xml -Dtest=MedicationIntakeEventRepositoryTest test. Open backend/src/test/java/com/caregiver/medications/MedicationIntakeEventRepositoryTest.java. Explain DataJpaTest, Flyway and H2 PostgreSQL mode. Point to save/flush, entityManager.clear(), and reloading by caregiver, recipient and medication scope. Show that states and timestamps persist.", True))

slides.append(frame(7, "API testing", "Mohamed Hemdan", "1:20", """
<div class="demo-pad">
  <div class="kicker">LIVE DEMO 03 · POSTMAN</div>
  <h1 class="head">Exercise the real HTTP contract in Collection Runner.</h1>
  <p class="sub">Use the Postman desktop app and keep the collection folder order unchanged.</p>
  <div class="demo-grid">
    <article class="demo-command"><small>EIGHT ORDERED FOLDERS</small><pre>Authentication → Recipients<br>Daily notes → Medications<br>Safety signals → Care plans<br>AI / BYOK → Security</pre><p>Use a disposable database and synthetic caregivers.</p></article>
    <article class="demo-observe"><small>WHAT THE AUDIENCE SHOULD SEE</small><ul><li>A negative test passes when its expected 4xx response matches.</li><li>Caregiver B cannot fetch caregiver A's resources.</li><li>Collection Runner displays the actual pass / fail result.</li></ul><b>After the run:</b> show docs/testing/postman/README.md for folder order and safety notes.</article>
  </div>
</div>
""", "Before the presentation, start Spring Boot against a disposable database, import docs/testing/postman/rafeek-api.postman_collection.json, set baseUrl and open Collection Runner. Run all folders top-to-bottom because later requests reuse tokens and resource IDs. Focus on authentication, notes, expected negative responses and caregiver isolation. The Postman README is a static usage/safety guide, not a generated execution report: show actual pass/fail in Collection Runner first, then show docs/testing/postman/README.md for folder order and safety. Do not use a provider key.", True))

slides.append(frame(8, "Browser testing", "Mahmoud Hewidy", "1:20", """
<div class="demo-pad">
  <div class="kicker">LIVE DEMO 04 · JAVA SELENIUM</div>
  <h1 class="head">Retry after lost confirmation — without creating a duplicate.</h1>
  <p class="sub">MT-14 · Arabic compact-viewport retry scenario in demo mode.</p>
  <div class="demo-grid">
    <article class="demo-command"><small>RUN FROM docs/testing/selenium</small><pre>./mvnw<br>"-Dtest=NotesTest#mt14LostConfirmationAndRetry"<br>"-Dqa.profiles=ar-320" "-Dqa.demo=true" test</pre><p>Windows: use .\\mvnw.cmd with the same arguments.</p></article>
    <article class="demo-observe"><small>SAVED EVIDENCE · run.json</small><div class="big-result">216 / 216</div><p>Recorded executions passed · 27 scenarios · EN / AR · four viewport widths.</p><div class="caveat">Caveat: the saved run is from 2 Dec 2026 on pinned app revision 30b01f08 — not a fresh run of the current branch.</div><b>Open docs/testing/selenium/evidence/run.json after the browser demo.</b></article>
  </div>
</div>
""", "Leave the deck and run MT-14 from docs/testing/selenium: ./mvnw \"-Dtest=NotesTest#mt14LostConfirmationAndRetry\" \"-Dqa.profiles=ar-320\" \"-Dqa.demo=true\" test. On Windows, use .\\mvnw.cmd. Then open docs/testing/selenium/evidence/run.json. Its 216/216 result is historical: 2 December 2026, pinned Task 9 revision 30b01f08. It is not a fresh full run of the current branch.", True))

slides.append(frame(9, "Defect management", "Mohamed Hemdan", "1:15", """
<div class="pad">
  <div class="kicker">DEFECT REPORT</div><h1 class="head">A useful defect report makes the problem reproducible.</h1>
  <p class="sub">Use DEF-004 to walk from the original failure to the verified fix.</p>
  <div class="defect-layout">
    <div class="defect-count"><strong>14</strong><b>DOCUMENTED<br>DEFECTS</b><span>REGISTER</span><small>docs/pitch/assets/defect-register.csv</small></div>
    <article class="defect-detail">
      <div class="small-pill">DEF-004 · MAJOR · FIXED</div>
      <h2>Typed corrections returned HTTP 500 when a note had fields never recorded.</h2>
      <dl>
        <dt>REPRO</dt><dd>POST a typed correction batch.</dd>
        <dt>EXPECTED</dt><dd>201; append events; replay effective observations.</dd>
        <dt>ACTUAL</dt><dd>500 from null observation / verification state.</dd>
        <dt>ROOT CAUSE</dt><dd>Null columns bypassed canonical not-recorded defaults.</dd>
        <dt>FIX + VERIFY</dt><dd>Map to NOT_RECORDED / NOT_ASSERTED; regression test passes.</dd>
      </dl>
      <b>Open docs/testing/defects/def-004-corrections-npe.md</b>
    </article>
  </div>
  <div class="center-note">DEF-004 was found by backend testing; do not stage the old failure as a manual demo.</div>
</div>
""", "Open docs/pitch/assets/defect-register.csv and identify the 14 documented findings. Then open docs/testing/defects/def-004-corrections-npe.md. Walk through reproduction, expected vs actual, the null-state root cause, canonical default mapping and regression verification. Clarify that DEF-004 was found by backend testing and is fixed; the manual demonstration retests the fix, not the old 500.", False))

slides.append(frame(10, "Manual verification", "Mohamed Hemdan", "0:45", """
<div class="pad">
  <div class="kicker">MANUAL RETEST</div><h1 class="head">Retest the fix — not the historical failure.</h1>
  <p class="sub">Use one synthetic note with an observation marked Not recorded.</p>
  <div class="manual-steps">
    <article><small>01</small><b>OPEN</b><p>Open the synthetic note.</p></article><i>→</i>
    <article><small>02</small><b>CORRECT</b><p>Add a typed correction to the unrecorded field.</p></article><i>→</i>
    <article><small>03</small><b>SAVE</b><p>Save the correction.</p></article><i>→</i>
    <article><small>04</small><b>COMPARE</b><p>Reopen history; compare original and event.</p></article>
  </div>
  <div class="manual-bottom">
    <article><b>PASS CRITERIA</b><p>Correction saves · original stays unchanged · correction appears as a separate traceable event.</p></article>
    <article class="not-run"><b>CURRENT STATUS · NOT RUN</b><p>Update actual result, evidence and status live in the checklist.</p></article>
  </div>
  <div class="center-note">File: docs/pitch/assets/manual-test-checklist.csv · Use synthetic data only.</div>
</div>
""", "Open docs/pitch/assets/manual-test-checklist.csv. It currently says NOT RUN; leave that unchanged until the live exercise is actually performed. Use only a synthetic caregiver, recipient and daily note. Open a note with a Not recorded field, add a typed correction, save, reopen history, and compare the original with the appended correction event. If it passes, record actual result, build/environment, evidence and PASS in the CSV. If it fails, record expected vs actual and evidence, then file a new defect. Do not change DEF-004's historical status.", False))

slides.append(frame(11, "Conclusion", "Alaa Shehata", "0:45", """
<div class="pad">
  <div class="kicker">LESSONS LEARNED AND LIMITS</div><h1 class="head">Testing gives evidence — not a guarantee.</h1>
  <p class="sub">Keep the claims proportional to what was actually exercised.</p>
  <div class="lesson-grid">
    <article><small>01</small><h2>Start with risk</h2><p>Prioritise failures that could harm a caregiver's record or expose private data.</p></article>
    <article><small>02</small><h2>Test the contract</h2><p>A negative test passes when the expected error response is correct.</p></article>
    <article><small>03</small><h2>Close the loop</h2><p>Connect reproduction, expected vs actual, root cause, fix and retest.</p></article>
  </div>
  <div class="limits"><b>LIMITS</b><p>No load / performance, penetration or mutation testing yet. The manual retest is still NOT RUN until executed. Safety cues are caregiver-review aids, not clinical validation.</p></div>
  <div class="center-note">Every report and demo uses synthetic data.</div>
</div>
""", "Summarise the three lessons: prioritise meaningful risks; verify API contracts including expected negative responses; and close the loop from defect report to retest. State the limits plainly: no load/performance, penetration or mutation testing yet; the manual retest remains NOT RUN until performed; deterministic safety cues are not clinical validation. All examples and demo data are synthetic.", False))

slides.append(frame(12, "Q&A", "Alaa Shehata", "0:20", """
<div class="close-pad">
  <div class="kicker">DEPI SOFTWARE TESTING CAPSTONE</div>
  <h1>Care should never get lost<br>in the handover.</h1>
  <p>Rafeek keeps daily observations clear,<br>corrections traceable, and care teams connected.</p>
  <span class="thanks">THANK YOU</span><h2>Questions &amp; discussion</h2>
  <img class="close-photo" src="assets/brand-family-photo-2.png" alt="Caregiver and older adult reviewing a notebook">
</div>
""", "Close with: “Care should never get lost in the handover. Rafeek keeps daily observations clear, corrections traceable, and care teams connected through a shared record. Thank you — we're happy to take your questions.” Pause and invite questions.", True))

body = "\n".join(slides)

css = r"""
:root{--pine:#285B45;--dark:#1D4635;--clay:#C77F68;--claylight:#E0A08C;--ink:#213B32;--bg:#FAFAF6;--muted:#59695F;--border:#DDE4D8;--soft:#EEF2E8;--white:#fff;--font:'DM Sans',Arial,sans-serif}
*{box-sizing:border-box}html,body{margin:0;width:100%;height:100%;overflow:hidden;background:#101512;font-family:var(--font);color:var(--ink)}
#viewport{position:fixed;inset:0;display:flex;align-items:center;justify-content:center}#stage{position:relative;width:1920px;height:1080px;transform-origin:center center}
.frame{position:absolute;inset:0;width:1920px;height:1080px;opacity:0;pointer-events:none}.frame.current{opacity:1;pointer-events:auto}
.slide{position:relative;width:1920px;height:1080px;background:var(--bg);overflow:hidden}.slide.dark{background:var(--dark);color:#F4F6F1}
.pad,.demo-pad,.close-pad{position:absolute;inset:0;padding:88px 110px 120px}
.kicker{display:flex;align-items:center;gap:14px;font-size:21px;font-weight:700;letter-spacing:.22em;text-transform:uppercase;color:var(--pine)}.kicker:before{content:"";width:34px;height:3px;background:var(--clay);border-radius:2px}.dark .kicker{color:var(--claylight)}
h1.head{font-size:68px;line-height:1.06;font-weight:900;letter-spacing:-.025em;margin:22px 0 0;max-width:1500px}.sub{font-size:25px;line-height:1.45;color:var(--muted);margin:18px 0 0;max-width:1450px}.dark .sub{color:#C3CFC5}
.foot{position:absolute;left:110px;right:110px;bottom:42px;display:flex;align-items:center;justify-content:space-between;border-top:1px solid var(--border);padding-top:18px}.dark .foot{border-top-color:rgba(255,255,255,.16)}.foot img{height:34px;width:auto;max-width:220px;object-fit:contain}.foot .meta{display:flex;align-items:center;gap:28px;font-size:17px;color:var(--muted)}.dark .foot .meta{color:#AEBBB1}.foot b{color:var(--ink)}.dark .foot b{color:#fff}
.notes{display:none}#notes-panel{display:none;position:fixed;z-index:90;left:5%;right:5%;bottom:64px;max-height:32vh;overflow:auto;background:#fff;border:1px solid #d4ddd3;border-radius:18px;padding:24px 30px;box-shadow:0 16px 48px #0005;color:#213b32;font-size:18px;line-height:1.45}#notes-panel.visible{display:block}#notes-panel h2{font-size:20px;color:var(--pine);margin:0 0 10px}
#progress{position:fixed;top:0;left:0;height:5px;background:var(--clay);width:0;z-index:80}#hud{position:fixed;right:22px;bottom:102px;z-index:80;display:flex;gap:12px;align-items:center;color:#dce4dd;font-size:14px}#hud button{background:#ffffff16;border:1px solid #ffffff3a;color:#fff;border-radius:30px;padding:8px 16px;font-size:13px;cursor:pointer}#counter{font-variant-numeric:tabular-nums}
.cover-brand{display:flex;justify-content:space-between;align-items:center;position:absolute;left:118px;right:118px;top:55px}.cover-brand img{width:250px;height:auto;object-fit:contain}.cover-brand .depi{width:142px;height:112px;background:#fff;border-radius:22px;padding:12px}
.cover-kicker{position:absolute;left:120px;top:230px;font-size:20px;font-weight:800;letter-spacing:.2em;color:var(--claylight)}.cover-title{position:absolute;left:118px;top:300px;font-size:82px;line-height:1.04;margin:0;font-weight:900;letter-spacing:-.025em;color:#fff}.cover-sub{position:absolute;left:122px;top:500px;color:#dce5d6;font-size:29px}.cover-label{position:absolute;left:122px;top:610px;background:#274f3c;border:1px solid #547564;border-radius:30px;padding:14px 25px;font-size:18px;font-weight:800;color:#f4f6f1;letter-spacing:.07em}
.team-grid{position:absolute;left:118px;right:118px;top:710px;display:grid;grid-template-columns:repeat(4,1fr);gap:24px}.team-grid article{height:170px;border:1px solid #547564;border-radius:18px;background:#274f3c;padding:22px 26px;display:flex;flex-direction:column;gap:10px}.team-grid small{color:var(--claylight);font-size:16px;font-weight:900}.team-grid b{color:#fff;font-size:21px}.team-grid span{color:#dce5d6;font-size:18px;line-height:1.3}
.architecture{display:grid;grid-template-columns:3.3fr 1fr;gap:38px;margin-top:54px;height:540px}.webpath{background:var(--soft);border-radius:28px;padding:34px;display:flex;flex-direction:column;justify-content:center}.path-label{font-weight:900;letter-spacing:.16em;color:var(--pine);font-size:18px;margin-bottom:36px}.nodes{display:flex;align-items:center;gap:16px}.nodes i{font-style:normal;color:var(--clay);font-size:34px;font-weight:900}.node{flex:1;min-height:174px;background:#fff;border:1px solid var(--border);border-radius:18px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:18px}.node b{color:var(--clay);font-size:16px;letter-spacing:.09em;margin-bottom:16px}.node strong{font-size:22px;line-height:1.3}.webpath p{text-align:center;color:var(--pine);font-weight:700;font-size:20px;margin:34px 0 0}.android{background:#fff;border:1px solid var(--border);border-radius:28px;padding:42px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}.android b{font-size:18px;letter-spacing:.1em;color:var(--clay)}.android h2{font-size:34px;line-height:1.2;margin:45px 0 22px}.android p{font-size:21px;color:var(--muted)}.android hr{width:100%;border:0;border-top:1px solid var(--border);margin:26px 0}.android small{font-size:18px;line-height:1.4;color:var(--muted)}
.center-note{position:absolute;left:140px;right:140px;bottom:150px;text-align:center;color:var(--pine);font-weight:700;font-size:21px}
.risk-grid{display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:55px}.risk-grid article{background:#fff;border:1px solid var(--border);border-radius:18px;padding:28px 34px;min-height:210px}.risk-grid small{font-size:19px;color:var(--clay);font-weight:900}.risk-grid h2{font-size:29px;margin:12px 0}.risk-grid p{font-size:21px;line-height:1.4;color:var(--muted);margin:0 0 18px}.risk-grid b{font-size:16px;letter-spacing:.05em;color:var(--pine)}.source-line{position:absolute;left:112px;right:112px;bottom:140px;color:var(--pine);font-size:18px;font-weight:700}.source-line span{float:right;font-weight:400;color:var(--muted)}
.strategy-layout{display:grid;grid-template-columns:1.5fr .9fr;gap:38px;margin-top:50px}.strategy-layout table{width:100%;border-collapse:separate;border-spacing:0 9px;font-size:20px}.strategy-layout th{background:var(--dark);color:#fff;text-align:left;font-size:16px;letter-spacing:.1em;padding:16px 18px;border-radius:10px}.strategy-layout td{background:#fff;border:1px solid var(--border);padding:20px 18px;line-height:1.2}.strategy-layout tr:nth-child(even) td{background:var(--soft)}
.formal-case{background:var(--soft);border:1px solid var(--border);border-radius:20px;padding:28px 32px}.small-pill{display:inline-block;background:#fff;color:var(--pine);border:1px solid var(--border);border-radius:30px;padding:8px 18px;font-size:14px;font-weight:900;letter-spacing:.08em}.formal-case h2{color:var(--pine);font-size:30px;margin:20px 0 8px}.formal-case h3{font-size:21px;line-height:1.3;margin:0 0 24px}dl{display:grid;grid-template-columns:150px 1fr;column-gap:15px;row-gap:15px;margin:0}dt{font-size:15px;font-weight:900;letter-spacing:.08em;color:var(--clay)}dd{margin:0;font-size:18px;line-height:1.35;color:var(--muted)}
.demo-pad{padding:78px 118px 120px}.demo-pad .head{font-size:68px;color:#fff;max-width:1600px}.demo-pad .sub{color:#dce5d6;margin-top:14px}.demo-grid{display:grid;grid-template-columns:1fr 1fr;gap:40px;margin-top:58px}.demo-command,.demo-observe{border-radius:22px;min-height:360px;padding:38px 44px}.demo-command{background:#274f3c;border:1px solid #547564;color:#fff}.demo-observe{background:#f4f6f1;color:var(--ink)}.demo-command small,.demo-observe small{display:block;font-size:17px;font-weight:900;letter-spacing:.15em;margin-bottom:28px}.demo-command small{color:var(--claylight)}.demo-observe small{color:var(--pine)}.demo-command pre{white-space:pre-wrap;font:600 24px/1.42 Consolas,monospace;color:#fff;margin:0 0 34px}.demo-command p{color:#dce5d6;font-size:18px}.demo-observe ul,.demo-observe ol{font-size:23px;line-height:1.48;padding-left:30px;margin:0 0 22px}.demo-observe li{margin-bottom:9px}.demo-observe b{display:block;color:var(--pine);font-size:18px;line-height:1.35}.big-result{font-size:54px;font-weight:900;color:var(--pine);margin:10px 0}.demo-observe p{font-size:20px;line-height:1.3;color:var(--muted)}.caveat{background:#fbf3ef;border-left:5px solid var(--clay);padding:16px 18px;color:#754d41;font-size:17px;line-height:1.35;margin:12px 0 20px}
.defect-layout{display:grid;grid-template-columns:350px 1fr;gap:34px;margin-top:52px}.defect-count{background:var(--dark);border-radius:24px;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff;padding:28px}.defect-count strong{font-size:120px;line-height:1;font-weight:900}.defect-count b{text-align:center;font-size:23px;line-height:1.25;color:#dce5d6;margin:20px 0}.defect-count span{background:#274f3c;border:1px solid #547564;color:var(--claylight);border-radius:25px;padding:9px 22px;font-size:15px;font-weight:900}.defect-count small{font-size:14px;color:#dce5d6;margin-top:20px}.defect-detail{background:#fff;border:1px solid var(--border);border-radius:24px;padding:34px 40px}.defect-detail h2{font-size:28px;line-height:1.3;margin:20px 0 27px}.defect-detail dl{grid-template-columns:160px 1fr;row-gap:18px}.defect-detail dt{font-size:15px}.defect-detail dd{font-size:19px}.defect-detail b{display:block;color:var(--pine);font-size:17px;margin-top:26px}
.manual-steps{display:grid;grid-template-columns:1fr 40px 1fr 40px 1fr 40px 1fr;align-items:center;gap:8px;margin-top:60px}.manual-steps article{background:#fff;border:1px solid var(--border);border-radius:18px;height:230px;padding:28px}.manual-steps small{color:var(--clay);font-size:18px;font-weight:900}.manual-steps b{display:block;font-size:25px;margin:18px 0}.manual-steps p{font-size:19px;line-height:1.35;color:var(--muted)}.manual-steps i{font-size:31px;color:var(--pine);font-style:normal;text-align:center}.manual-bottom{display:grid;grid-template-columns:1.6fr 1fr;gap:25px;margin-top:36px}.manual-bottom article{background:var(--soft);border:1px solid var(--border);border-radius:18px;padding:24px 30px}.manual-bottom b{font-size:17px;color:var(--pine)}.manual-bottom p{font-size:21px;line-height:1.35;margin:10px 0 0}.manual-bottom .not-run{background:#fbf3ef;border-color:#e8c9bc}.manual-bottom .not-run b{display:inline-block;background:#f5e5dd;color:#9d5f4e;border-radius:22px;padding:7px 14px;font-size:15px}
.lesson-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:24px;margin-top:58px}.lesson-grid article{background:#fff;border:1px solid var(--border);border-radius:18px;padding:30px;min-height:220px}.lesson-grid small{color:var(--clay);font-size:18px;font-weight:900}.lesson-grid h2{font-size:28px;margin:18px 0 12px}.lesson-grid p{font-size:20px;line-height:1.4;color:var(--muted)}.limits{display:flex;align-items:center;gap:28px;background:var(--dark);border-radius:20px;color:#fff;padding:30px 36px;margin-top:34px}.limits b{color:var(--claylight);font-size:17px;letter-spacing:.14em}.limits p{font-size:19px;line-height:1.4;margin:0}
.close-pad{padding:95px 118px 120px}.close-pad .kicker{color:var(--claylight);font-size:19px}.close-pad h1{position:absolute;left:118px;top:220px;font-size:78px;line-height:1.08;color:#fff;margin:0;letter-spacing:-.03em}.close-pad p{position:absolute;left:122px;top:510px;color:#dce5d6;font-size:30px;line-height:1.4}.close-pad .thanks{position:absolute;left:122px;top:690px;background:#274f3c;border:1px solid #547564;border-radius:30px;padding:13px 25px;color:var(--claylight);font-size:18px;font-weight:900;letter-spacing:.12em}.close-pad h2{position:absolute;left:122px;top:790px;font-size:30px;color:#fff;margin:0}.close-photo{position:absolute;right:115px;top:215px;width:770px;height:610px;object-fit:cover;object-position:center;border-radius:28px;border:1px solid #547564}
@media print{html,body{overflow:visible;background:#fff}.frame{position:relative;opacity:1;page-break-after:always}.frame:last-child{page-break-after:auto}#hud,#progress,#notes-panel{display:none}}
"""

script = r"""
const frames=[...document.querySelectorAll('.frame')];
let current=0;
const stage=document.getElementById('stage');
const notesPanel=document.getElementById('notes-panel');
const notesContent=document.getElementById('notes-content');
function fit(){const s=Math.min(innerWidth/1920,innerHeight/1080);stage.style.transform='scale('+s+')';}
function show(i){current=Math.max(0,Math.min(frames.length-1,i));frames.forEach((f,j)=>f.classList.toggle('current',j===current));document.getElementById('counter').textContent=(current+1)+' / '+frames.length;document.getElementById('progress').style.width=((current+1)/frames.length*100)+'%';notesContent.innerHTML=frames[current].querySelector('.notes').innerHTML;}
function toggleNotes(){notesPanel.classList.toggle('visible');}
document.getElementById('prev').addEventListener('click',()=>show(current-1));
document.getElementById('next').addEventListener('click',()=>show(current+1));
document.getElementById('notes').addEventListener('click',toggleNotes);
addEventListener('resize',fit);
addEventListener('keydown',e=>{if(['ArrowRight','PageDown',' '].includes(e.key)){e.preventDefault();show(current+1);}else if(['ArrowLeft','PageUp'].includes(e.key)){e.preventDefault();show(current-1);}else if(e.key.toLowerCase()==='n'){toggleNotes();}else if(e.key==='Home'){show(0);}else if(e.key==='End'){show(frames.length-1);}else if(e.key==='Escape'){notesPanel.classList.remove('visible');}});
fit();show(0);
"""

html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Rafeek — DEPI Software Testing Capstone · 12 slides</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<style>""" + css + """</style>
</head>
<body>
<div id="progress"></div>
<div id="viewport"><main id="stage">""" + body + """</main></div>
<div id="notes-panel"><h2>Presenter notes</h2><div id="notes-content"></div></div>
<div id="hud"><button id="prev">← Previous</button><span id="counter">1 / 12</span><button id="notes">Notes (N)</button><button id="next">Next →</button></div>
<script>""" + script + """</script>
</body>
</html>
"""

OUT.write_text(html, encoding="utf-8")
print(f"Saved {OUT} ({len(slides)} slides)")
