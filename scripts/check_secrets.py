"""Limited Git path and high-confidence token scan; not a full history audit."""
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
PATTERNS = (
    re.compile(rb'-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----'),
    re.compile(rb'\b(?:AKIA|ASIA)[A-Z0-9]{16}\b'),
    re.compile(rb'\bgh[pousr]_[A-Za-z0-9]{30,}\b'),
    re.compile(rb'\bgithub_pat_[A-Za-z0-9_]{30,}\b'),
    re.compile(rb'\bsk-(?:proj-)?[A-Za-z0-9_-]{32,}\b'),
)


def git_paths(*args):
    return subprocess.run(['git','ls-files','-z',*args], cwd=ROOT, capture_output=True, check=True).stdout.decode().split('\0')


def main():
    if subprocess.run(['git','rev-parse','--is-inside-work-tree'],cwd=ROOT,capture_output=True).returncode:
        print('No Git workspace: cannot verify tracked paths or ignore rules.')
        return 2
    tracked = git_paths()
    forbidden = [p for p in tracked if p and (Path(p).name == '.env' or (Path(p).name.startswith('.env.') and Path(p).name != '.env.example') or Path(p).suffix in ('.pem','.key'))]
    if forbidden:
        print('Forbidden tracked paths:', *forbidden, sep='\n')
        return 1
    for path in ('.env','local.pem','apps/web/.env.local','services/api/.venv/test'):
        if subprocess.run(['git','check-ignore','-q',path],cwd=ROOT).returncode:
            print('Expected ignore rule missing or path tracked:',path)
            return 1
    files = set(tracked + git_paths('--others','--exclude-standard')) - {''}
    hits = []
    scanned = 0
    for name in sorted(files):
        path = ROOT / name
        if not path.is_file() or path.is_symlink():
            continue
        content = path.read_bytes()
        if b'\x00' in content:
            continue
        scanned += 1
        if any(pattern.search(content) for pattern in PATTERNS):
            hits.append(name)
    if hits:
        print('Potential secret patterns found (values hidden):', *hits, sep='\n')
        return 1
    print(f'PASS: {scanned} text files checked for high-confidence token patterns; tracked paths and ignore rules checked.')
    print('LIMIT: not exhaustive; Git history, binary assets and arbitrary passwords require independent review.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
