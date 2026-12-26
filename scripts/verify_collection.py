# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Alejandro Gómez Yepes
# Full terms: collection/LICENSE-CODE.txt
"""Verify the exact released collection before publishing unchanged files."""
from pathlib import Path
import hashlib
from html.parser import HTMLParser
import json

if not __debug__:
    raise RuntimeError('Verification requires assertions. Run Python without -O.')

root = Path(__file__).resolve().parent.parent / 'collection'
manifest = json.loads((root / 'MANIFEST.json').read_text(encoding='utf-8-sig'))
assert manifest['collection']['version'] == '1.1', 'Unexpected collection version'
expected = manifest['package']['expected_filenames']
assert len(expected) == len(set(expected)) == manifest['package']['expected_file_count'] == 31
assert all(Path(name).name == name and '/' not in name and '\\' not in name for name in expected)
assert sorted(path.name for path in root.iterdir()) == sorted(expected), 'Unexpected or missing package entries'
assert all((root / name).is_file() and not (root / name).is_symlink() for name in expected)
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
covered = set()
for line in (root / 'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines():
    checksum, name = line.split('  ', 1)
    assert name in expected and name not in covered and name != 'SHA256SUMS.txt'
    assert len(checksum) == 64 and all(c in '0123456789abcdef' for c in checksum)
    assert sha(root / name) == checksum, 'Checksum mismatch: ' + name
    covered.add(name)
assert covered == set(expected) - {'SHA256SUMS.txt'}
payload = manifest['files']
assert {item['name'] for item in payload} == set(expected) - {'MANIFEST.json','SHA256SUMS.txt'}
assert len(payload) == 29
for item in payload:
    path = root / item['name']
    assert path.stat().st_size == item['bytes'] and sha(path) == item['sha256'], path.name
inventory = [{key: item[key] for key in ('name', 'bytes', 'sha256')} for item in payload]
encoded = json.dumps(inventory, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
assert hashlib.sha256(encoded).hexdigest() == manifest['release_snapshot']['payload_inventory_sha256']
requirements = manifest['requirements_document']
assert sha(root / requirements['filename']) == requirements['sha256']

class Meta(HTMLParser):
    def __init__(self):
        super().__init__()
        self.values = {}
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'meta' and attrs.get('name'):
            self.values.setdefault(attrs['name'], []).append(attrs.get('content'))
labs = [name for name in expected if name[:2].isdigit() and name.endswith('.html')]
assert len(labs) == manifest['package']['interactive_laboratory_count'] == 16
assert [name[:2] for name in labs] == [str(i).zfill(2) for i in range(1,17)]
questions = manifest['student_work']['active_question_counts']
assert sorted(questions) == [name[:2] for name in labs]
assert sum(questions.values()) == manifest['student_work']['total_active_questions'] == 257
for name in [*labs, 'index.html', 'DOCUMENTATION.html']:
    parser = Meta()
    parser.feed((root / name).read_text(encoding='utf-8'))
    assert parser.values.get('collection-version') == [manifest['collection']['version']], name
    assert parser.values.get('collection-title') == [manifest['collection']['title']], name
    assert parser.values.get('requirements-id') == [requirements['identifier']], name
    assert parser.values.get('requirements-sha256') == [requirements['sha256']], name
print('Verified 31 package files, all SHA-256 checksums, 16 laboratories and collection metadata.')
