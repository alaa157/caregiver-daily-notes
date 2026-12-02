"""Execute the Selenium cases on a fresh local stack and export auditable run evidence."""
import argparse
import csv
from datetime import datetime, timezone
from importlib.metadata import version
import json
import os
from pathlib import Path
import platform
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
import xml.etree.ElementTree as ET

from local_stack import running_stack

BASELINE = '30b01f08bc51c8da2ed11bbc89dba1f3a73dfbe7'
PROFILES = [f'{lang}-{width}' for lang in ('en', 'ar') for width in (1280, 768, 390, 320)]


def execute(repo, java, results, profiles, workers, selected=''):
    results = results.resolve()
    results.mkdir(parents=True, exist_ok=True)
    start = datetime.now(timezone.utc)
    with TemporaryDirectory(prefix='selenium-evidence-') as scratch:
        with running_stack(repo, java, profiles, results) as settings:
            env = os.environ | settings | dict(QA_PROFILES=','.join(profiles), QA_EVIDENCE_DIR=scratch)
            command = [sys.executable, '-m', 'pytest', 'tests', '-q', '--tb=short',
                       '--junitxml=' + str(results / 'junit.xml'), '-o', 'junit_suite_name=DEPI Selenium']
            if workers > 1:
                command.extend(['-n', str(workers)])
            if selected:
                command.extend(['-k', selected])
            status = subprocess.run(command, env=env, cwd=Path(__file__).parent).returncode
        drivers = [json.loads(p.read_text()) for p in sorted(Path(scratch).glob('browser-*.json'))]
    if not (results / 'junit.xml').is_file():
        raise RuntimeError('pytest did not produce a JUnit report')
    cases = []
    for case in ET.parse(results / 'junit.xml').iter('testcase'):
        match = re.fullmatch(r'test_mt(\d+)_(.+)\[(en|ar)-(\d+)\]', case.get('name', ''))
        if not match:
            if case.find('error') is not None:
                raise RuntimeError('Test collection failed. See junit.xml.')
            continue
        number, title, language, width = match.groups()
        outcome = next((tag for tag in ('error', 'failure', 'skipped') if case.find(tag) is not None), 'passed')
        cases.append(dict(case_id=f'MT-{number}', test=title, language=language, viewport_css_px=int(width),
                          result=outcome, seconds=float(case.get('time', 0))))
    cases.sort(key=lambda c: (c['case_id'], c['language'] != 'en', -c['viewport_css_px']))
    if cases:
        with (results / 'executions.csv').open('w', encoding='utf-8-sig', newline='') as handle:
            writer = csv.DictWriter(handle, fieldnames=list(cases[0]))
            writer.writeheader()
            writer.writerows(cases)
    end = datetime.now(timezone.utc)
    browser = drivers[0] if drivers else {}
    if any(record != browser for record in drivers):
        raise RuntimeError('Browser and driver versions differed between workers')
    runtime = subprocess.run([java, '-version'], capture_output=True, text=True, check=True)
    summary = dict(project='DEPI Caregiver Daily Notes', revision=BASELINE,
                   started_utc=start.isoformat(), finished_utc=end.isoformat(),
                   elapsed_seconds=round((end-start).total_seconds(), 2), profiles=profiles,
                   cases=len({c['case_id'] for c in cases}), executions=len(cases),
                   outcomes={k: sum(c['result']==k for c in cases) for k in ('passed','failure','error','skipped')},
                   selenium=version('selenium'), pytest=version('pytest'), python=platform.python_version(),
                   os=platform.system(), java=(runtime.stderr or runtime.stdout).splitlines()[0], **browser,
                   backend='Local Spring Boot / disposable H2, PostgreSQL mode', ai='Repository loopback synthetic provider')
    (results / 'run.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    if not selected and len(cases) != len(profiles) * 27:
        raise RuntimeError('The complete 27-case matrix did not execute. See junit.xml.')
    return status


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--repo', required=True, type=Path)
    parser.add_argument('--java', default='java')
    parser.add_argument('--results', required=True, type=Path)
    parser.add_argument('--profiles', default=','.join(PROFILES))
    parser.add_argument('--workers', default=2, type=int)
    parser.add_argument('-k', default='')
    args = parser.parse_args()
    sys.exit(execute(args.repo.resolve(), args.java, args.results, args.profiles.split(','), args.workers, args.k))
