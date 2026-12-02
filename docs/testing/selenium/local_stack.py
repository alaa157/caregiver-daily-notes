"""Start and tear down the real Java application, H2 and the project's synthetic AI provider."""
from contextlib import contextmanager
import importlib.util
import json
import os
from pathlib import Path
import secrets
import socket
import subprocess
import sys
from tempfile import TemporaryDirectory
from threading import Thread
import time
from http.client import HTTPConnection
from http.server import ThreadingHTTPServer

import bcrypt

sys.path.insert(0, str(Path(__file__).parent / 'tests'))
from harness import MED, seed_id


def seed_baselines(folder, profiles, password):
    # The backend only carries forward existing medications. Seed a real, nonempty
    # accepted version per profile using a test-only Flyway afterMigrate callback.
    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
    doc = json.dumps(dict(schemaVersion=1, changes=[], medications=[MED]))
    statements = []
    for profile in profiles:
        caregiver, recipient, plan = [seed_id(profile, kind) for kind in ('account', 'recipient', 'plan')]
        statements.extend([
            f"INSERT INTO caregivers(id,email,password_hash) VALUES ('{caregiver}','meds-{profile}@example.test','{hashed}');",
            f"INSERT INTO care_recipients(id,caregiver_id,name) VALUES ('{recipient}','{caregiver}','Medication fixture');",
            "INSERT INTO care_plan_versions(id,recipient_id,version_number,status,content,source_type,active_accepted_key) "
            f"VALUES ('{plan}','{recipient}',1,'ACCEPTED','{doc}','AI_GENERATED',TRUE);"
        ])
    (folder / 'afterMigrate.sql').write_text('\n'.join(statements), encoding='utf-8')


@contextmanager
def running_stack(repo, java, profiles, results):
    provider_source = repo / 'web/src/tests/summary-live/synthetic_provider.py'
    spec = importlib.util.spec_from_file_location('depi_test_provider', provider_source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    provider = ThreadingHTTPServer(('127.0.0.1', 0), module.Provider)
    thread = Thread(target=provider.serve_forever, daemon=True)
    thread.start()
    try:
        with TemporaryDirectory(prefix='depi-selenium-') as temp:
            root = Path(temp)
            password = secrets.token_hex(16)
            seed_baselines(root, profiles, password)
            with socket.socket() as sock:
                sock.bind(('127.0.0.1', 0))
                port = sock.getsockname()[1]
            target = repo / 'backend/target'
            jars = (target / 'selenium-classpath.txt').read_text().strip()
            env = os.environ | dict(SERVER_ADDRESS='127.0.0.1', SERVER_PORT=str(port),
                JWT_SECRET=secrets.token_hex(32), SPRING_DATASOURCE_URL='jdbc:h2:mem:selenium;MODE=PostgreSQL;DB_CLOSE_DELAY=-1',
                SPRING_DATASOURCE_DRIVER_CLASS_NAME='org.h2.Driver', SPRING_DATASOURCE_USERNAME='sa', SPRING_DATASOURCE_PASSWORD='',
                SPRING_FLYWAY_PLACEHOLDER_REPLACEMENT='false',
                SPRING_FLYWAY_LOCATIONS='classpath:db/migration,filesystem:' + root.as_posix(),
                LLM_BASE_URL=f'http://127.0.0.1:{provider.server_port}', LLM_API_KEY='', LLM_BACKUP_API_KEY='',
                LLM_BACKUP_BASE_URL=f'http://127.0.0.1:{provider.server_port}', LLM_MAX_ATTEMPTS='1')
            results.mkdir(parents=True, exist_ok=True)
            with (results / 'backend.log').open('w', encoding='utf-8') as log:
                process = subprocess.Popen([java, '-Xmx640m', '-XX:ActiveProcessorCount=4', '-cp',
                    str(target / 'classes') + os.pathsep + jars, 'com.caregiver.config.CaregiverApplication'],
                    cwd=repo, env=env, stdout=log, stderr=subprocess.STDOUT)
                try:
                    for _ in range(120):
                        if process.poll() is not None:
                            raise RuntimeError('Spring exited during startup. Inspect backend.log.')
                        conn = HTTPConnection('127.0.0.1', port, timeout=2)
                        try:
                            conn.request('GET', '/v3/api-docs')
                            response = conn.getresponse()
                            if response.status == 200 and 'openapi' in json.loads(response.read()):
                                break
                        except (OSError, ValueError):
                            pass
                        finally:
                            conn.close()
                        time.sleep(0.5)
                    else:
                        raise RuntimeError('Spring startup deadline reached. Inspect backend.log.')
                    yield {'QA_BACKEND_PORT': str(port), 'QA_APP_DIR': str(repo), 'QA_SEED_PASSWORD': password}
                finally:
                    process.terminate()
                    try:
                        process.wait(timeout=10)
                    except subprocess.TimeoutExpired:
                        process.kill()
                        process.wait()
    finally:
        provider.shutdown()
        provider.server_close()
        thread.join()
