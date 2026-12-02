#!/usr/bin/env python3
"""Bootstrap a private local Forgejo repository; secrets stay under ignored .runtime/."""
import base64
import json
import os
import secrets
import subprocess
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUNTIME = ROOT / '.runtime'
URL = os.environ.get('NEXTCODE_ROOT_URL', 'http://127.0.0.1:8220').rstrip('/')
USER = 'nextcode-local-admin'


def run(*args):
    return subprocess.run(args, cwd=ROOT, check=True, capture_output=True, text=True).stdout


def main():
    RUNTIME.mkdir(mode=0o700, exist_ok=True)
    path = RUNTIME / 'local-admin.json'
    if path.exists():
        credentials = json.loads(path.read_text())
    else:
        credentials = {'username': USER, 'password': secrets.token_urlsafe(36)}
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, 'w') as f:
            json.dump(credentials, f)
        try:
            run('docker', 'compose', 'exec', '-T', 'forgejo', 'forgejo', 'admin', 'user', 'create',
                '--username', USER, '--password', credentials['password'],
                '--email', 'nextcode-admin@localhost.invalid', '--admin', '--must-change-password=false')
        except subprocess.CalledProcessError:
            path.unlink()
            raise SystemExit('Administrator creation failed; no credentials were printed.')
    auth = base64.b64encode((USER + ':' + credentials['password']).encode()).decode()
    def request(method, endpoint, data=None):
        body = json.dumps(data).encode() if data is not None else None
        req = urllib.request.Request(URL + '/api/v1' + endpoint, data=body, method=method,
            headers={'Authorization': 'Basic ' + auth, 'Content-Type': 'application/json'})
        with urllib.request.urlopen(req, timeout=15) as response:
            return json.load(response)
    orgs = request('GET', '/user/orgs')
    if not any(o['username'] == 'human-centered-computing' for o in orgs):
        request('POST', '/orgs', {'username': 'human-centered-computing', 'visibility': 'private'})
    repos = request('GET', '/orgs/human-centered-computing/repos?limit=50')
    if not any(r['name'] == 'nextcode' for r in repos):
        request('POST', '/orgs/human-centered-computing/repos', {'name': 'nextcode', 'private': True, 'auto_init': False, 'default_branch': 'main'})
    key = RUNTIME / 'local_git_ed25519'
    if not key.exists():
        run('ssh-keygen', '-q', '-t', 'ed25519', '-N', '', '-C', 'NextCode local workstation', '-f', str(key))
    public = key.with_suffix('.pub').read_text().strip()
    keys = request('GET', '/user/keys')
    if not any(k['key'].split()[:2] == public.split()[:2] for k in keys):
        request('POST', '/user/keys', {'title': 'NextCode local workstation', 'key': public})
    # Read the host key through the local Docker control channel.
    host_key = run('docker', 'compose', 'exec', '-T', 'forgejo', 'cat', '/var/lib/gitea/ssh/gitea.rsa.pub').strip()
    known_hosts = RUNTIME / 'known_hosts'
    known_hosts.write_text('[127.0.0.1]:2224 ' + ' '.join(host_key.split()[:2]) + '\n')
    known_hosts.chmod(0o600)
    remote = 'ssh://git@127.0.0.1:2224/human-centered-computing/nextcode.git'
    existing = run('git', 'remote').split()
    if 'local' not in existing:
        run('git', 'remote', 'add', 'local', remote)
    elif run('git', 'remote', 'get-url', 'local').strip() != remote:
        raise SystemExit('Existing local remote differs; left unchanged.')
    print('Private local organization/repository ready. Credentials: .runtime/local-admin.json (not committed).')


if __name__ == '__main__':
    main()
