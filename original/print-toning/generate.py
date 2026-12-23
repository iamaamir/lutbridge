"""Generate and verify original print-inspired SDR sRGB LUTs.

Authoring only: NumPy, with the existing mobile reference sampler.
Run: python original/print-toning/generate.py
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
LOOKS = {
    "cyanotype": ("Cyanotype", ["071F3B", "124778", "538CB5", "A5CBDE", "F3F5EB"], .28, 0.0),
    "platinum": ("Platinum", ["151311", "45423F", "84807A", "C5C1B7", "F1EFE6"], -.20, .035),
    "split-tone": ("Split Tone", ["151F2C", "3D5266", "858684", "C7BBA2", "F5E9D1"], .32, .01),
}
WEIGHTS = np.array([.2126, .7152, .0722])


def decode(rgb):
    rgb = np.asarray(rgb, dtype=np.float64)
    return np.where(rgb <= .04045, rgb / 12.92, ((rgb + .055) / 1.055) ** 2.4)


def encode(rgb):
    return np.where(rgb <= .0031308, 12.92 * rgb, 1.055 * rgb ** (1 / 2.4) - .055)


def transform(rgb, key):
    _, hexes, contrast, lift = LOOKS[key]
    palette = decode(np.array([[int(h[i:i+2],16) for i in (0,2,4)] for h in hexes]) / 255)
    # Linear-light relative luminance, then a monotone photographic tone curve.
    g = encode(decode(rgb) @ WEIGHTS)
    t = g + g * (1 - g) * (contrast * (g - .5) + lift)
    # Quartic Bezier in linear RGB; convex weights, ordered control colors.
    u = 1 - t
    weights = np.stack([u**4, 4*u**3*t, 6*u**2*t**2, 4*u*t**3, t**4], axis=-1)
    out = weights @ palette
    return encode(out)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--reference", type=Path, default=ROOT.parent / "mobile/generate.py")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    spec = importlib.util.spec_from_file_location("reference", args.reference)
    ref = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ref)
    rng = np.random.default_rng(20261223)
    neutrals = np.repeat(np.linspace(0, 1, 4097)[:,None], 3, axis=1)
    # Unseen RGB inputs plus dark/bright stress points and an independent neutral ramp.
    random = rng.random((100000, 3))
    probes = np.concatenate([random, random**4, 1-random**4, neutrals])
    metrics = {}
    for key, (name, palette, contrast, lift) in LOOKS.items():
        path = ROOT / key / (key + ".cube")
        path.parent.mkdir(exist_ok=True)
        cube = transform(ref.grid(), key)
        from io import StringIO
        buffer = StringIO()
        buffer.write(f'# LUTBridge original print-inspired SDR sRGB transform\n# Author: Aamir Khan (@iamaamir)\n# https://github.com/iamaamir/lutbridge\nTITLE "LUTBridge {name}"\nLUT_3D_SIZE 33\nDOMAIN_MIN 0.0 0.0 0.0\nDOMAIN_MAX 1.0 1.0 1.0\n')
        np.savetxt(buffer, cube.reshape(-1,3), fmt="%.8f")
        data = buffer.getvalue().encode("ascii")
        if args.check:
            assert path.read_bytes() == data, path
        else:
            path.write_bytes(data)
        table = ref.read_cube(path)
        predicted = ref.sample_cube(table, probes)
        expected = transform(probes, key)
        error = abs(predicted - expected) * 255
        neutral_output = ref.sample_cube(table, neutrals)
        neutral_y = decode(neutral_output) @ WEIGHTS
        assert table.shape == (33,33,33,3) and np.isfinite(table).all()
        assert table.min() >= 0 and table.max() <= 1
        assert np.diff(neutral_y).min() > 0
        assert np.percentile(error,99) <= 1 and error.max() <= 3
        metrics[key] = {
            "sha256": hashlib.sha256(data).hexdigest(), "size": 33, "probes": len(probes),
            "p99_abs_error_8bit_codes": round(float(np.percentile(error,99)),6),
            "max_abs_error_8bit_codes": round(float(error.max()),6),
            "neutral_luminance_strictly_increasing": True,
            "output_range": [float(table.min()), float(table.max())],
            "palette_srgb_hex": palette, "contrast": contrast, "lift": lift,
            "neutral_samples_rgb8": np.rint(ref.sample_cube(table,np.repeat(np.linspace(0,1,5)[:,None],3,axis=1))*255).astype(int).tolist(),
        }
    report = json.dumps(metrics,indent=2)+"\n"
    if args.check:
        assert (ROOT/"metrics.json").read_text() == report
    else:
        (ROOT/"metrics.json").write_text(report)
    print(report)


if __name__ == "__main__":
    main()
