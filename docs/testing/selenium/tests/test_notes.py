from datetime import date, timedelta
from urllib.parse import parse_qs, urlsplit

from selenium.webdriver import ActionChains
from harness import DATE, MIXED, NOTES, ORIGINAL


def test_mt10_structured_note_fields(ui, owner):
    """All nine observation fields persist, including unchecked medication verification and zero pain."""
    rid = owner.recipient()
    ui.login(owner)
    ui.note_form(rid)
    fields = dict(mood='Calm', appetite='Usual', sleep='Restful', mobility='Independent',
                  medicationStatus='UNKNOWN', medicationVerified=False, painScore=0, fallReported=True, freeText=MIXED)
    for key in ('mood', 'appetite', 'sleep', 'mobility', 'painScore'):
        ui.fill('#note-' + key, str(fields[key]))
    for key in ('medicationStatus', 'medicationVerified', 'fallReported'):
        value = fields[key]
        ui.select('#note-' + key, str(value).lower() if isinstance(value, bool) else value)
    nid = ui.save_note()
    saved = owner.get('/api/notes/' + nid)
    assert {key: saved[key] for key in fields} == fields
    assert saved['recipientId'] == rid and saved['date'] == DATE
    assert len(ui.all('article[aria-labelledby="original-note-title"] dd')) == len(fields)
    assert ui.el(ORIGINAL).get_property('textContent') == MIXED


def test_mt11_invalid_note_remains_editable(ui, owner):
    """Missing recipient/date and pain 11 block saving. Correcting the same form saves exactly once."""
    rid = owner.recipient()
    ui.login(owner, NOTES + '/new')
    ui.date('#note-date', '')
    ui.fill('#note-painScore', '11')
    ui.click('.note-form [type=submit]')
    for field in ('painScore', 'recipientId', 'date'):
        assert ui.el(f'#note-{field}-error').text
    assert not ui.gate.matches('POST', '/api/notes')
    ui.select('#note-recipientId', rid)
    ui.date('#note-date', DATE)
    ui.fill('#note-painScore', '10')
    nid = ui.save_note()
    assert owner.get('/api/notes/' + nid)['painScore'] == 10
    assert len(ui.gate.matches('POST', '/api/notes')) == 1


def test_mt12_verbatim_bilingual_note(ui, owner):
    """Mixed text, spaces and newline survive reload with automatic text direction and a fitting layout."""
    rid = owner.recipient()
    ui.login(owner)
    ui.note_form(rid)
    ui.save_note()
    ui.driver.refresh()
    text = ui.el(ORIGINAL)
    assert text.get_property('textContent') == MIXED
    assert text.get_attribute('dir') == 'auto'
    assert text.value_of_css_property('white-space') in ('pre-wrap', 'break-spaces')
    ui.layout()


def test_mt13_separate_addendum(ui, owner):
    """A single selected-field addendum is linked to the saved note and the original remains exact."""
    rid = owner.recipient()
    nid = owner.note(rid, MIXED, mood='Calm')
    ui.login(owner, NOTES + '/' + nid)
    correction = 'Correction only / تصحيح'
    ui.addendum(correction)
    ui.driver.refresh()
    assert ui.el(ORIGINAL).get_property('textContent') == MIXED
    assert ui.el('.note-addenda .note-field--wide dd').get_property('textContent') == correction
    note = owner.get('/api/notes/' + nid)
    assert note['freeText'] == MIXED and note['mood'] == 'Calm'
    assert len(note['addenda']) == 1
    addendum = note['addenda'][0]
    assert addendum['id'] != nid and addendum['freeText'] == correction and addendum['mood'] is None


def test_mt14_lost_acknowledgement_and_saved_retry(ui, owner):
    """After a committed write loses its reply, Retry reuses the original key and payload. Only one note exists."""
    rid = owner.recipient()
    ui.login(owner)
    ui.note_form(rid)
    ui.gate.next_request('POST', '/api/notes', 'lose_ack')
    ui.click('.note-form [type=submit]')
    ui.el('.note-form [role=alert]')
    assert not ui.el('#note-freeText').is_enabled()
    retry = 'إعادة محاولة الحفظ نفسه' if ui.lang == 'ar' else 'Retry the same save'
    assert ui.el('.note-form [type=submit]').text == retry
    nid = ui.save_note()
    first, replay = ui.gate.matches('POST', '/api/notes')
    assert first.upstream_status == 201 and first.browser_status is None
    assert replay.upstream_status in (200, 201) and replay.browser_status == replay.upstream_status
    assert first.idempotency_key and first.idempotency_key == replay.idempotency_key
    assert first.body_digest == replay.body_digest
    history = owner.history(rid)
    assert history['totalElements'] == 1 and history['content'][0]['id'] == nid


def test_mt15_rapid_double_save(ui, owner):
    """A real double-click while the acknowledgement is held sends one POST and persists one note."""
    rid = owner.recipient()
    ui.login(owner)
    ui.note_form(rid)
    ui.gate.next_request('POST', '/api/notes', 'hold_ack')
    button = ui.pointer_target('.note-form [type=submit]')
    try:
        ActionChains(ui.driver).double_click(button).perform()
        ui.wait.until(lambda _: len(ui.gate.matches('POST', '/api/notes')) > 0)
        assert not button.is_enabled()
    finally:
        ui.gate.release.set()
    ui.el(ORIGINAL)
    assert len(ui.gate.matches('POST', '/api/notes')) == owner.history(rid)['totalElements'] == 1


def note_cards(ui):
    return {e.get_attribute('href').rsplit('/', 1)[-1] for e in ui.all('.history-note header a')}


def test_mt16_inclusive_history_filters_and_reset(ui, owner):
    """Filtering returns both boundary notes, excludes another recipient and outside date, and Reset restores defaults."""
    r1, r2 = owner.recipient('A fixture'), owner.recipient('B fixture')
    n1 = owner.note(r1, day='2026-10-10')
    n2 = owner.note(r1, day='2026-10-12')
    owner.note(r1, day='2026-10-09')
    owner.note(r2, day='2026-10-11')
    ui.login(owner, NOTES)
    default_dates = [ui.el('#history-' + name).get_property('value') for name in ('from', 'to')]
    ui.select('#history-recipient', r1)
    ui.date('#history-from', '2026-10-10')
    ui.date('#history-to', '2026-10-12')
    ui.click('.history-filters [type=submit]')
    ui.wait.until(lambda _: note_cards(ui) == {n1, n2})
    ui.click('.history-filters .button--secondary')
    ui.wait.until(lambda _: ui.el('#history-recipient').get_property('value') == '')
    assert [ui.el('#history-' + name).get_property('value') for name in ('from', 'to')] == default_dates
    assert 'recipientId' not in parse_qs(urlsplit(ui.driver.current_url).query)


def test_mt17_history_pagination_and_reload(ui, owner):
    """At page size 20, 22 distinct notes split 20/2 with the expected IDs, page and date range after reload."""
    rid = owner.recipient()
    ids = [owner.note(rid, day=(date(2026, 10, 1) + timedelta(days=n)).isoformat()) for n in range(22)]
    ui.login(owner, NOTES + f'?recipientId={rid}&from=2026-10-01&to=2026-10-22')
    ui.select('#history-page-size', '20')
    ui.wait.until(lambda _: note_cards(ui) == set(ids[2:]))
    ui.click('.history-pagination button:last-child')
    ui.wait.until(lambda _: note_cards(ui) == set(ids[:2]))
    filters = parse_qs(urlsplit(ui.driver.current_url).query)
    assert filters == {'page': ['1'], 'recipientId': [rid], 'from': ['2026-10-01'], 'to': ['2026-10-22']}
    ui.driver.refresh()
    ui.wait.until(lambda _: note_cards(ui) == set(ids[:2]))
    assert not ui.el('.history-pagination button:last-child').is_enabled()


def test_mt18_empty_failed_and_recovered_history(ui, owner):
    """An empty range shows an empty state. An injected read failure shows Retry, which restores the matching note."""
    rid = owner.recipient()
    nid = owner.note(rid)
    ui.login(owner, NOTES + '?from=2026-01-01&to=2026-01-01')
    assert ui.el('.history-results .feedback--empty').text
    ui.gate.next_request('GET', '/api/notes', 'unavailable')
    ui.visit(NOTES + f'?from={DATE}&to={DATE}')
    assert ui.el('.history-results .feedback--error').text
    ui.click('.history-results .feedback-retry')
    ui.wait.until(lambda _: note_cards(ui) == {nid})
    assert [e.browser_status for e in ui.gate.matches('GET', '/api/notes')][-2:] == [503, 200]
