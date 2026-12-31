"""Restore or check the public dependencies listed in docs/downloads.csv."""
import argparse
import csv
import hashlib
from pathlib import Path
import shutil
import tempfile
from urllib.request import Request, urlopen
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
PACK_SHA = 'b542127a8e25547c7c29c19f2d1d2adb9a664c80396ecd694095dbc8028a0107'


def valid(path, digest):
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest() == digest


def fetch(url, dest, digest):
    request = Request(url, headers={'User-Agent': 'Temple-at-Dusk asset setup/1.0'})
    with urlopen(request, timeout=120) as src, dest.open('wb') as out:
        shutil.copyfileobj(src, out)
    if not valid(dest, digest):
        raise ValueError(f'SHA256 mismatch: {url}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--only', choices=['haven', 'human'])
    parser.add_argument('--check', action='store_true', help='offline verification only')
    args = parser.parse_args()
    with (ROOT / 'docs/downloads.csv').open(encoding='utf8', newline='') as stream:
        rows = list(csv.DictReader(stream))
    errors = []
    count = 0
    with tempfile.TemporaryDirectory() as tmp:
        pack = Path(tmp) / 'system.zip'
        ready = False
        for row in rows:
            path = Path(row['path'])
            if not path.is_relative_to('assets/raw') or '..' in path.parts:
                raise ValueError(path)
            if args.only and path.parts[2] != args.only:
                continue
            count += 1
            dest = ROOT / path
            if dest.exists():
                if not valid(dest, row['sha256']):
                    errors.append(f'different file, left untouched: {path}')
                continue
            if args.check:
                errors.append(f'missing: {path}')
                continue
            print('Restoring', path, flush=True)
            dest.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.TemporaryDirectory(dir=dest.parent) as folder:
                part = Path(folder) / 'download'
                if row['zip_member']:
                    if not ready:
                        fetch(row['url'], pack, PACK_SHA)
                        ready = True
                    with ZipFile(pack) as archive:
                        part.write_bytes(archive.read(row['zip_member']))
                    if not valid(part, row['sha256']):
                        raise ValueError(path)
                else:
                    fetch(row['url'], part, row['sha256'])
                dest.hardlink_to(part)
    if errors:
        raise SystemExit('\n'.join(errors))
    print(f'{count} files verified')


if __name__ == '__main__':
    main()
