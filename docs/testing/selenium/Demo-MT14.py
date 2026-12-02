"""Show MT-14 step by step using the installed DEPI Selenium suite."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from threading import Event, Lock, Thread
from urllib.parse import urlencode
import webbrowser


# Each stage displays a fresh crop of the real WebDriver viewport.
STEPS = {
    'form': ('حفظ ملاحظة يومية', 'كتب Selenium الملاحظة في النموذج العربي. في هذه التجربة سنحجب ردّ الخادم بعد أن يحفظ الملاحظة.', 'تنفيذ الحفظ'),
    'lost': ('تأكيد الحفظ لم يصل', 'أنشأ الخادم الملاحظة وأرجع HTTP 201. حجب الاختبار الردّ عن المتصفح، فظهرت رسالة توضّح أن نتيجة الحفظ غير مؤكدة.', 'إظهار زر إعادة المحاولة'),
    'retry': ('إعادة محاولة الحفظ', 'احتفظ النموذج بالنص وأوقف تعديله. يضغط Selenium على «إعادة محاولة الحفظ نفسه».', 'إعادة محاولة الحفظ'),
    'saved': ('وصل تأكيد الحفظ', 'ظهرت رسالة النجاح بعد المحاولة الثانية. نراجع سجل المستفيد لنتأكد من عدد الملاحظات التي حُفظت.', 'فحص السجل'),
    'history': ('ملاحظة واحدة في السجل', 'أرسل المتصفح الطلبين بنفس المفتاح وبنفس البيانات. تحقّق الاختبار من وجود ملاحظة واحدة، وطابق معرّفها مع الملاحظة المعروضة.', 'إنهاء العرض'),
}

PAGE = '''<!doctype html>
<html lang="ar" dir="rtl"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>MT-14 · Caregiver Daily Notes</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f4f3ed;color:#19352e;font-family:"DM Sans","Noto Sans Arabic",Tahoma,sans-serif}
header{max-width:1100px;margin:auto;display:flex;align-items:center;justify-content:space-between;gap:16px;padding:24px;border-bottom:1px solid #bac9bf}header b{color:#174d40}header span{font-size:.9rem;color:#405d52}
main{max-width:1100px;margin:0 auto;min-height:65vh;padding:36px 24px;display:grid;grid-template-columns:1fr minmax(280px,480px);align-items:center;gap:48px}
#stage{font-weight:700;color:#366956}h1{font-size:clamp(28px,4vw,48px);line-height:1.4;margin:12px 0}p{font-size:clamp(17px,2vw,22px);line-height:1.8;margin:12px 0 24px}
button{font:inherit;font-weight:bold;background:#185945;color:white;border:0;border-radius:8px;padding:12px 24px;cursor:pointer}button:disabled{background:#61756b;cursor:wait}
figure{margin:0}figcaption{color:#496356;font-size:14px;margin:8px 0}img{display:block;width:100%;max-height:67vh;object-fit:contain;object-position:center;border-radius:8px}img:not([src]){visibility:hidden}
@media(max-width:720px){main{grid-template-columns:1fr;gap:12px;padding-top:18px}header{padding:16px}img{max-height:50vh}}
</style>
<header><b dir="ltr">Caregiver Daily Notes</b><span dir="ltr">Selenium · MT-14</span></header>
<main><section><div id="stage"></div><h1 id="title">جاري تشغيل الاختبار</h1><p id="body" aria-live="polite">ستظهر خطوات الحفظ هنا عند جاهزية التطبيق.</p><button id="advance" hidden></button></section>
<figure><figcaption>لقطة من متصفح الاختبار أثناء التشغيل · عرض الصفحة ٣٢٠ بكسل</figcaption><img id="shot" alt="واجهة التطبيق بالعربية"></figure></main>
<script>
const el=id=>document.getElementById(id);
let step=0, closed=false;
async function refresh(){
  try{
    const r=await fetch('/step/'+step,{cache:'no-store'});
    if(r.status===200){
      const s=await r.json();step=s.index;el('stage').textContent=s.label;
      el('title').textContent=s.title;el('body').textContent=s.body;el('shot').src='data:image/png;base64,'+s.image;
      el('advance').textContent=s.button;el('advance').hidden=false;el('advance').disabled=false;
      el('advance').onclick=async()=>{
        el('advance').disabled=true;
        try{
          const response=await fetch('/next/'+s.index,{method:'POST'});
          if(!response.ok)throw new Error();
          if(s.last){closed=true;el('advance').hidden=true;el('stage').textContent='اكتمل الاختبار بنجاح';}
        }catch{el('advance').disabled=false;}
      };
    }
  }catch{if(!closed){el('stage').textContent='انقطع الاتصال بنافذة تشغيل الديمو';}}
  if(!closed)setTimeout(refresh,350);
}
refresh();
</script></html>'''


class Presenter:
    def __init__(self):
        self.lock = Lock()
        self.advance = Event()
        self.index = 0
        self.payload = b''

    def serve(self):
        presenter = self

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass

            def reply(self, status, data=b'', mime='text/plain'):
                self.send_response(status)
                self.send_header('Content-Type', mime)
                self.send_header('Content-Length', str(len(data)))
                self.send_header('Cache-Control', 'no-store')
                self.end_headers()
                if data:
                    self.wfile.write(data)

            def do_GET(self):
                if self.path == '/':
                    return self.reply(200, PAGE.encode('utf-8'), 'text/html; charset=utf-8')
                if not self.path.startswith('/step/'):
                    return self.reply(404)
                with presenter.lock:
                    changed = presenter.payload and self.path != f'/step/{presenter.index}'
                    payload = presenter.payload if changed else b''
                self.reply(200 if payload else 204, payload, 'application/json')

            def do_POST(self):
                with presenter.lock:
                    valid = presenter.index and self.path == f'/next/{presenter.index}'
                    if valid:
                        presenter.advance.set()
                self.reply(204 if valid else 409)

        return ThreadingHTTPServer(('127.0.0.1', 0), Handler)

    def show(self, key, png):
        index = list(STEPS).index(key) + 1
        title, body, button = STEPS[key]
        label = f'الخطوة {index} من {len(STEPS)}' if key != 'history' else 'اكتمل الاختبار بنجاح'
        with self.lock:
            self.advance.clear()
            self.index = index
            self.payload = json.dumps(dict(index=index, title=title, body=body, button=button,
                                          label=label, last=key=='history', image=png)).encode('utf-8')
        if not self.advance.wait(900) and key != 'history':
            raise TimeoutError('Demo closed after 15 minutes without a button press.')


def viewport_crop(ui, selector, pad=32):
    # Keep the actual 320 CSS pixel layout. Capture the relevant part for the projector.
    element = ui.el(selector)
    clip = ui.driver.execute_script("""
        const e=arguments[0], pad=arguments[1], height=350;
        e.scrollIntoView({block:'center',inline:'nearest',behavior:'instant'});
        const top=Math.max(0,Math.min(innerHeight-height,e.getBoundingClientRect().top-pad));
        return {x:Math.round(scrollX),y:Math.round(scrollY+top),width:innerWidth,height,scale:1};
    """, element, pad)
    return ui.driver.execute_cdp_cmd('Page.captureScreenshot', {
        'format':'png', 'clip':clip, 'fromSurface':True, 'captureBeyondViewport':False})['data']


def run_demo(project, show):
    sys.path.insert(0, str(project))
    from run import chrome_pair, java_home, pinned_repo, platform_ids
    from local_stack import running_stack
    from harness import Account, Backend, Browser, DATE, Gateway, NOTES
    from test_notes import test_mt14_lost_acknowledgement_and_saved_retry
    from selenium import webdriver
    from selenium.webdriver.chrome.service import Service

    class DemoBrowser(Browser):
        def note_form(self, rid, *args, **kwargs):
            super().note_form(rid, *args, **kwargs)
            self.recipient_id = rid
            show('form', viewport_crop(self, '#note-freeText', 74))

        def click(self, css):
            if css != '.note-form [type=submit]':
                return super().click(css)
            retry = bool(self.gate.matches('POST', '/api/notes'))
            if retry:
                show('retry', viewport_crop(self, css, 130))
            super().click(css)
            if not retry:
                self.el('.note-form [role=alert]')
                first, = self.gate.matches('POST', '/api/notes')
                assert first.upstream_status == 201 and first.browser_status is None
                show('lost', viewport_crop(self, '.note-error', 42))

        def save_note(self):
            nid = super().save_note()
            show('saved', viewport_crop(self, '.note-success', 35))
            return nid

    repo = pinned_repo(None)
    classpath = repo/'backend/target/selenium-classpath.txt'
    if not (repo/'web/dist/index.html').is_file() or not classpath.is_file():
        raise RuntimeError('Run Run-Selenium.cmd once in this folder to build the application.')
    jars = classpath.read_text().strip().split(os.pathsep)
    if any(not Path(jar).is_file() for jar in jars):
        raise RuntimeError('Run Run-Selenium.cmd --profiles ar-320 --workers 1 -k mt14 to restore the Java dependencies.')
    platform = platform_ids()
    java = java_home(*platform) / 'bin' / ('java.exe' if os.name == 'nt' else 'java')
    chrome_pair(*platform)
    options = webdriver.ChromeOptions()
    options.add_argument('--headless')
    options.add_argument('--disable-dev-shm-usage')
    if os.environ.get('QA_CHROME_NO_SANDBOX') == '1':
        options.add_argument('--no-sandbox')
    options.binary_location = os.environ['QA_CHROME_BINARY']
    with TemporaryDirectory(prefix='depi-mt14-') as logs:
        with running_stack(repo, str(java), ['ar-320'], Path(logs)) as settings:
            api = Backend(settings['QA_BACKEND_PORT'])
            gate = Gateway(repo/'web/dist', api)
            try:
                with webdriver.Chrome(options=options, service=Service(os.environ['QA_CHROMEDRIVER'])) as driver:
                    ui = DemoBrowser(driver, gate, 'ar-320')
                    driver.execute_cdp_cmd('Emulation.setDeviceMetricsOverride', {
                        'width':320, 'height':840, 'mobile':False, 'deviceScaleFactor':2})
                    owner = Account.new(api)
                    test_mt14_lost_acknowledgement_and_saved_retry(ui, owner)
                    note_id = ui.path().split('/')[-1]
                    ui.visit(NOTES+'?'+urlencode({'from':DATE, 'to':DATE, 'recipientId':ui.recipient_id}))
                    ui.el('.history-list li a[href$="/'+note_id+'"]')
                    assert len(ui.all('.history-list > li')) == 1
                    assert owner.history(ui.recipient_id)['totalElements'] == 1
                    show('history', viewport_crop(ui, '#history-results-title', 26))
            finally:
                gate.stop()


def main():
    project = Path(__file__).resolve().parent
    if not (project/'Run-Selenium.cmd').is_file():
        raise SystemExit('Place Demo-MT14.py next to Run-Selenium.cmd in the prepared project folder.')
    env = project/'.qa-cache/venv'
    if Path(sys.prefix).resolve() != env.resolve():
        python = env/('Scripts/python.exe' if os.name == 'nt' else 'bin/python')
        if not python.is_file():
            raise SystemExit('Prepare this folder first by running Run-Selenium.cmd.')
        return subprocess.call([str(python), str(Path(__file__).resolve())])
    presenter = Presenter()
    with presenter.serve() as server:
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            url = f'http://127.0.0.1:{server.server_port}/'
            print('Open this address to present MT-14:', url, flush=True)
            webbrowser.open(url)
            run_demo(project, presenter.show)
            print('MT-14 passed. One saved note.', flush=True)
        finally:
            server.shutdown()
            thread.join()
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
