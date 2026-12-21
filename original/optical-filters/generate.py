"""Generate original digital optical-filter approximations for SDR sRGB."""
from pathlib import Path
import argparse
import json
import sys
import numpy as np

# Reuse the existing mobile collection's sRGB transfer functions and CUBE sampler.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from mobile.generate import SIZE, decode_srgb, encode_srgb, grid, read_cube, sample_cube, to_oklab

WEIGHTS = {
    "red": np.array([0.88, 0.11, 0.01]),
    "green": np.array([0.10, 0.85, 0.05]),
    "blue": np.array([0.03, 0.17, 0.80]),
}
NEUTRAL = np.array([0.2126, 0.7152, 0.0722])


def monochrome(srgb, weights):
    """Linear-light, neutral-exposure-normalized RGB channel mixer.

    These are designed RGB responses, not measured optical transmissions.
    No additional tone curve: the neutral ramp remains the source ramp.
    """
    rgb = np.asarray(srgb, dtype=np.float64)
    weights = np.asarray(weights, dtype=np.float64)
    if (rgb.shape[-1] != 3 or not np.all(np.isfinite(rgb)) or
            np.min(rgb) < 0 or np.max(rgb) > 1):
        raise ValueError("expected finite encoded sRGB in [0,1]")
    if weights.shape != (3,) or not np.all(weights > 0) or not np.isclose(weights.sum(), 1, atol=1e-12, rtol=0):
        raise ValueError("weights must be positive and sum to one")
    gray = encode_srgb(decode_srgb(rgb) @ weights)
    return np.repeat(gray[..., None], 3, axis=-1)


def write_cube(path, name, values):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="ascii", newline="\n") as f:
        f.write("# LUTBridge original digital optical-filter approximation\n")
        f.write("# Author: Aamir Khan (@iamaamir) - LUTBridge\n")
        f.write("# Project: https://github.com/iamaamir/lutbridge\n")
        f.write(f'TITLE "LUTBridge Optical {name.title()}"\nLUT_3D_SIZE {SIZE}\n')
        f.write("DOMAIN_MIN 0.0 0.0 0.0\nDOMAIN_MAX 1.0 1.0 1.0\n")
        np.savetxt(f, values.reshape(-1, 3), fmt="%.8f")


def validate(root):
    rng = np.random.default_rng(20261221)
    held = rng.random((100_000, 3))
    dark = rng.random((10_000, 3))*0.06
    bright = 1-rng.random((10_000, 3))*0.06
    faces = rng.random((12_000, 3))
    faces[np.arange(len(faces)), rng.integers(0, 3, len(faces))] = rng.integers(0, 2, len(faces))
    gray = np.repeat(np.linspace(0, 1, 4097)[:, None], 3, axis=1)
    samples = np.vstack((held, dark, bright, faces, gray))
    assert np.max(np.abs(sample_cube(grid(), samples)-samples)) < 1e-12
    report = {"grid_size": SIZE, "held_out_random": len(held), "stress_samples": len(samples)-len(held), "filters": {}}
    for i, (name, weights) in enumerate(WEIGHTS.items()):
        cube = read_cube(root/name/f"optical-{name}.cube")
        direct = monochrome(samples, weights)
        test = sample_cube(cube, samples)
        assert np.all(np.isfinite(cube)) and np.min(cube) >= 0 and np.max(cube) <= 1
        assert np.array_equal(cube[0,0,0], [0,0,0])
        assert np.array_equal(cube[-1,-1,-1], [1,1,1])
        assert np.max(np.ptp(cube, axis=-1)) == 0
        assert np.max(np.ptp(test, axis=-1)) < 1e-12
        assert np.max(np.abs(cube-monochrome(grid(),weights))) < 5.1e-9
        # A positive mixture must be monotonic on every R, G or B axis.
        for axis in range(3):
            assert np.min(np.diff(cube[...,0], axis=axis)) >= 0
        ramp = test[-len(gray):,0]
        gray_error = np.abs(ramp-gray[:,0])*255
        assert np.min(np.diff(ramp)) > 0
        assert np.max(np.abs(direct[-len(gray):]-gray)) < 1e-12
        assert np.max(gray_error) < 1.0
        primary = sample_cube(cube, np.eye(3))[:,0]
        assert np.argmax(primary) == i
        # Output is exactly the weighted energy of each primary, within CUBE precision.
        assert np.max(np.abs(decode_srgb(primary)-weights)) < 1e-7
        err = np.abs(test-direct)*255
        delta = np.linalg.norm(to_oklab(decode_srgb(test))-to_oklab(decode_srgb(direct)), axis=-1)
        assert np.percentile(err[:len(held)],95) < 0.5
        assert np.max(err) < 5.0
        assert np.percentile(delta[:len(held)],95) < 0.001
        assert np.max(delta) < 0.01
        report["filters"][name] = {
            "linear_rgb_weights": weights.tolist(), "pure_primary_output_8bit": np.rint(primary*255).astype(int).tolist(),
            "mean_absolute_rgb_error_8bit_held_out": float(err[:len(held)].mean()),
            "p95_absolute_rgb_error_8bit_held_out": float(np.percentile(err[:len(held)],95)),
            "max_absolute_rgb_error_8bit_all": float(err.max()),
            "mean_delta_ok_held_out": float(delta[:len(held)].mean()),
            "p95_delta_ok_held_out": float(np.percentile(delta[:len(held)],95)),
            "max_delta_ok_all": float(delta.max()),
            "max_neutral_ramp_error_8bit": float(gray_error.max()),
            "all_grid_values_in_gamut": True, "exact_black_and_white": True,
            "equal_output_channels": True, "axis_monotonic": True,
        }
    return report


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,default=Path(__file__).resolve().parent)
    args=parser.parse_args()
    for name,weights in WEIGHTS.items():
        write_cube(args.output/name/f"optical-{name}.cube",name,monochrome(grid(),weights))
    report=validate(args.output)
    path=args.output/"validation"/"metrics.json";path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report,indent=2))


if __name__=="__main__":
    main()
