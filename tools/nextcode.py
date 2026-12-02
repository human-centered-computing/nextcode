#!/usr/bin/env python3
"""Application directories are the same locally and on GitHub. Python 3.10+."""
import argparse
import io
import json
import re
import subprocess
import tarfile
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME = re.compile(r'^[A-Za-z][A-Za-z0-9_-]{1,63}$')
RESERVED = {'tools', 'tests', 'docs', 'security'}


def application_path(root, name):
    if not NAME.fullmatch(name) or name.lower() in RESERVED:
        raise ValueError('Use an application name of 2-64 ASCII letters, digits, _ or -')
    target = root / name
    if target.is_symlink() or target.resolve().parent != root.resolve():
        raise ValueError('Application directory must be directly inside NextCode')
    return target


def git(source, *args):
    return subprocess.check_output(['git', '-C', str(source), *args], stderr=subprocess.DEVNULL, timeout=90)


def import_application(root, name, source, revision='HEAD'):
    target = application_path(root, name)
    if target.exists():
        raise ValueError('Application already exists; edit it in place, never overwrite an import')
    source = source.resolve()
    sha = git(source, 'rev-parse', '--verify', revision + '^{commit}').decode().strip()
    origin = git(source, 'remote', 'get-url', 'origin').decode().strip()
    if not re.fullmatch(r'(?:git@github.com:|https://github.com/)human-centered-computing/[A-Za-z0-9_.-]+(?:\.git)?', origin):
        raise ValueError('Only credential-free HCC repository origins are accepted')
    archive = tarfile.open(fileobj=io.BytesIO(git(source, 'archive', sha)))
    members = archive.getmembers()
    secret = re.compile(rb'-----BEGIN (?:[A-Z0-9]+ )*PRIVATE KEY-----|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|\b(?:AKIA|ASIA)[A-Z0-9]{16}\b')
    files = []
    for member in members:
        rel = Path(member.name)
        if rel.is_absolute() or '..' in rel.parts or '.git' in rel.parts or not (member.isfile() or member.isdir()):
            raise ValueError('Unsafe archive entry; import requires manual review')
        if member.isdir():
            continue
        name_lower = rel.name.lower()
        if (name_lower.startswith('.env') and name_lower not in {'.env.example', '.env.sample', '.env.template'}) or name_lower in {'id_rsa', 'id_ed25519', 'credentials.json', '.npmrc', '.netrc', '.pypirc'} or name_lower.endswith(('.key', '.p12', '.pfx', '.jks', '.kdbx')):
            raise ValueError('Restricted file in source; import requires manual review')
        if member.size > 5 * 1024 * 1024:
            raise ValueError('Large file requires manual review')
        data = archive.extractfile(member).read()
        if secret.search(data):
            raise ValueError('Possible secret in source; import blocked without printing its value')
        files.append((rel, data, member.mode))
    if any(rel.as_posix() == '.nextcode-source.json' for rel, _, _ in files):
        raise ValueError('Source metadata already exists')
    # Validate everything before writing; a failed import never leaves a partial application.
    with tempfile.TemporaryDirectory(prefix='.nextcode-import-', dir=root) as tmp:
        staging = Path(tmp) / name
        staging.mkdir()
        for rel, data, mode in files:
            dest = staging / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)
            dest.chmod(0o755 if mode & 0o111 else 0o644)
        (staging / '.nextcode-source.json').write_text(json.dumps({
            'application': name, 'sourceRepository': origin, 'sourceRevision': sha,
            'workingTreeWasDirty': bool(git(source, 'status', '--porcelain')),
            'importMode': 'committed-snapshot',
            'history': 'Original Git history remains in sourceRepository; this is a snapshot, not a history merge.'
        }, indent=2) + '\n')
        staging.rename(target)
    return {'application': name, 'sourceRevision': sha, 'files': len(files)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    imp = sub.add_parser('import')
    imp.add_argument('application')
    imp.add_argument('--source', required=True, type=Path)
    imp.add_argument('--revision', default='HEAD')
    sub.add_parser('list')
    compose = sub.add_parser('compose')
    compose.add_argument('application')
    compose.add_argument('arguments', nargs=argparse.REMAINDER)
    args = parser.parse_args()
    try:
        if args.command == 'import':
            print(json.dumps(import_application(ROOT, args.application, args.source, args.revision)))
        elif args.command == 'list':
            print(json.dumps([json.loads(p.read_text()) for p in sorted(ROOT.glob('*/.nextcode-source.json'))], indent=2))
        else:
            app = application_path(ROOT, args.application)
            compose_file = next((app / f for f in ('compose.yaml', 'compose.yml', 'docker-compose.yml') if (app / f).is_file()), None)
            if not compose_file:
                raise ValueError('No application Compose file; use the institution deployment configuration with the NextCode source path')
            raise SystemExit(subprocess.call(['docker', 'compose', '--project-directory', str(app), '-f', str(compose_file), *args.arguments], cwd=app))
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        parser.exit(1, str(exc) + '\n')


if __name__ == '__main__':
    main()
