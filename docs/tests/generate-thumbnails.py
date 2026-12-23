"""Build the four sample thumbnail sprites with the existing Python LUT reference.

Run from the repository root: python docs/tests/generate-thumbnails.py
Requires the existing Python/NumPy/Pillow authoring environment, not the web runtime.
"""
import argparse
import hashlib
import json
from pathlib import Path
import sys

import numpy as np
from PIL import Image, ImageCms, ImageOps

DOCS = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument('--root', type=Path, default=DOCS.parent)
parser.add_argument('--lut-map', type=Path)
parser.add_argument('--reference', type=Path)
args = parser.parse_args()
sys.path.insert(0, str((args.reference or args.root/'original/mobile/generate.py').resolve().parent))
import generate as g

catalog = json.loads((DOCS/'catalog.json').read_text())
mapping = json.loads(args.lut_map.read_text()) if args.lut_map else {}
tables = []
for item in catalog['luts']:
    path = Path(mapping.get(item['path'], args.root/item['path']))
    assert hashlib.sha256(path.read_bytes()).hexdigest() == item['sha256'], item['id']
    tables.append((item['thumbnail'], g.read_cube(path)))
assert sorted(index for index, _ in tables) == list(range(26)) + [27, 28, 29], 'Unexpected sprite indices'

assets = DOCS/'assets'
icc = ImageCms.ImageCmsProfile(ImageCms.createProfile('sRGB'))
for sample, filename in [('street','looks-street.jpg'), ('dunes','looks.jpg'),
                         ('night','looks-night.jpg'), ('building','looks-building.jpg')]:
    with Image.open(assets/(sample+'.jpg')) as source:
        thumb = ImageOps.fit(source.convert('RGB'), (144,120), Image.Resampling.LANCZOS)
    rgb = np.asarray(thumb)/255
    sprite = Image.new('RGB',(720,720),'#f6f5f0')
    for index, lut in tables:
        out = np.rint(np.clip(g.sample_cube(lut,rgb),0,1)*255).astype(np.uint8)
        sprite.paste(Image.fromarray(out),((index%5)*144,(index//5)*120))
    sprite.paste(thumb,(144,600))  # Original is index 26.
    sprite.save(assets/filename,quality=89,optimize=True,subsampling=0,icc_profile=icc.tobytes())
    print(filename)
