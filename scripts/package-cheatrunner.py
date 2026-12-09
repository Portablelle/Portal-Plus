#!/usr/bin/env python3
"""Package an unmodified upstream CheatRunner release and its corresponding source."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]
VERSION = '0.18.1'
REVISION = '2c1076e67afd569900db1b2fc16b2f95ea45c637'
ELF_HASH = '80535260027983f09fc9d131e11e13591de61ef5eeea458825598263862d2ce8'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--elf', required=True, type=Path, help='official CheatRunner.elf of the pinned release')
    parser.add_argument('--source', required=True, type=Path, help='clean checkout of the pinned upstream revision')
    args = parser.parse_args()
    data = args.elf.read_bytes()
    if hashlib.sha256(data).hexdigest() != ELF_HASH or data[:4] != b'\x7fELF':
        parser.error('Not the official CheatRunner ' + VERSION + ' ELF')
    if b'\x7fFIH' not in data or b'http://127.0.0.1:9999' not in data:
        parser.error('Embedded home-screen package missing')
    revision = subprocess.check_output(['git', '-C', str(args.source), 'rev-parse', 'HEAD'], text=True).strip()
    dirty = subprocess.check_output(['git', '-C', str(args.source), 'status', '--porcelain'], text=True).strip()
    if revision != REVISION or dirty:
        parser.error('Expected a clean checkout of the pinned source revision')
    target = ROOT / 'vps-site/apps/cheatrunner'
    target.mkdir(parents=True, exist_ok=True)
    (target / 'CheatRunner.elf').write_bytes(data)
    shutil.copyfile(args.source / 'LICENSE', target / 'LICENSE')
    source = subprocess.check_output(['git', '-C', str(args.source), 'archive', '--format=tar', '--prefix=CheatRunner/', REVISION])
    (target / 'cheatrunner-source.tar.gz').write_bytes(gzip.compress(source, mtime=0))
    manifest = dict(schema=1, app='CheatRunner', version=VERSION, revision=REVISION,
                    upstream='https://github.com/notmaj0r/CheatRunner', files=[
                        dict(path='CheatRunner.elf', size=len(data), sha256=ELF_HASH)])
    raw = (json.dumps(manifest, indent=2) + '\n').encode()
    (target / 'manifest.json').write_bytes(raw)
    installer = ROOT / 'vps-site/src/cheatrunner.js'
    code = installer.read_text()
    code, count = re.subn(r"const HASH = '[a-f0-9]{64}'", "const HASH = '" + hashlib.sha256(raw).hexdigest() + "'", code)
    if count != 1:
        raise ValueError('Installer manifest pin not found')
    code = re.sub(r"export const VERSION = '[^']+'", "export const VERSION = '" + VERSION + "'", code)
    installer.write_text(code)
    shutil.copyfile(ROOT / 'homebrew/cheatrunner/README.md', target / 'NOTICE.md')
    print('Packaged CheatRunner ' + VERSION)


if __name__ == '__main__':
    main()
