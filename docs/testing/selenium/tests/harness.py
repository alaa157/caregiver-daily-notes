"""Selenium fixtures for the disposable local Caregiver application."""
from dataclasses import dataclass, field
from functools import partial
from hashlib import sha256
from http.client import HTTPConnection
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from threading import Event, Lock, Thread
from urllib.parse import urlsplit
from uuid import uuid4, uuid5, NAMESPACE_URL

from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

DATE = '2026-10-26'
MIXED = '  ملاحظة يومية / English text\nالسطر الثاني — 42  '
MED = {'name': 'QA sample item', 'dose': 'Fixture quantity A', 'schedule': 'Fixture slot B'}
SESSION_KEY = 'caregiver-auth-session-v1'
REC = '/app/recipients'
NOTES = '/app/notes'
PLANS = NOTES + '/plans'
SUMMARY = NOTES + '/summary'
ORIGINAL = 'article[aria-labelledby="original-note-title"] .note-field--wide dd'
ACTIVE = 'section[aria-labelledby="plans-active"]'
SUGGESTED = '.plan-suggestions'


def seed_id(profile, kind):
    return str(uuid5(NAMESPACE_URL, 'urn:depi:selenium:' + profile + ':' + kind))


class Backend:
    def __init__(self, port):
        self.port = int(port)

    def call(self, method, path, data=None, token=None, status=200):
        conn = HTTPConnection('127.0.0.1', self.port, timeout=20)
        headers = {'Content-Type': 'application/json'}
        if token:
            headers['Authorization'] = 'Bearer ' + token
        try:
            conn.request(method, path, json.dumps(data).encode() if data is not None else None, headers)
            response = conn.getresponse()
            body = response.read()
            assert response.status == status, f'{method} {urlsplit(path).path} returned {response.status}, expected {status}'
            return json.loads(body) if body else None
        finally:
            conn.close()


@dataclass(repr=False)
class Account:
    api: Backend
    email: str
    password: str = field(repr=False)
    token: str = field(repr=False)

    @classmethod
    def new(cls, api):
        email = f'qa-{uuid4().hex}@example.test'
        password = 'Fixture-' + uuid4().hex
        result = api.call('POST', '/api/auth/register', dict(email=email, password=password), status=201)
        return cls(api, email, password, result['token'])

    def get(self, path):
        return self.api.call('GET', path, token=self.token)

    def recipient(self, name='QA recipient / تجريبي'):
        return self.api.call('POST', '/api/recipients', {'name': name, 'relationship': 'Family'}, self.token, 201)['id']

    def note(self, recipient, text='Fixture observation', day=DATE, **fields):
        return self.api.call('POST', '/api/notes', dict(recipientId=recipient, date=day, freeText=text, **fields), self.token, 201)['id']

    def history(self, rid, start=DATE, end=DATE):
        return self.get(f'/api/notes?recipientId={rid}&from={start}&to={end}&size=100')

    def plans(self, rid):
        return self.get(f'/api/recipients/{rid}/plans/history')


@dataclass(frozen=True)
class Exchange:
    method: str
    path: str
    upstream_status: int | None
    browser_status: int | None
    body_digest: str
    idempotency_key: str
    period_days: int | None = None


class Gateway(ThreadingHTTPServer):
    """Each case has its own frontend origin and optional one-shot transport faults."""
    daemon_threads = True

    def __init__(self, dist, api):
        self.api = api
        self.events = []
        self.faults = {}
        self.lock = Lock()
        self.release = Event()
        super().__init__(('127.0.0.1', 0), partial(Handler, directory=str(dist)))
        self.url = f'http://127.0.0.1:{self.server_port}'
        self.thread = Thread(target=self.serve_forever, kwargs={'poll_interval': 0.05}, daemon=True)
        self.thread.start()

    def next_request(self, method, path, action):
        with self.lock:
            self.faults[method, path] = action

    def matches(self, method, path):
        with self.lock:
            return [e for e in self.events if e.method == method and e.path == path]

    def stop(self):
        self.release.set()
        self.shutdown()
        self.server_close()
        self.thread.join()


class Handler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def reply(self, status, body, content_type):
        self.send_response(status)
        self.send_header('Content-Type', content_type)
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        try:
            self.wfile.write(body)
        except (BrokenPipeError, ConnectionResetError):
            pass

    def proxy(self):
        gate = self.server
        path = urlsplit(self.path).path
        body = self.rfile.read(int(self.headers.get('Content-Length', '0')))
        with gate.lock:
            action = gate.faults.pop((self.command, path), None)
        upstream = None
        if action in ('unauthorized', 'unavailable'):
            status = 401 if action == 'unauthorized' else 503
            content_type = 'application/json'
            result = json.dumps({'code': 'UNAUTHORIZED' if status == 401 else 'UNAVAILABLE'}).encode()
        else:
            headers = {k: self.headers[k] for k in ('Content-Type', 'Authorization', 'Idempotency-Key', 'Accept') if k in self.headers}
            conn = HTTPConnection('127.0.0.1', gate.api.port, timeout=30)
            try:
                conn.request(self.command, self.path, body or None, headers)
                response = conn.getresponse()
                upstream = status = response.status
                content_type = response.getheader('Content-Type', 'application/json')
                result = response.read()
            finally:
                conn.close()
        days = json.loads(body).get('periodDays') if path == '/api/summaries' and self.command == 'POST' else None
        event = Exchange(self.command, path, upstream, None if action == 'lose_ack' else status,
                         sha256(body).hexdigest(), self.headers.get('Idempotency-Key', ''), days)
        with gate.lock:
            gate.events.append(event)
        if action == 'lose_ack':
            self.close_connection = True
            return
        if action == 'hold_ack':
            gate.release.wait(timeout=10)
        self.reply(status, result, content_type)

    def do_GET(self):
        path = urlsplit(self.path).path
        if path.startswith('/api/') or path == '/v3/api-docs':
            return self.proxy()
        if path == '/qa-blank':
            return self.reply(200, b'<!doctype html><title>QA setup</title>', 'text/html')
        if path in ('/', '/login', '/app') or path.startswith('/app/'):
            self.path = '/index.html'
        return super().do_GET()

    do_POST = do_PATCH = do_PUT = proxy


class Browser:
    def __init__(self, driver, gate, profile):
        self.driver = driver
        self.gate = gate
        self.lang, raw_width = profile.split('-')
        self.width = int(raw_width)
        self.wait = WebDriverWait(driver, 7, poll_frequency=0.08,
                                 ignored_exceptions=(NoSuchElementException, StaleElementReferenceException))
        # Native Chrome windows can have a minimum size. Size the CSS viewport precisely.
        driver.execute_cdp_cmd('Emulation.setDeviceMetricsOverride', {
            'width': self.width, 'height': 840, 'deviceScaleFactor': 1, 'mobile': False})
        driver.set_window_size(self.width, 840)
        self.visit('/qa-blank')
        driver.execute_script('sessionStorage.clear();localStorage.clear();localStorage.setItem("caregiver-language",arguments[0])', self.lang)
        assert driver.execute_script('return innerWidth') == self.width

    def visit(self, path):
        self.driver.get(self.gate.url + path)

    def el(self, css):
        return self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, css)), message='Visible element: ' + css)

    def all(self, css):
        return self.driver.find_elements(By.CSS_SELECTOR, css)

    def absent(self, css):
        self.wait.until(lambda _: not self.all(css), message='Expected removal: ' + css)

    def pointer_target(self, css):
        def ready(driver):
            element = driver.find_element(By.CSS_SELECTOR, css)
            if not (element.is_displayed() and element.is_enabled()):
                return False
            hit = driver.execute_script("""const e = arguments[0];
                e.scrollIntoView({block:'center', inline:'nearest', behavior:'instant'});
                // WebDriver clicks the first client rect. A wrapped inline link can
                // have an empty gap at the center of its overall bounding box.
                const r = e.getClientRects()[0];
                if (!r) return false;
                const x = (Math.max(0,r.left) + Math.min(innerWidth,r.right)) / 2;
                const y = (Math.max(0,r.top) + Math.min(innerHeight,r.bottom)) / 2;
                return e.contains(document.elementFromPoint(Math.floor(x), Math.floor(y)));""", element)
            return element if hit else False
        return self.wait.until(ready, message='Unobstructed pointer target: ' + css)

    def click(self, css):
        self.pointer_target(css).click()

    def fill(self, css, value):
        el = self.el(css)
        el.clear()
        if value:
            el.send_keys(value)

    def date(self, css, day):
        # Drive the actual date control without depending on the browser locale's date order.
        el = self.el(css)
        self.driver.execute_script("""const e=arguments[0];Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(e,arguments[1]);
          e.dispatchEvent(new Event('input',{bubbles:true})); e.dispatchEvent(new Event('change',{bubbles:true}));""", el, day)
        assert el.get_property('value') == day

    def select(self, css, value):
        self.wait.until(lambda _: any(o.get_attribute('value') == value for o in Select(self.el(css)).options), message='Available option for ' + css)
        Select(self.el(css)).select_by_value(value)

    def path(self):
        return urlsplit(self.driver.current_url).path

    def expect_path(self, path):
        self.wait.until(lambda _: self.path() == path, message='Expected route ' + path)

    def login(self, account, target='/app'):
        self.visit(target)
        self.credentials(account.email, account.password)
        self.el('.auth-logout')
        self.expect_path(urlsplit(target).path)

    def credentials(self, email, password):
        self.fill('#auth-email', email)
        self.fill('#auth-password', password)
        self.click('.auth-form [type=submit]')

    def recipient_create(self, name='QA recipient / تجريبي'):
        self.click(f'a[href="{REC}/new"]')
        self.fill('#recipient-name', name)
        self.fill('#recipient-relationship', 'Family')
        self.click('.recipient-form [type=submit]')
        self.el('.recipient-success')
        return self.path().split('/')[-1]

    def note_form(self, rid, text=MIXED):
        self.visit(NOTES + '/new')
        self.select('#note-recipientId', rid)
        self.date('#note-date', DATE)
        self.fill('#note-freeText', text)

    def save_note(self):
        self.click('.note-form [type=submit]')
        self.el(ORIGINAL)
        return self.path().split('/')[-1]

    def addendum(self, text):
        self.click('a[href$="/addenda/new"]')
        self.click('.note-form .note-field--wide [type=checkbox]')
        self.fill('#note-freeText', text)
        self.click('.note-form [type=submit]')
        self.el('.note-addenda article .note-field--wide dd')

    def on_summary(self, rid):
        self.visit(SUMMARY)
        self.select('#summary-recipient', rid)
        self.date('#summary-end', DATE)

    def summary(self, days=7):
        self.click(f'input[name="summary-period"][value="{days}"]')
        before = len(self.gate.matches('POST', '/api/summaries'))
        self.click('.summary-controls [type=submit]')
        self.wait.until(lambda _: len(self.gate.matches('POST', '/api/summaries')) > before)
        self.wait.until(lambda _: self.driver.find_element(By.CSS_SELECTOR, '.summary-controls [type=submit]').is_enabled())
        self.el('.summary-result')

    def generate_plan(self, rid):
        self.visit(PLANS + '?recipientId=' + rid)
        self.date('#plan-generation-end', DATE)
        self.click('.plan-generation [type=submit]')
        self.el(SUGGESTED + ' .plan-card')

    def decide_plan(self, action):
        self.click(SUGGESTED + ' li > .note-actions button:' + ('first-child' if action == 'accept' else 'nth-child(2)'))
        self.click('.plan-confirmation .button--primary')
        self.absent(SUGGESTED + ' .plan-card')

    def layout(self):
        values = self.driver.execute_script('return [innerWidth,document.documentElement.scrollWidth,document.documentElement.lang,document.documentElement.dir]')
        assert values[0] == self.width and values[1] <= self.width, f'Viewport and document widths: {values[:2]}'
        assert values[2:] == [self.lang, 'rtl' if self.lang == 'ar' else 'ltr']

    def switch(self):
        self.click('.language-toggle')
        self.lang = 'ar' if self.lang == 'en' else 'en'
        self.wait.until(lambda d: d.find_element(By.TAG_NAME, 'html').get_attribute('lang') == self.lang)

    def key(self, key):
        ActionChains(self.driver).send_keys(key).perform()

    def tab_to(self, css, max_tabs=35):
        goal = self.el(css)
        for _ in range(max_tabs + 1):
            if self.driver.switch_to.active_element == goal:
                return goal
            self.key(Keys.TAB)
        raise AssertionError('Keyboard focus did not reach ' + css)
