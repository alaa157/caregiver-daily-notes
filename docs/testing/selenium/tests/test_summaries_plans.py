from datetime import date, timedelta
import os

from harness import Account, ACTIVE, DATE, MED, NOTES, PLANS, SUGGESTED, SUMMARY, seed_id


def test_mt19_summary_period_evidence_and_uncertainty(ui, owner):
    """Each requested period shows its inclusive start, a different matching boundary quote, source link and uncertainty."""
    rid = owner.recipient()
    end = date.fromisoformat(DATE)
    boundary = {}
    for days in (7, 14, 30, 31):
        start = (end - timedelta(days=days - 1)).isoformat()
        quote = f'Boundary fixture {days} / ملاحظة'
        boundary[days] = (start, quote, owner.note(rid, quote, day=start))
    ui.login(owner)
    ui.on_summary(rid)
    for days in (7, 14, 30):
        ui.summary(days)
        start, quote, note_id = boundary[days]
        ui.wait.until(lambda _: ui.el('blockquote').text == quote, message=f'Expected quote for {days} days')
        range_text = ui.el('.summary-result-heading').text
        assert start in range_text and DATE in range_text
        assert ui.el('.summary-evidence a').get_attribute('href').endswith(NOTES + '/' + note_id)
        assert 'Fixture context' in ui.el('.summary-uncertainties').text
    assert [e.period_days for e in ui.gate.matches('POST', '/api/summaries')] == [7, 14, 30]


def test_mt20_provider_failure_preserves_safety(ui, owner):
    """A flagged note displays HIGH safety with a generated summary and after the local provider returns 503."""
    rid = owner.recipient()
    nid = owner.note(rid, 'Flagged fixture', fallReported=True)
    ui.login(owner)
    ui.on_summary(rid)
    ui.summary()
    assert ui.el('blockquote').text == 'Flagged fixture'
    assert 'HIGH' in ui.el('.summary-safety').text
    owner.api.call('POST', f'/api/notes/{nid}/addenda', {'freeText': 'PROVIDER_UNAVAILABLE_FIXTURE'}, owner.token, 201)
    ui.summary()
    msg = ui.el('.summary-notice[role=status]').text
    assert ('غير متاح' if ui.lang == 'ar' else 'unavailable') in msg
    assert 'HIGH' in ui.el('.summary-safety').text
    assert not ui.all('blockquote')
    assert ui.el('#summary-disclaimer').is_displayed()


def test_mt21_disclaimers_on_both_screens(ui, owner):
    """The summary and plan screens display their localized care-support disclaimer, including after generation."""
    rid = owner.recipient()
    owner.note(rid)
    ui.login(owner)
    ui.on_summary(rid)
    footer = 'معلومات لدعم الرعاية فقط، وليست نصيحة طبية.' if ui.lang == 'ar' else 'Care-support information only. Not medical advice.'
    assert ui.el('.footer-note').text == footer
    assert ('ليس تشخيص' if ui.lang == 'ar' else 'not a diagnosis') in ui.el('#summary-disclaimer').text
    ui.generate_plan(rid)
    assert ui.el('.footer-note').text == footer
    assert ('للقراءة فقط' if ui.lang == 'ar' else 'read-only') in ui.el('.plan-lock').text


def test_mt22_review_accept_reload_and_provenance(ui, owner):
    """A generated plan stays pending until confirmed. Its accepted version, evidence and source survive reload."""
    rid = owner.recipient()
    nid = owner.note(rid, 'Source for plan')
    ui.login(owner)
    ui.generate_plan(rid)
    proposal, = owner.plans(rid)
    assert proposal['status'] == 'SUGGESTED' and proposal['sourceType'] == 'AI_GENERATED'
    ui.click(SUGGESTED + ' li > .note-actions button:first-child')
    assert ui.el('.plan-confirmation').text and owner.plans(rid)[0]['status'] == 'SUGGESTED'
    ui.click('.plan-confirmation .button--primary')
    active_label = 'مقبول' if ui.lang == 'ar' else 'Accepted'
    ui.wait.until(lambda _: ui.el(ACTIVE + ' .plan-status').text == active_label)
    ui.driver.refresh()
    assert ui.el(ACTIVE + ' .plan-status').text == active_label
    saved, = owner.plans(rid)
    assert saved['id'] == proposal['id'] and saved['status'] == 'ACCEPTED'
    assert saved['sourceSummaryId'].startswith('summary-sha256:')
    assert ui.el(ACTIVE + ' .plan-provenance a').get_attribute('href').endswith(NOTES + '/' + nid)
    assert ui.el(f'#plan-history-{saved["id"]} summary .plan-status').text == active_label


def test_mt23_edit_plan_preserves_nonempty_medications(ui, api, profile):
    """A reviewed edit creates a new version. The original and the displayed medication name, dose and schedule are preserved."""
    email = f'meds-{profile}@example.test'
    password = os.environ['QA_SEED_PASSWORD']
    token = api.call('POST', '/api/auth/login', {'email': email, 'password': password})['token']
    owner = Account(api, email, password, token)
    rid = seed_id(profile, 'recipient')
    owner.note(rid, 'Medication preservation fixture')
    ui.login(owner)
    ui.generate_plan(rid)
    source = owner.plans(rid)[0]
    assert source['status'] == 'SUGGESTED'
    assert source['structuredContent']['medications'] == [MED]
    section = ui.el(SUGGESTED + ' .plan-medications')
    assert all(value in section.text for value in MED.values())
    assert not ui.all(SUGGESTED + ' .plan-medications :is(input,textarea,select,[contenteditable=true])')
    ui.click(SUGGESTED + ' li > .note-actions button:nth-child(3)')
    inputs = ui.all('.plan-editor input')
    assert len(inputs) == 1 and inputs[0].get_attribute('id').endswith('withinDays')
    ui.fill('.plan-editor input', '10')
    ui.click('.plan-editor [type=submit]')
    assert [e.text for e in ui.all('.plan-editor .plan-confirmation dd')] == ['7', '10']
    ui.click('.plan-editor .plan-confirmation .button--primary')
    ui.absent('.plan-editor')
    edited, original, *_ = owner.plans(rid)
    assert edited['status'] == 'EDITED_AND_ACCEPTED' and original['status'] == 'ARCHIVED'
    assert edited['sourcePlanId'] == source['id'] == original['id']
    assert edited['version'] > original['version'] and original['content'] == source['content']
    assert edited['structuredContent']['changes'][0]['params'] == {'withinDays': '10'}
    assert edited['structuredContent']['medications'] == [MED]
    ui.driver.refresh()
    assert all(value in ui.el(ACTIVE + ' .plan-medications').text for value in MED.values())
    ui.click(ACTIVE + f' a[href="#plan-history-{original["id"]}"]')
    assert ui.el(f'#plan-history-{original["id"]}').get_property('open')


def test_mt24_dismissal_stays_in_history(ui, owner):
    """Dismissing a proposal removes it from suggestions, leaves no active plan and keeps its dismissed history row."""
    rid = owner.recipient()
    owner.note(rid)
    ui.login(owner)
    ui.generate_plan(rid)
    pending, = owner.plans(rid)
    ui.decide_plan('dismiss')
    ui.driver.refresh()
    label = 'مرفوض' if ui.lang == 'ar' else 'Dismissed'
    assert ui.el(f'#plan-history-{pending["id"]} summary .plan-status').text == label
    assert not ui.all(SUGGESTED + ' .plan-card') and not ui.all(ACTIVE + ' .plan-card')
    saved, = owner.plans(rid)
    assert saved['status'] == 'DISMISSED' and saved['id'] == pending['id']
