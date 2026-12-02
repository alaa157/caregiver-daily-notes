from selenium.webdriver import Keys
from harness import ACTIVE, DATE, MIXED, NOTES, ORIGINAL, PLANS, REC


def test_mt25_language_switch_preserves_draft_and_layout(ui, owner):
    """Switching languages twice keeps the draft, selection, direction and controls inside the measured viewport."""
    rid = owner.recipient()
    ui.login(owner)
    ui.note_form(rid)
    for _ in range(2):
        ui.switch()
        ui.layout()
        assert ui.el('#note-freeText').get_property('value') == MIXED
        assert ui.el('#note-recipientId').get_property('value') == rid
        assert ui.el('#note-date').get_property('value') == DATE
        assert ui.driver.execute_script("""return [...document.querySelectorAll('.note-form input,.note-form select,.note-form textarea,.note-form button')].every(e=>{
            const r=e.getBoundingClientRect();return r.width>0 && r.left>=-1 && r.right<=innerWidth+1})""")
    nid = ui.save_note()
    assert owner.get('/api/notes/' + nid)['freeText'] == MIXED
    assert len(ui.gate.matches('POST', '/api/notes')) == 1


def test_mt26_keyboard_login_form_and_confirmation(ui, owner):
    """The keyboard reaches login, completes the recipient form, and traps and restores visible focus in the dialog."""
    ui.visit(REC)
    email = ui.tab_to('#auth-email')
    assert email.value_of_css_property('outline-style') != 'none'
    email.send_keys(owner.email, Keys.TAB)
    password = ui.el('#auth-password')
    assert ui.driver.switch_to.active_element == password
    password.send_keys(owner.password)
    ui.tab_to('.auth-submit').send_keys(Keys.ENTER)
    ui.tab_to(f'a[href="{REC}/new"]').send_keys(Keys.ENTER)
    name = ui.tab_to('#recipient-name')
    name.send_keys('Keyboard fixture', Keys.TAB)
    relationship = ui.el('#recipient-relationship')
    assert ui.driver.switch_to.active_element == relationship
    relationship.send_keys('Family')
    ui.tab_to('.recipient-form [type=submit]').send_keys(Keys.ENTER)
    ui.el('.recipient-success')
    trigger = ui.tab_to('.recipient-danger-outline')
    trigger.send_keys(Keys.ENTER)
    cancel = ui.el('dialog .button--secondary')
    ok = ui.el('dialog .recipient-danger')
    ui.wait.until(lambda d: d.switch_to.active_element == cancel)
    ui.key(Keys.TAB)
    assert ui.driver.switch_to.active_element == ok and ok.value_of_css_property('outline-style') != 'none'
    ui.key(Keys.TAB)
    assert ui.driver.switch_to.active_element == cancel
    ui.key(Keys.ESCAPE)
    ui.absent('dialog')
    assert ui.driver.switch_to.active_element == trigger
    assert owner.get('/api/recipients')[0]['active']


def test_mt27_caregiver_journey(ui, owner):
    """Login, creation, correction, filtered history, cited summary, accepted plan, deactivation and logout complete in one browser session."""
    ui.login(owner)
    ui.click('nav a[href="/app/recipients"]')
    rid = ui.recipient_create('Journey / رحلة')
    ui.click('nav a[href="/app"]')
    ui.click('a[href="/app/notes/new"]')
    ui.select('#note-recipientId', rid)
    ui.date('#note-date', DATE)
    ui.fill('#note-freeText', MIXED)
    ui.select('#note-fallReported', 'true')
    nid = ui.save_note()
    correction = 'Linked correction / تصحيح'
    ui.addendum(correction)
    assert ui.el(ORIGINAL).get_property('textContent') == MIXED
    ui.click('nav a[href="/app/notes"]')
    ui.select('#history-recipient', rid)
    ui.date('#history-from', DATE)
    ui.date('#history-to', DATE)
    ui.click('.history-filters [type=submit]')
    ui.click(f'#history-toggle-{nid}')
    assert ui.el('.history-correction .note-field--wide dd').get_property('textContent') == correction
    ui.click('nav a[href="/app/notes/summary"]')
    ui.select('#summary-recipient', rid)
    ui.date('#summary-end', DATE)
    ui.summary()
    assert ui.el('blockquote').text == MIXED.splitlines()[0].strip()
    assert ui.el('.summary-evidence a').get_attribute('href').endswith(NOTES + '/' + nid)
    assert 'HIGH' in ui.el('.summary-safety').text
    ui.click('nav a[href="/app/notes/plans"]')
    ui.select('#plans-recipient', rid)
    ui.date('#plan-generation-end', DATE)
    ui.click('.plan-generation [type=submit]')
    ui.el('.plan-suggestions .plan-card')
    ui.decide_plan('accept')
    ui.driver.refresh()
    assert ui.el(ACTIVE + ' .plan-status').text == ('مقبول' if ui.lang == 'ar' else 'Accepted')
    ui.click('nav a[href="/app/recipients"]')
    ui.click(f'.recipient-card a[href="{REC}/{rid}"]')
    ui.click('.recipient-danger-outline')
    ui.click('dialog .recipient-danger')
    ui.el('.recipient-status--inactive')
    saved = owner.get('/api/notes/' + nid)
    assert saved['freeText'] == MIXED and [a['freeText'] for a in saved['addenda']] == [correction]
    assert [p['status'] for p in owner.plans(rid)] == ['ACCEPTED']
    ui.click('.auth-logout')
    ui.el('#auth-email')
    ui.visit(PLANS)
    ui.el('#auth-email')
    ui.expect_path('/login')
    ui.layout()
