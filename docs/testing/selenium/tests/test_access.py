from datetime import datetime

from harness import Account, NOTES, ORIGINAL, REC, SESSION_KEY


def test_mt01_protected_deep_link(ui):
    """The signed-out deep link lands on sign-in before any recipient data request."""
    ui.visit(REC)
    ui.el('#auth-email')
    ui.expect_path('/login')
    assert not ui.all('.recipient-card,.recipient-details,.auth-logout')
    assert not ui.gate.matches('GET', '/api/recipients')
    ui.layout()


def test_mt02_rejected_then_valid_login(ui, owner):
    """An incorrect password produces the localized error, then valid login opens the workspace."""
    ui.visit('/app')
    ui.credentials(owner.email, 'Deliberately-wrong-fixture')
    msg = ui.el('.auth-error').text
    assert ('غير صحيحة' if ui.lang == 'ar' else 'incorrect') in msg
    assert ui.el('#auth-password').get_property('value') == ''
    ui.credentials(owner.email, owner.password)
    ui.el('.auth-logout')
    ui.expect_path('/app')
    assert [e.upstream_status for e in ui.gate.matches('POST', '/api/auth/login')] == [401, 200]


def test_mt03_login_validation(ui):
    """Empty and malformed inputs receive field errors without sending a login request."""
    ui.visit('/login')
    ui.click('.auth-submit')
    assert ui.el('#auth-email-error').text and ui.el('#auth-password-error').text
    ui.fill('#auth-email', 'invalid-address')
    ui.fill('#auth-password', 'Fixture-value')
    ui.click('.auth-submit')
    assert ui.el('#auth-email').get_attribute('aria-invalid') == 'true'
    assert ui.el('#auth-email-error').text
    ui.expect_path('/login')
    assert not ui.gate.matches('POST', '/api/auth/login')


def test_mt04_reload_logout_and_revisit(ui, owner):
    """Reload restores the session. Logout clears the tab session and a private deep link redirects."""
    ui.login(owner, REC)
    ui.driver.refresh()
    ui.el('.auth-logout')
    ui.expect_path(REC)
    assert ui.driver.execute_script('return !!sessionStorage.getItem(arguments[0])', SESSION_KEY)
    ui.click('.auth-logout')
    ui.el('#auth-email')
    assert not ui.driver.execute_script('return !!sessionStorage.getItem(arguments[0])', SESSION_KEY)
    ui.visit(REC)
    ui.el('.auth-form')
    ui.expect_path('/login')


def test_mt05_rejected_session(ui, owner):
    """A single synthetic 401 on a protected read clears the session and displays the expiry notice."""
    ui.login(owner)
    ui.gate.next_request('GET', '/api/recipients', 'unauthorized')
    ui.click('nav a[href="/app/recipients"]')
    ui.el('.auth-form')
    ui.expect_path('/login')
    assert ('انتهت صلاحية' if ui.lang == 'ar' else 'expired') in ui.el('.notice[role=alert]').text
    assert not ui.driver.execute_script('return !!sessionStorage.getItem(arguments[0])', SESSION_KEY)
    assert [e.browser_status for e in ui.gate.matches('GET', '/api/recipients')] == [401]


def test_mt06_create_recipient_with_committed_timestamps(ui, owner):
    """A single UI submission creates one recipient and both detail timestamps match committed data."""
    ui.login(owner, REC)
    rid = ui.recipient_create('Selenium / مستفيد')
    record = owner.get('/api/recipients/' + rid)
    assert ui.el('.recipient-record-heading h2').text == record['name'] == 'Selenium / مستفيد'
    assert ui.el('.recipient-details dd bdi').text == record['relationship'] == 'Family'
    dates = [t.get_attribute('datetime') for t in ui.all('.recipient-details time')]
    assert dates == [record['createdAt'], record['updatedAt']]
    assert all(datetime.fromisoformat(value.replace('Z', '+00:00')).tzinfo for value in dates)
    assert [r['id'] for r in owner.get('/api/recipients')] == [rid]
    assert len(ui.gate.matches('POST', '/api/recipients')) == 1


def test_mt07_edit_and_reload_recipient(ui, owner):
    """Name and relationship persist after editing and reloading. The form offers only those two fields."""
    rid = owner.recipient()
    ui.login(owner, REC + '/' + rid)
    ui.click('a[href$="/edit"]')
    ui.el('#recipient-name')
    assert {e.get_attribute('name') for e in ui.all('.recipient-form input')} == {'name', 'relationship'}
    ui.fill('#recipient-name', 'Updated / مُحدّث')
    ui.fill('#recipient-relationship', 'Relative')
    ui.click('.recipient-form [type=submit]')
    ui.el('.recipient-success')
    ui.driver.refresh()
    assert ui.el('.recipient-record-heading h2').text == 'Updated / مُحدّث'
    assert ui.el('.recipient-details dd bdi').text == 'Relative'


def test_mt08_cancel_then_deactivate_and_keep_history(ui, owner):
    """Cancel retains active status. After confirmation the recipient is read-only and the historical note is intact."""
    rid = owner.recipient()
    nid = owner.note(rid, 'Preserved synthetic history')
    ui.login(owner, REC + '/' + rid)
    ui.click('.recipient-danger-outline')
    ui.click('dialog .button--secondary')
    ui.absent('dialog')
    assert owner.get('/api/recipients/' + rid)['active']
    ui.click('.recipient-danger-outline')
    ui.click('dialog .recipient-danger')
    ui.el('.recipient-status--inactive')
    assert not owner.get('/api/recipients/' + rid)['active']
    ui.visit(REC + '/' + rid + '/edit')
    ui.el('.recipient-inactive-notice')
    assert not ui.all('.recipient-form')
    ui.visit(NOTES + '/' + nid)
    assert ui.el(ORIGINAL).get_property('textContent') == 'Preserved synthetic history'


def test_mt09_second_caregiver_sees_only_own_records(ui, owner, api):
    """The second synthetic caregiver sees only their own recipient and receives a generic missing-record response for the owner's fixture."""
    first_id = owner.recipient('Private fixture A')
    second = Account.new(api)
    second.recipient('Visible fixture B')
    ui.login(second, REC)
    assert ui.el('.recipient-card h2').text == 'Visible fixture B'
    assert len(ui.all('.recipient-card')) == 1
    ui.visit(REC + '/' + first_id)
    assert ui.el('.feedback--error').text
    assert 'Private fixture A' not in ui.el('main').text
    assert not ui.all('.recipient-details,.recipient-form')
    assert [e.upstream_status for e in ui.gate.matches('GET', '/api/recipients/' + first_id)] == [404]
