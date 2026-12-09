#!/usr/bin/env python3
"""Render, check and compare the payload provenance table.

The table in THIRD_PARTY.md is generated from payloads/versions.json:
  --write     refresh the table between the markers
  --check     fail when THIRD_PARTY.md is out of date
  --upstream  report newer upstream releases (network, optional GITHUB_TOKEN)
"""
import argparse
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VERSIONS = ROOT / 'payloads' / 'versions.json'
NOTICE = ROOT / 'THIRD_PARTY.md'
BEGIN, END = '<!-- payload-provenance:begin -->', '<!-- payload-provenance:end -->'


def repository(entry):
    url = entry.get('upstream_url') or entry.get('url', '')
    match = re.match(r'https://github\.com/([^/]+/[^/]+)/releases/download/', url)
    return match.group(1) if match else None


def render(data):
    rows = ['| File | Version | Upstream release | Published | SHA-256 | Source |',
            '| --- | --- | --- | --- | --- | --- |']
    for entry in data['payloads']:
        repo = repository(entry)
        upstream = entry.get('upstream_version') or entry['version']
        link = '[%s](https://github.com/%s)' % (repo, repo) if repo else 'n/a'
        digest = entry['digest'].split(':', 1)[-1][:12]
        source = entry.get('corresponding_source') or entry.get('source') or '-'
        published = (entry.get('upstream_published_at') or entry.get('published_at') or '-')[:10]
        rows.append('| `%s` | %s | %s %s | %s | `%s` | %s |' % (
            entry['file'], entry['version'], link, upstream, published, digest, source))
    return '\n'.join(rows)


def block(data):
    return '%s\n%s\n%s' % (BEGIN, render(data), END)


def current(text):
    start, end = text.find(BEGIN), text.find(END)
    return None if start < 0 or end < start else text[start:end + len(END)]


def upstream_latest(repo):
    request = urllib.request.Request('https://api.github.com/repos/%s/releases/latest' % repo,
                                     headers={'Accept': 'application/vnd.github+json'})
    token = os.environ.get('GITHUB_TOKEN')
    if token:
        request.add_header('Authorization', 'Bearer ' + token)
    with urllib.request.urlopen(request, timeout=20) as response:
        return json.load(response)['tag_name']


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--write', action='store_true')
    mode.add_argument('--check', action='store_true')
    mode.add_argument('--upstream', action='store_true')
    args = parser.parse_args(argv)
    data = json.loads(VERSIONS.read_text())
    text = NOTICE.read_text()
    if args.upstream:
        stale = 0
        for entry in data['payloads']:
            repo = repository(entry)
            if not repo:
                continue
            pinned = entry.get('upstream_version') or entry['version']
            try:
                latest = upstream_latest(repo)
            except OSError as error:
                print('%-22s unknown (%s)' % (entry['file'], error))
                continue
            flag = 'ok' if latest == pinned else 'NEWER'
            stale += flag != 'ok'
            print('%-22s pinned %-12s latest %-12s %s' % (entry['file'], pinned, latest, flag))
        return 1 if stale else 0
    wanted = block(data)
    if args.check:
        if current(text) != wanted:
            print('THIRD_PARTY.md provenance table is out of date; run --write', file=sys.stderr)
            return 1
        return 0
    old = current(text)
    NOTICE.write_text(text.replace(old, wanted) if old else text.rstrip('\n') + '\n\n## Payload provenance\n\n' + wanted + '\n')
    return 0


if __name__ == '__main__':
    sys.exit(main())
