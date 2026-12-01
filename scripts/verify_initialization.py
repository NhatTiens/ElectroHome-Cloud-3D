"""G0.0/G0.1 verification; no system installs, git mutations or cloud actions.
Run from any directory with Python 3.13. Existing .env and lockfiles are preserved.
Docker services remain running for inspection. Never marks owner acceptance.
"""
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import platform
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / 'apps/web'
API = ROOT / 'services/api'


def sanitize(value):
    # Do not record credentials embedded in URLs or environment assignments.
    value = re.sub(r'(https?://|postgresql[^:]*://)[^\s/@]+:[^\s/@]+@', r'\1[REDACTED]@', value)
    return re.sub(r'(?im)^([^\r\n=]*(?:password|token|secret|api_key)\s*[=:]).*$', r'\1[REDACTED]', value)


class Verification:
    def __init__(self, evidence):
        self.evidence = evidence
        evidence.mkdir(parents=True, exist_ok=False)
        self.results = {}

    def record(self, name, status, reason):
        self.results[name] = {'status': status, 'reason': reason}
        print(f'{status}: {name} — {reason}', flush=True)
        (self.evidence / 'results.json').write_text(json.dumps(self.results, indent=2), encoding='utf-8')
        return status == 'PASS'

    def run(self, name, args, cwd=ROOT, requires=(), stdin=None, timeout=1800):
        missing = [r for r in requires if self.results.get(r, {}).get('status') != 'PASS']
        if missing:
            return self.record(name, 'BLOCKED', 'Prerequisite: ' + ', '.join(missing))
        exe = shutil.which(str(args[0]))
        if not exe:
            return self.record(name, 'BLOCKED', f'Executable missing: {args[0]}')
        try:
            result = subprocess.run([exe, *map(str, args[1:])], cwd=cwd, input=stdin,
                                    capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=timeout)
            log = f'cwd={cwd.relative_to(ROOT)}\ncommand={args}\nexit={result.returncode}\n{result.stdout}\n{result.stderr}'
            (self.evidence / f'{name}.txt').write_text(sanitize(log), encoding='utf-8')
            return self.record(name, 'PASS' if result.returncode == 0 else 'FAIL', f'exit={result.returncode}')
        except (OSError, subprocess.TimeoutExpired) as exc:
            return self.record(name, 'BLOCKED', type(exc).__name__)


def venv_python(folder):
    return folder / ('Scripts/python.exe' if os.name == 'nt' else 'bin/python')


def main():
    stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
    v = Verification(ROOT / 'docs/evidence' / f'verify-{stamp}')
    (v.evidence / 'platform.txt').write_text(f'{platform.platform()}\n{sys.version}\n', encoding='utf-8')
    v.record('python-version', 'PASS' if sys.version_info[:2] == (3, 13) else 'BLOCKED', platform.python_version())
    v.run('git-version', ['git', '--version'])
    v.run('node-version', ['node', '--version'])
    v.run('npm-version', ['npm', '--version'])
    v.run('node-engine', ['node', '-e', "const [a,b]=process.versions.node.split('.').map(Number);if(a!==22||b<12)process.exit(1)"])
    v.run('docker-version', ['docker', 'version'], timeout=60)
    v.run('compose-version', ['docker', 'compose', 'version'], timeout=60)
    if (WEB / 'package-lock.json').is_file():
        v.record('npm-lock', 'PASS', 'Existing lock retained; npm ci verifies consistency')
    else:
        v.run('npm-lock', ['npm', 'install', '--package-lock-only', '--ignore-scripts', '--no-audit', '--no-fund'], WEB, ('node-engine', 'npm-version'))
    v.run('npm-ci', ['npm', 'ci', '--no-audit', '--no-fund'], WEB, ('npm-lock', 'node-engine'))
    for name, args in [('frontend-lint',['npm','run','lint']),('frontend-types',['npm','run','typecheck']),('frontend-unit',['npm','test']),('frontend-build',['npm','run','build']),('npm-audit',['npm','audit','--audit-level=low'])]:
        v.run(name, args, WEB, ('npm-ci',))
    with tempfile.TemporaryDirectory(prefix='electrohome-verify-') as tmp:
        tmp = Path(tmp)
        tools = tmp / 'tools'
        dev = tmp / 'dev'
        runtime = tmp / 'runtime'
        v.run('tools-venv', [sys.executable, '-m', 'venv', str(tools)], requires=('python-version',))
        tp = str(venv_python(tools))
        v.run('tools-install', [tp, '-m', 'pip', 'install', 'uv==0.10.0', 'pip-audit==2.9.0'], requires=('tools-venv',))
        uv = str(tools / ('Scripts/uv.exe' if os.name == 'nt' else 'bin/uv'))
        for name, source, target, extra, deps in [
            ('python-runtime-lock','requirements.txt','requirements.lock.txt',[],('tools-install',)),
            ('python-dev-lock','requirements-dev.txt','requirements-dev.lock.txt',['-c','requirements.lock.txt'],('tools-install','python-runtime-lock')),
        ]:
            if (API / target).is_file():
                v.record(name, 'PASS', 'Existing lock retained; clean installation and manifest check follow')
            else:
                v.run(name, [uv,'pip','compile',source,'--universal','--python-version','3.13','--generate-hashes',*extra,'-o',target], API, deps)
        for name, folder, lock, manifest in [('runtime',runtime,'requirements.lock.txt','requirements.txt'),('dev',dev,'requirements-dev.lock.txt','requirements-dev.txt')]:
            p = str(venv_python(folder))
            v.run(name+'-venv',[sys.executable,'-m','venv',str(folder)],requires=('python-version',))
            v.run(name+'-install',[p,'-m','pip','install','--require-hashes','-r',lock],API,(name+'-venv','python-'+name+'-lock'))
            v.run(name+'-pip-check',[p,'-m','pip','check'],API,(name+'-install',))
            v.run(name+'-manifest',[p,str(ROOT/'scripts/check_python_manifest.py'),manifest],API,(name+'-install',))
        dp = str(venv_python(dev))
        v.run('backend-lint',[dp,'-m','ruff','check','.','../../packages/project-schema','../../packages/electrical-core'],API,('dev-install',))
        v.run('backend-unit',[dp,'-m','pytest','-q'],API,('dev-install',))
        v.run('python-audit',[tp,'-m','pip_audit','-r','requirements-dev.lock.txt','--require-hashes'],API,('tools-install','dev-install'))
    v.run('git-worktree',['git','rev-parse','--is-inside-work-tree'])
    v.run('secret-check',[sys.executable,'scripts/check_secrets.py'],requires=('git-worktree',))
    v.run('compose-config',['docker','compose','config','--quiet'],requires=('docker-version','compose-version'))
    v.run('docker-build',['docker','compose','build'],requires=('compose-config','npm-ci','runtime-install','runtime-pip-check','runtime-manifest'))
    v.run('compose-up',['docker','compose','up','-d','--wait','--wait-timeout','180'],requires=('docker-build',))
    v.run('compose-ps',['docker','compose','ps'],requires=('compose-up',))
    v.run('db-integration',['docker','compose','exec','-T','api','python','-'],requires=('compose-up',),stdin=(ROOT/'tests/integration/check_db.py').read_text(encoding='utf-8'))
    v.run('smoke',[sys.executable,'scripts/smoke.py'],requires=('compose-up',))
    v.run('playwright-install',['npx','--no-install','playwright','install','chromium'],WEB,('npm-ci','compose-up'))
    v.run('playwright-e2e',['npm','run','test:e2e'],WEB,('playwright-install','db-integration','smoke'))
    v.run('verifier-tests',[sys.executable,'-m','unittest','discover','-s','tests/verification','-v'])
    v.record('github-actions','NOT_RUN','Review actual remote CI run separately; no push performed')
    v.record('owner-acceptance','NOT_RUN','Requires actual evidence and explicit owner approval')
    print(f'Evidence: {v.evidence}')
    return 1 if any(r['status'] != 'PASS' for k,r in v.results.items() if k not in ('github-actions','owner-acceptance')) else 0


if __name__ == '__main__':
    raise SystemExit(main())
