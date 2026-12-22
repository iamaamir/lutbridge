"""Verify smart-sample assets independently of the viewer's JavaScript."""
from pathlib import Path
import hashlib
import json
import re

from PIL import Image, ImageChops, ImageOps, ImageStat

DOCS = Path(__file__).resolve().parents[1]
examples = DOCS.parent / 'examples'
catalog = json.loads((DOCS / 'catalog.json').read_text())['luts']
manifest = json.loads((DOCS / 'samples.json').read_text())
sources = (examples / 'SOURCES.md').read_text()
gallery = (examples / 'README.md').read_text()
items = {item['id']: item for item in catalog}
assert set(manifest['looks']) == set(items)
assert set(manifest['looks'].values()) == set(manifest['samples'])
assert manifest['default'] == manifest['looks']['cinematic-night-enhanced']
assert len({s['source'] for s in manifest['samples'].values()}) == len(manifest['samples'])


def read_jpeg(path, digest):
    file = DOCS / path.removeprefix('./')
    assert file.is_file() and file.stat().st_size <= 200_000, file
    assert hashlib.sha256(file.read_bytes()).hexdigest() == digest, file
    with Image.open(file) as image:
        assert image.format == 'JPEG' and image.info.get('icc_profile'), file
        image.load()
        return image.convert('RGB')


def tile(sprite, index):
    x, y = (index % 5) * 144, (index // 5) * 120
    return sprite.crop((x, y, x + 144, y + 120))


def difference(left, right):
    assert left.size == right.size
    return sum(ImageStat.Stat(ImageChops.difference(left, right)).mean) / 3


smart = read_jpeg(manifest['sprite'], manifest['spriteSha256'])
assert smart.size == (720, 720)
for key, sample in manifest['samples'].items():
    photo = read_jpeg(sample['src'], sample['sha256'])
    fixed = read_jpeg(sample['sprite'], sample['spriteSha256'])
    assert fixed.size == (720, 720)
    assert min(photo.size) >= 300 and max(photo.size) <= 880
    item = items[sample['example'].split('/')[0]]
    # Compare delivered photo against the actual ungraded panel, allowing
    # JPEG recompression; the comparison does not use a graded photo as input.
    with Image.open(examples / sample['example']) as pair:
        margin, top, bottom = (12, 39, 33) if item['group'] == 'Enhanced' else (18, 42, 54)
        width = (pair.width - 3 * margin) // 2
        original = pair.crop((margin, top, margin + width, pair.height - bottom)).convert('RGB')
        original.thumbnail((880, 880), Image.Resampling.LANCZOS)
    assert difference(original, photo) < 8, key
    assert difference(tile(fixed, 26), ImageOps.fit(photo, (144, 120), Image.Resampling.LANCZOS)) < 8, key
    for ident, assigned in manifest['looks'].items():
        if assigned != key:
            continue
        relative = ident + '/example-1.jpg'
        block = next(block for block in sources.split('\n## ') if f']({relative})' in block)
        assert sample['source'] in block and sample['credit'] in block and sample['licenseURL'] in block
        assert re.search(r'\[([^\]]+)\]\(' + re.escape(relative) + r'\)', gallery)[1] == sample['name']
        index = items[ident]['thumbnail']
        assert difference(tile(smart, index), tile(fixed, index)) < 8, ident
print(f'PASS: {len(items)} recommendations, {len(manifest["samples"])} credited ungraded photos and their fixed/smart thumbnails.')
