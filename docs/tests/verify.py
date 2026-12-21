"""Compare the exact browser sampler with the repository Python reference.

Requires Node (standard library only) and the existing Python/NumPy setup.
Run: python docs/tests/verify.py
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile

import numpy as np

DOCS = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument('--root', type=Path, default=DOCS.parent)
parser.add_argument('--lut-map', type=Path, help='Optional local path map for a scratch checkout')
parser.add_argument('--reference', type=Path, help='Optional existing Python generator path')
args = parser.parse_args()
sys.path.insert(0, str((args.reference or (args.root/'original/mobile/generate.py')).resolve().parent))
import generate as g

catalog = json.loads((DOCS/'catalog.json').read_text())
mapping = json.loads(args.lut_map.read_text()) if args.lut_map else {}
r = np.random.default_rng(20261222)
held = r.random((100_000, 3))
dark = r.random((10_000, 3)) * .06
bright = 1-r.random((10_000, 3))*.06
faces = r.random((12_000,3))
faces[np.arange(len(faces)),r.integers(0,3,len(faces))]=r.integers(0,2,len(faces))
gray = np.repeat(np.linspace(0,1,4097)[:,None],3,axis=1)
samples = np.vstack((held,dark,bright,faces,gray)).astype('<f8')
# 8-bit image colors, including alpha, exact black/white, all gray levels,
# corners and the near-boundary inputs that previously caused problems.
rgba = r.integers(0,256,(16384,4),dtype=np.uint8)
gray_bytes = np.repeat(np.arange(256,dtype=np.uint8)[:,None],4,axis=1)
gray_bytes[:,3]=255
rgba = np.vstack((rgba,gray_bytes,np.array([[0,0,0,0],[255,255,255,255],
    [255,0,0,255],[0,255,0,255],[0,0,255,255],[255,255,0,255],
    [255,0,255,255],[0,255,255,255]],dtype=np.uint8)))
with tempfile.TemporaryDirectory() as temp:
    out=Path(temp)
    samples.tofile(out/'samples.bin')
    rgba.tofile(out/'rgba.bin')
    paths={}
    probe_indices=np.r_[0:128, len(rgba)-264:len(rgba)]
    browser_fixture={'rgba':rgba[probe_indices].reshape(-1).tolist(),'expected':{}}
    for entry in catalog['luts']:
        path=Path(mapping.get(entry['path'],args.root/entry['path'])).resolve()
        assert hashlib.sha256(path.read_bytes()).hexdigest()==entry['sha256'],entry['id']
        paths[entry['id']]=str(path)
        lut=g.read_cube(path)
        g.sample_cube(lut,samples).astype('<f8').tofile(out/(entry['id']+'.bin'))
        mapped=g.sample_cube(lut,rgba[:,:3].astype(np.float64)/255)
        for strength in (0,.37,1):
            result=rgba.copy()
            result[:,:3]=np.rint(np.clip(
                rgba[:,:3]*(1-strength)+mapped*255*strength,0,255)).astype(np.uint8)
            result.tofile(out/(entry['id']+'-'+str(strength)+'.rgba'))
            browser_fixture['expected'].setdefault(entry['id'],{})[str(strength)]=result[probe_indices].reshape(-1).tolist()
    (out/'paths.json').write_text(json.dumps(paths))
    # Small independent reference for the optional real-device browser test.
    (DOCS/'tests/browser-fixtures.json').write_text(json.dumps(browser_fixture,separators=(',',':'))+'\n')
    subprocess.run(['node',str(DOCS/'tests/verify.mjs'),str(out)],check=True)
