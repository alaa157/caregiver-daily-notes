import os
import json
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

from harness import Account, Backend, Browser, Gateway


def pytest_generate_tests(metafunc):
    if 'profile' in metafunc.fixturenames:
        profiles = os.environ.get('QA_PROFILES', 'en-1280,en-768,en-390,en-320,ar-1280,ar-768,ar-390,ar-320')
        metafunc.parametrize('profile', profiles.split(','))


@pytest.fixture(scope='session')
def api():
    return Backend(os.environ['QA_BACKEND_PORT'])


@pytest.fixture(scope='session')
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument('--headless')
    options.add_argument('--disable-dev-shm-usage')
    if os.environ.get('QA_CHROME_NO_SANDBOX') == '1':
        options.add_argument('--no-sandbox')
    if os.environ.get('QA_CHROME_BINARY'):
        options.binary_location = os.environ['QA_CHROME_BINARY']
    instance = webdriver.Chrome(options=options, service=Service(os.environ.get('QA_CHROMEDRIVER')))
    evidence = Path(os.environ['QA_EVIDENCE_DIR'])
    worker = os.environ.get('PYTEST_XDIST_WORKER', 'main')
    capabilities = instance.capabilities
    (evidence / f'browser-{worker}.json').write_text(json.dumps({
        'browser': capabilities['browserName'], 'browser_version': capabilities['browserVersion'],
        'driver_version': capabilities['chrome']['chromedriverVersion'].split()[0]}), encoding='utf-8')
    instance.set_page_load_timeout(18)
    try:
        yield instance
    finally:
        instance.quit()


@pytest.fixture
def ui(driver, api, profile):
    gate = Gateway(Path(os.environ['QA_APP_DIR']) / 'web/dist', api)
    try:
        yield Browser(driver, gate, profile)
    finally:
        gate.stop()


@pytest.fixture
def owner(api):
    return Account.new(api)
