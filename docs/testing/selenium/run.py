"""One command to prepare the pinned application and run its Selenium QA suite."""
import argparse
from contextlib import contextmanager
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import shutil
import stat
import subprocess
import sys
import tarfile
from tempfile import TemporaryDirectory
from urllib.parse import urlparse
from urllib.request import Request, urlopen
import venv
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parent
CACHE = ROOT / '.qa-cache'
BASELINE = '30b01f08bc51c8da2ed11bbc89dba1f3a73dfbe7'
REPO_URL = 'https://github.com/alaa157/caregiver-daily-notes'
CHROME = '158.0.8127.88'
MAVEN = '3.9.11'
NODE = '22.16.0'
PROFILES = [f'{lang}-{width}' for lang in ('en', 'ar') for width in (1280, 768, 390, 320)]
WIN = os.name == 'nt'


def read_url(url):
    with urlopen(Request(url, headers={'User-Agent': 'DEPI-Selenium-QA'}), timeout=90) as stream:
        return stream.read()


def fetch_archive(url, target, checksum=None, algorithm='sha256'):
    if target.is_dir():
        return target
    with TemporaryDirectory(dir=CACHE) as tmp:
        tmp = Path(tmp)
        archive = tmp / 'download'
        print('Downloading', url.split('/')[-1], flush=True)
        with urlopen(Request(url, headers={'User-Agent': 'DEPI-Selenium-QA'}), timeout=120) as src, archive.open('wb') as dst:
            shutil.copyfileobj(src, dst)
        if checksum:
            with archive.open('rb') as file:
                if hashlib.file_digest(file, algorithm).hexdigest().lower() != checksum.lower():
                    raise RuntimeError('Checksum mismatch: ' + url.split('/')[-1])
        unpacked = tmp / 'unpacked'
        unpacked.mkdir()
        if zipfile.is_zipfile(archive):
            with zipfile.ZipFile(archive) as package:
                for item in package.infolist():
                    dest = (unpacked / item.filename).resolve()
                    if not dest.is_relative_to(unpacked.resolve()):
                        raise ValueError('Unsafe archive path')
                    package.extract(item, unpacked)
                    mode = (item.external_attr >> 16) & 0o777
                    if mode and not WIN and not item.is_dir():
                        dest.chmod(mode)
        else:
            with tarfile.open(archive) as package:
                package.extractall(unpacked, filter='data')
        unpacked.rename(target)
    return target


def executable(path):
    if not WIN:
        path.chmod(path.stat().st_mode | stat.S_IXUSR)
    return str(path.resolve())


def version_output(program, flag):
    if not program:
        return ''
    try:
        p = subprocess.run([str(program), flag], capture_output=True, text=True, timeout=10)
        return p.stdout + p.stderr if p.returncode == 0 else ''
    except (OSError, subprocess.TimeoutExpired):
        return ''


def pinned_repo(explicit):
    if explicit:
        path = explicit.resolve()
        git = shutil.which('git')
        if not git:
            raise RuntimeError('Git is needed to verify an existing checkout. Omit --repo to download the pinned source.')
        sha = subprocess.check_output([git, '-C', str(path), 'rev-parse', 'HEAD'], text=True).strip()
        if sha != BASELINE or subprocess.run([git, '-C', str(path), 'diff', '--quiet', 'HEAD', '--', 'web', 'backend']).returncode:
            raise RuntimeError('The supplied web/backend checkout must match the Task 9 revision. Omit --repo for a fresh copy.')
        return path
    folder = fetch_archive('https://codeload.github.com/alaa157/caregiver-daily-notes/zip/' + BASELINE, CACHE / ('app-' + BASELINE))
    return next(folder.glob('*/backend/pom.xml')).parent.parent


def platform_ids():
    os_name = {'Windows': 'windows', 'Linux': 'linux', 'Darwin': 'mac'}[platform.system()]
    arch = {'x86_64': 'x64', 'amd64': 'x64', 'aarch64': 'arm64', 'arm64': 'arm64'}.get(platform.machine().lower())
    if not arch:
        raise RuntimeError('This automatic installer supports 64-bit x86 and ARM hosts.')
    return os_name, arch


def java_home(os_name, arch):
    binary = 'javac.exe' if WIN else 'javac'
    candidates = []
    if os.environ.get('JAVA_HOME'):
        candidates.append(Path(os.environ['JAVA_HOME']) / 'bin' / binary)
    if shutil.which('javac'):
        candidates.append(Path(shutil.which('javac')).resolve())
    for candidate in candidates:
        if re.search(r'javac 21(?:\.|\b)', version_output(candidate, '-version')):
            return candidate.parent.parent
    target = CACHE / ('jdk21-' + os_name + '-' + arch)
    if not target.exists():
        api_arch = 'aarch64' if arch == 'arm64' else 'x64'
        api = f'https://api.adoptium.net/v3/assets/latest/21/hotspot?architecture={api_arch}&image_type=jdk&os={os_name}&vendor=eclipse'
        package = json.loads(read_url(api))[0]['binary']['package']
        fetch_archive(package['link'], target, package['checksum'])
    return next(target.rglob('bin/' + binary)).parent.parent


def node_tools(os_name, arch):
    node = shutil.which('node')
    npm = shutil.which('npm.cmd' if WIN else 'npm')
    major = re.search(r'v(\d+)\.', version_output(node, '--version'))
    if npm and major and int(major.group(1)) >= 20:
        return npm
    short = {'windows': 'win', 'mac': 'darwin', 'linux': 'linux'}[os_name]
    name = f'node-v{NODE}-{short}-{arch}.' + ('zip' if WIN else 'tar.gz')
    base = f'https://nodejs.org/dist/v{NODE}/'
    target = CACHE / ('node-' + os_name + '-' + arch)
    if not target.exists():
        lines = read_url(base + 'SHASUMS256.txt').decode().splitlines()
        checksum = next(line.split()[0] for line in lines if line.split()[-1] == name)
        fetch_archive(base + name, target, checksum)
    program = next(target.rglob('npm.cmd' if WIN else 'bin/npm'))
    os.environ['PATH'] = str(program.parent) + os.pathsep + os.environ['PATH']
    return str(program)


def maven_tool():
    installed = shutil.which('mvn.cmd' if WIN else 'mvn')
    if installed:
        return installed
    target = CACHE / ('maven-' + MAVEN)
    if not target.exists():
        name = f'apache-maven-{MAVEN}-bin.zip'
        url = f'https://repo.maven.apache.org/maven2/org/apache/maven/apache-maven/{MAVEN}/{name}'
        checksum = read_url(url + '.sha512').decode().split()[0]
        fetch_archive(url, target, checksum, 'sha512')
    return executable(next(target.rglob('bin/mvn.cmd' if WIN else 'bin/mvn')))


def chrome_pair(os_name, arch):
    if os.environ.get('QA_CHROME_BINARY') and os.environ.get('QA_CHROMEDRIVER'):
        return
    target_id = {('linux', 'x64'): 'linux64', ('windows', 'x64'): 'win64',
                 ('mac', 'x64'): 'mac-x64', ('mac', 'arm64'): 'mac-arm64'}.get((os_name, arch))
    if not target_id:
        raise RuntimeError('Set QA_CHROME_BINARY and QA_CHROMEDRIVER to a matching browser/driver pair for this architecture.')
    for tool, key in [('chrome-headless-shell', 'QA_CHROME_BINARY'), ('chromedriver', 'QA_CHROMEDRIVER')]:
        url = f'https://storage.googleapis.com/chrome-for-testing-public/{CHROME}/{target_id}/{tool}-{target_id}.zip'
        target = fetch_archive(url, CACHE / (tool + '-' + target_id + '-' + CHROME))
        binary = tool + ('.exe' if WIN else '')
        os.environ[key] = executable(next(target.rglob(binary)))


def build_frontend(web, npm):
    subprocess.run([npm, 'ci', '--no-audit', '--no-fund'], cwd=web, check=True)
    # Resolve the TSX component explicitly. On Windows the extensionless import
    # can select noteForm.ts, which contains the form helpers instead.
    with TemporaryDirectory(prefix='.q-', dir=web) as folder:
        stage = Path(folder)
        ignored = shutil.ignore_patterns('.q-*', '.git', 'node_modules', 'dist', 'test-results', 'playwright-report')
        shutil.copytree(web, stage, dirs_exist_ok=True, ignore=ignored)
        page = stage / 'src/features/notes/NotesPages.tsx'
        page.write_bytes(page.read_bytes().replace(b"from './NoteForm';", b"from './NoteForm.tsx';"))
        # The staged project uses the parent web/node_modules and produces the
        # same web/dist that the Selenium server serves from the pinned checkout.
        subprocess.run([npm, 'run', 'build', '--', '--outDir', '../dist', '--emptyOutDir'], cwd=stage, check=True)


@contextmanager
def maven_settings():
    # Maven does not read HTTP(S)_PROXY automatically. The temporary settings contain no project configuration.
    raw = os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy')
    if not raw:
        yield []
        return
    proxy_url = urlparse(raw)
    with TemporaryDirectory() as temp:
        root = ET.Element('settings')
        proxy = ET.SubElement(ET.SubElement(root, 'proxies'), 'proxy')
        fields = {'id': 'qa-download', 'active': 'true', 'protocol': proxy_url.scheme,
                  'host': proxy_url.hostname, 'port': str(proxy_url.port or (443 if proxy_url.scheme == 'https' else 80))}
        if proxy_url.username:
            from urllib.parse import unquote
            fields.update(username=unquote(proxy_url.username), password=unquote(proxy_url.password or ''))
        for key, value in fields.items():
            ET.SubElement(proxy, key).text = value
        path = Path(temp) / 'settings.xml'
        ET.ElementTree(root).write(path, encoding='utf-8')
        yield ['-s', str(path)]


def main():
    parser = argparse.ArgumentParser(description='Run the 27 DEPI Selenium scenarios on the Task 9 baseline.')
    parser.add_argument('--repo', type=Path, help='Optional existing checkout at the documented Task 9 revision')
    parser.add_argument('--profiles', default=','.join(PROFILES), help='Comma-separated language-width profiles')
    parser.add_argument('--workers', type=int, default=2, help='Number of concurrent browser sessions')
    parser.add_argument('--results', type=Path, help='Output folder; default is a new timestamped folder')
    parser.add_argument('-k', default='', help='Optional pytest case filter, e.g. mt14')
    args = parser.parse_args()
    selected = args.profiles.split(',')
    if not selected or len(set(selected)) != len(selected) or set(selected) - set(PROFILES) or args.workers < 1:
        parser.error('Use distinct supported language-width profiles and at least one worker.')
    if sys.version_info < (3, 12):
        parser.error('Run with Python 3.12 or newer.')
    CACHE.mkdir(exist_ok=True)
    env_dir = CACHE / 'venv'
    if Path(sys.prefix).resolve() != env_dir.resolve():
        interpreter = env_dir / ('Scripts/python.exe' if WIN else 'bin/python')
        if not interpreter.is_file():
            venv.EnvBuilder(with_pip=True).create(env_dir)
        subprocess.run([str(interpreter), '-m', 'pip', '--disable-pip-version-check', 'install',
                        '-r', str(ROOT / 'requirements.txt')], check=True)
        return subprocess.call([str(interpreter), str(Path(__file__)), *sys.argv[1:]])
    repo = pinned_repo(args.repo)
    os_name, arch = platform_ids()
    jdk = java_home(os_name, arch)
    os.environ['JAVA_HOME'] = str(jdk)
    os.environ['PATH'] = str(jdk / 'bin') + os.pathsep + os.environ['PATH']
    npm = node_tools(os_name, arch)
    mvn = maven_tool()
    chrome_pair(os_name, arch)
    print('Building the pinned frontend and Java backend', flush=True)
    build_frontend(repo / 'web', npm)
    with maven_settings() as settings:
        subprocess.run([mvn, '-B', '-ntp', *settings, '-f', str(repo / 'backend/pom.xml'),
                        'compile', 'dependency:build-classpath', '-Dmdep.outputFile=target/selenium-classpath.txt'], check=True)
    from datetime import datetime, timezone
    from execute import execute
    now = datetime.now(timezone.utc).strftime('%Y%m%d-%H%M%S-%fZ')
    results = args.results or ROOT / 'runs' / now
    if any((results / file).exists() for file in ('junit.xml', 'executions.csv', 'run.json')):
        parser.error('Choose a new results directory to preserve the previous run.')
    print(f'Running Selenium. Results: {results.resolve()}', flush=True)
    return execute(repo, str(jdk / 'bin' / ('java.exe' if WIN else 'java')), results, selected, args.workers, args.k)


if __name__ == '__main__':
    raise SystemExit(main())
