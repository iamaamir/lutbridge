"""Build smart-sample photos and thumbnails using the existing Python reference.

Run from the repository root: python docs/tests/generate-smart-samples.py
Pillow and NumPy are authoring tools only; the website has no dependencies.
"""
import argparse
import hashlib
from io import BytesIO
import json
from pathlib import Path
import re
import runpy
import sys

import numpy as np
from PIL import Image, ImageOps

DOCS = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument('--root', type=Path, default=DOCS.parent)
parser.add_argument('--lut-map', type=Path)
parser.add_argument('--reference', type=Path)
args = parser.parse_args()
sys.path.insert(0, str((args.reference or args.root / 'original/mobile/generate.py').resolve().parent))
import generate as g

catalogue = json.loads((DOCS / 'catalog.json').read_text())['luts']
mapping = json.loads(args.lut_map.read_text()) if args.lut_map else {}
examples = args.root / 'examples'
sources = (examples / 'SOURCES.md').read_text()
gallery = (examples / 'README.md').read_text()
credit_for = runpy.run_path(str(DOCS / 'tests/generate-share-pages.py'))['credit_for']
assets = DOCS / 'assets/samples'
assets.mkdir(parents=True, exist_ok=True)
samples, recommendations, source_keys, thumbs, profiles = {}, {}, {}, {}, {}
tables = {}
for item in catalogue:
    path = Path(mapping.get(item['path'], args.root / item['path']))
    if hashlib.sha256(path.read_bytes()).hexdigest() != item['sha256']:
        raise ValueError(f'LUT hash mismatch: {item["id"]}')
    tables[item['id']] = g.read_cube(path)


def jpeg_bytes(image, profile, budget, sprite=False):
    options = {'icc_profile': profile} if profile else {}
    for quality in (range(87, 61, -1) if sprite else (87, 82, 77, 72, 67, 62)):
        output = BytesIO()
        image.save(output, format='JPEG', quality=quality, optimize=True, **options)
        data = output.getvalue()
        if len(data) <= budget:
            return data
    raise ValueError('JPEG exceeds budget')


def render_thumb(key, item):
    rgb = np.asarray(thumbs[key], dtype=np.float64) / 255
    out = np.rint(np.clip(g.sample_cube(tables[item['id']], rgb), 0, 1) * 255).astype(np.uint8)
    return Image.fromarray(out)


def paste(sprite, tile, index):
    sprite.paste(tile, ((index % 5) * 144, (index // 5) * 120))


# Reuse one photo per original source, even when multiple LUTs demonstrate it.
for item in catalogue:
    ident = item['id']
    relative = ident + '/example-1.jpg'
    author, source, license_name, license_url = credit_for(sources, relative)
    name = re.search(r'\[([^\]]+)\]\(' + re.escape(relative) + r'\)', gallery)[1]
    if source not in source_keys:
        key = 'smart-' + ident
        source_keys[source] = key
        # Extract ONLY the ungraded left side of the published before/after pair.
        # Enhanced comparisons use a smaller margin than the other pairs.
        margin, top, bottom = (12, 39, 33) if item['group'] == 'Enhanced' else (18, 42, 54)
        with Image.open(examples / relative) as comparison:
            width, remainder = divmod(comparison.width - 3 * margin, 2)
            height = comparison.height - top - bottom
            if remainder or min(width, height) < 300:
                raise ValueError(f'Unexpected comparison geometry: {relative}')
            photo = comparison.crop((margin, top, margin + width, top + height)).convert('RGB')
            profile = comparison.info.get('icc_profile')
        photo.thumbnail((880, 880), Image.Resampling.LANCZOS)
        data = jpeg_bytes(photo, profile, 200_000)
        (assets / (key + '.jpg')).write_bytes(data)
        # Generate thumbnails from the actual decoded, delivered original JPEG.
        with Image.open(BytesIO(data)) as decoded:
            thumbs[key] = ImageOps.fit(decoded.convert('RGB'), (144, 120), Image.Resampling.LANCZOS)
        profiles[key] = profile
        samples[key] = {
            'name': name, 'src': './assets/samples/' + key + '.jpg',
            'sprite': './assets/samples/' + key + '-looks.jpg',
            'credit': author, 'source': source, 'license': license_name, 'licenseURL': license_url,
            'example': relative, 'sha256': hashlib.sha256(data).hexdigest(),
        }
    recommendations[ident] = source_keys[source]

# A single sprite in Explore mode; a source-specific sprite in fixed-photo mode.
smart = Image.new('RGB', (720, 720), '#f6f5f0')
for key, sample in samples.items():
    fixed = Image.new('RGB', (720, 720), '#f6f5f0')
    for item in catalogue:
        tile = render_thumb(key, item)
        paste(fixed, tile, item['thumbnail'])
        if recommendations[item['id']] == key:
            paste(smart, tile, item['thumbnail'])
    paste(fixed, thumbs[key], 26)
    data = jpeg_bytes(fixed, profiles[key], 200_000, sprite=True)
    (assets / (key + '-looks.jpg')).write_bytes(data)
    sample['spriteSha256'] = hashlib.sha256(data).hexdigest()
    print(key, sample['name'])
default = recommendations['cinematic-night-enhanced']
paste(smart, thumbs[default], 26)
data = jpeg_bytes(smart, profiles[default], 200_000, sprite=True)
(assets / 'smart-looks.jpg').write_bytes(data)
manifest = {
    'default': default, 'sprite': './assets/samples/smart-looks.jpg',
    'spriteSha256': hashlib.sha256(data).hexdigest(),
    'samples': samples, 'looks': recommendations,
}
(DOCS / 'samples.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')
print(f'{len(recommendations)} recommendations, {len(samples)} distinct photos.')
