"""Check exact direct requirements against the installed clean lock environment."""
from importlib.metadata import version
from pathlib import Path
import re
import sys


def check(path):
    for raw in path.read_text(encoding='utf-8').splitlines():
        line = raw.strip()
        if not line or line.startswith('#'):
            continue
        if line.startswith('-r '):
            check(path.parent / line[3:].strip())
            continue
        match = re.fullmatch(r'([\w.-]+)(?:\[[\w,-]+\])?==([^\s]+)', line)
        if not match:
            raise ValueError(f'Unsupported direct requirement: {line}')
        name, expected = match.groups()
        actual = version(name)
        if actual != expected:
            raise RuntimeError(f'{name}: expected {expected}, got {actual}')
        if name == 'psycopg':
            import psycopg
            if psycopg.pq.__impl__ != 'binary':
                raise RuntimeError('psycopg binary extra required')
        print(f'{name}=={actual}')


if __name__ == '__main__':
    check(Path(sys.argv[1]))
