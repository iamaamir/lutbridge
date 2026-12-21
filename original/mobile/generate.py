"""Generate original, image-referred SDR sRGB LUTs.

Requires Python 3 and NumPy. The input and output are encoded sRGB,
not scene-linear, RAW, HDR, or camera log. CUBE red index varies fastest.
"""
from pathlib import Path
import argparse
import json
import numpy as np

# Published Oklab matrices: https://bottosson.github.io/posts/oklab/
RGB_TO_LMS = np.array([
    [0.4122214708, 0.5363325363, 0.0514459929],
    [0.2119034982, 0.6806995451, 0.1073969566],
    [0.0883024619, 0.2817188376, 0.6299787005],
])
LMS_TO_LAB = np.array([
    [0.2104542553, 0.7936177850, -0.0040720468],
    [1.9779984951, -2.4285922050, 0.4505937099],
    [0.0259040371, 0.7827717662, -0.8086757660],
])
# Normalize published coefficient rounding so exact white maps to (1,0,0)
# and the neutral anchor is the gray axis. Changes are below 4e-8.
RGB_TO_LMS /= RGB_TO_LMS.sum(axis=1, keepdims=True)
LMS_TO_LAB[:, 2] = np.array([1.0, 0.0, 0.0]) - LMS_TO_LAB[:, :2].sum(axis=1)
LAB_TO_LMS = np.linalg.inv(LMS_TO_LAB)
LMS_TO_RGB = np.linalg.inv(RGB_TO_LMS)
LOOKS = ("documentary", "portrait", "cinematic-night", "silver-gelatin",
         "teal-orange", "bleach-bypass", "cross-process", "vintage-fade", "golden-hour")
NAMES = dict(zip(LOOKS, ("Documentary", "Portrait", "Cinematic Night", "Silver Gelatin",
                         "Teal & Orange", "Bleach Bypass", "Cross Process",
                         "Vintage Fade", "Golden Hour")))

SIZE = 33


def decode_srgb(rgb):
    """IEC sRGB EOTF; encoded [0,1] to linear-light [0,1]."""
    rgb = np.asarray(rgb, dtype=np.float64)
    return np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)


def encode_srgb(linear):
    """Inverse EOTF; only receives in-gamut linear-light RGB."""
    if np.min(linear) < -1e-9 or np.max(linear) > 1 + 1e-9:
        raise ValueError("linear RGB outside display gamut")
    linear = np.clip(linear, 0, 1)  # numerical roundoff only
    return np.where(linear <= 0.0031308, linear * 12.92,
                    1.055 * linear ** (1 / 2.4) - 0.055)


def to_oklab(linear):
    return np.cbrt(linear @ RGB_TO_LMS.T) @ LMS_TO_LAB.T


def from_oklab(lab):
    return ((lab @ LAB_TO_LMS.T) ** 3) @ LMS_TO_RGB.T


def smoothstep(lo, hi, x):
    t = np.clip((x - lo) / (hi - lo), 0, 1)
    return t * t * (3 - 2 * t)


def tone(l, contrast, lift):
    # Endpoint-preserving cubic, derivative positive for our parameters.
    return l + l * (1 - l) * (contrast * (l - 0.5) + lift)


def guarded_tone(l, rgb, contrast, lift):
    # Fade lightness adjustments at the relevant RGB boundary. This avoids
    # forcing a bright saturated color toward white or crushing a dark one
    # against a gamut face. The guard is smooth in encoded sRGB.
    delta = tone(l, contrast, lift) - l
    room = np.where(delta >= 0, 1 - rgb.max(axis=1), rgb.min(axis=1))
    return l + delta * smoothstep(0, 0.25, room)


def in_gamut(linear):
    return np.all((linear >= -1e-12) & (linear <= 1 + 1e-12), axis=-1)


def gamut_map(lab):
    """Reduce chroma at fixed Oklab L and hue; do not clip RGB channels."""
    rgb = from_oklab(lab)
    mask = ~in_gamut(rgb)
    if not np.any(mask):
        return rgb
    target = lab[mask].copy()
    lo = np.zeros(len(target))
    hi = np.ones(len(target))
    # The achromatic anchor is in gamut for L in [0,1].
    for _ in range(25):
        mid = (lo + hi) / 2
        probe = target.copy()
        probe[:, 1:] *= mid[:, None]
        valid = in_gamut(from_oklab(probe))
        lo = np.where(valid, mid, lo)
        hi = np.where(valid, hi, mid)
    target[:, 1:] *= lo[:, None]
    rgb[mask] = from_oklab(target)
    return rgb


def hue_distance(hue, target_degrees):
    difference = hue - np.deg2rad(target_degrees)
    return np.arctan2(np.sin(difference), np.cos(difference))


def tint_guard(rgb, chroma):
    """Smoothly taper creative color offsets near strong RGB boundaries."""
    return ((1 - 0.85 * smoothstep(0.045, 0.17, chroma)) *
            smoothstep(0, 0.14, rgb.min(axis=1)) *
            smoothstep(0, 0.16, 1 - rgb.max(axis=1)))


def classic_transform(look, l, ab, c, rgb):
    h = np.arctan2(ab[:, 1], ab[:, 0])
    guard = tint_guard(rgb, c)
    shadow = smoothstep(0.03, 0.20, l) * (1 - smoothstep(0.30, 0.70, l))
    highlight = smoothstep(0.40, 0.73, l) * (1 - smoothstep(0.85, 1.00, l))
    if look == "teal-orange":
        # Draw cool hues toward teal and warm hues toward orange.
        cool = np.exp((np.cos(hue_distance(h, 240)) - 1) / np.deg2rad(34)**2)
        warm = np.exp((np.cos(hue_distance(h, 50)) - 1) / np.deg2rad(33)**2)
        edge = smoothstep(0, 0.22, rgb.min(axis=1)) * smoothstep(0, 0.22, 1-rgb.max(axis=1))
        cool_mix, warm_mix = 0.40 * edge * cool, 0.15 * edge * warm
        teal = np.array([np.cos(np.deg2rad(195)), np.sin(np.deg2rad(195))])
        orange = np.array([np.cos(np.deg2rad(50)), np.sin(np.deg2rad(50))])
        color = ((1-cool_mix-warm_mix)[:, None] * ab +
                 c[:, None] * (cool_mix[:, None]*teal + warm_mix[:, None]*orange))
        color *= (0.91 - 0.42*cool)[:, None]
        color += guard[:, None] * (
            shadow[:, None] * np.array([-0.024, -0.012]) +
            highlight[:, None] * np.array([0.018, 0.027]))
        return guarded_tone(l, rgb, 0.60, 0.035), color
    if look == "bleach-bypass":
        return guarded_tone(l, rgb, 0.96, 0.005), ab * 0.53
    if look == "cross-process":
        color = ab * 0.85 + guard[:, None] * (
            shadow[:, None] * np.array([0.018, -0.022]) +
            highlight[:, None] * np.array([-0.022, 0.037]))
        return guarded_tone(l, rgb, 0.72, 0.015), color
    if look == "vintage-fade":
        # Intentionally lift neutral black to 18 and soften white to 247.
        gray = encode_srgb(guarded_tone(l, rgb, -0.32, 0.025)**3)
        target_l = np.cbrt(decode_srgb((18 + 229 * gray)/255))
        color = ab * (0.66*smoothstep(0, 0.13, rgb.max(axis=1)))[:, None] + guard[:, None] * (
            shadow[:, None] * np.array([-0.007, 0.010]) +
            highlight[:, None] * np.array([0.009, 0.022]))
        return target_l, color
    if look == "golden-hour":
        warmth = smoothstep(0.16, 0.48, l) * (1 - smoothstep(0.80, 1.00, l))
        color = ab * 0.96 + (guard * warmth)[:, None] * np.array([0.014, 0.034])
        return guarded_tone(l, rgb, 0.12, 0.065), color
    raise ValueError(f"unknown classic look: {look}")


def transform(srgb, look):
    """Apply the original analytic transform to any [...,3] sRGB array."""
    srgb = np.asarray(srgb, dtype=np.float64)
    if srgb.shape[-1] != 3 or not np.all(np.isfinite(srgb)) or np.min(srgb) < 0 or np.max(srgb) > 1:
        raise ValueError("expected finite encoded sRGB in [0,1]")
    shape = srgb.shape
    rgb = srgb.reshape(-1, 3)
    linear = decode_srgb(rgb)
    if look == "silver-gelatin":
        # Standard linear-light sRGB/Rec.709 luminance, then a print-like
        # contrast curve on the neutral perceptual lightness axis.
        y = linear @ np.array([0.2126, 0.7152, 0.0722])
        value = encode_srgb(tone(np.cbrt(y), 0.95, 0.03) ** 3)
        return np.repeat(value[:, None], 3, axis=1).reshape(shape)

    # The sRGB blue cusp is not convex along every constant-Oklab-L hue
    # slice. Smoothly introduce a small linear-light neutral mixture for
    # near-boundary blues before the perceptual transform.
    blue = smoothstep(0.05, 0.22, rgb[:, 2] - np.maximum(rgb[:, 0], rgb[:, 1]))
    boundary = 1 - smoothstep(0.015, 0.15, np.minimum(rgb[:, 0], rgb[:, 1]))
    premix = (0.065 * blue * boundary)[:, None]
    y = (linear @ np.array([0.2126, 0.7152, 0.0722]))[:, None]
    lab = to_oklab(linear * (1 - premix) + y * premix)
    l = np.clip(lab[:, 0], 0, 1)
    ab = lab[:, 1:].copy()
    neutral = np.max(rgb, axis=1) == np.min(rgb, axis=1)
    ab[neutral] = 0
    c = np.linalg.norm(ab, axis=1)
    if look == "documentary":
        lab[:, 0] = guarded_tone(l, rgb, 0.32, 0.035)
        lab[:, 1:] = ab * 0.93
    elif look == "portrait":
        # Color-selective protection, not identity or face detection.
        angle = np.arctan2(ab[:, 1], ab[:, 0])
        distance = np.arctan2(np.sin(angle - np.deg2rad(48)),
                              np.cos(angle - np.deg2rad(48)))
        skin_like = np.exp(-0.5 * (distance / np.deg2rad(27)) ** 2)
        skin_like *= smoothstep(0.015, 0.055, c)
        lab[:, 0] = guarded_tone(l, rgb, -0.38, 0.08 + 0.035 * skin_like)
        lab[:, 1:] = ab * (0.89 + 0.09 * skin_like[:, None])
    elif look == "cinematic-night":
        lab[:, 0] = guarded_tone(l, rgb, 0.48, 0.075)
        low = smoothstep(0.02, 0.18, l) * (1 - smoothstep(0.28, 0.67, l))
        high = smoothstep(0.40, 0.75, l) * (1 - smoothstep(0.83, 1.00, l))
        # Protect saturated light sources and colored shadows; allow
        # stronger tint closer to the neutral axis.
        protect = (1 - 0.85 * smoothstep(0.045, 0.17, c))
        protect *= smoothstep(0, 0.11, rgb.min(axis=1))
        protect *= smoothstep(0, 0.12, 1 - rgb.max(axis=1))
        lab[:, 1:] = ab * (0.98 - 0.10 * smoothstep(0.10, 0.27, c))[:, None]
        lab[:, 1:] += protect[:, None] * (
            low[:, None] * np.array([-0.014, -0.022]) +
            high[:, None] * np.array([0.009, 0.016]))
    elif look in LOOKS[4:]:
        lab[:, 0], lab[:, 1:] = classic_transform(look, l, ab, c, rgb)
    else:
        raise ValueError(f"unknown look: {look}")
    mapped = encode_srgb(gamut_map(lab))
    # Force exact achromatic endpoints and neutral ramps for neutral looks.
    if look in ("documentary", "portrait", "bleach-bypass"):
        gray = encode_srgb(lab[neutral, 0] ** 3) if np.any(neutral) else np.empty(0)
        mapped[neutral] = gray[:, None]
    mapped[np.all(rgb == 0, axis=1)] = 18/255 if look == "vintage-fade" else 0
    mapped[np.all(rgb == 1, axis=1)] = 247/255 if look == "vintage-fade" else 1
    return mapped.reshape(shape)


def grid():
    x = np.linspace(0, 1, SIZE)
    b, g, r = np.meshgrid(x, x, x, indexing="ij")
    return np.stack((r, g, b), axis=-1)


def write_cube(path, look, values):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="ascii", newline="\n") as f:
        f.write("# LUTBridge original creative SDR sRGB transform\n")
        f.write("# Author: Aamir Khan (@iamaamir) - LUTBridge\n")
        f.write("# Project: https://github.com/iamaamir/lutbridge\n")
        f.write(f'TITLE "LUTBridge {NAMES[look]}"\nLUT_3D_SIZE {SIZE}\n')
        f.write("DOMAIN_MIN 0.0 0.0 0.0\nDOMAIN_MAX 1.0 1.0 1.0\n")
        np.savetxt(f, values.reshape(-1, 3), fmt="%.8f")


def read_cube(path):
    lines = path.read_text(encoding="ascii").splitlines()
    if f"LUT_3D_SIZE {SIZE}" not in lines:
        raise ValueError("unexpected LUT size")
    values = np.array([list(map(float, row.split())) for row in lines
                       if row and row[0].isdigit()])
    if values.shape != (SIZE ** 3, 3):
        raise ValueError("unexpected row count")
    return values.reshape(SIZE, SIZE, SIZE, 3)


def sample_cube(values, rgb):
    """Independent trilinear sampling of serialized B,G,R grid."""
    rgb = np.asarray(rgb, dtype=np.float64)
    shape = rgb.shape
    positions = rgb.reshape(-1, 3) * (SIZE - 1)
    lo = np.minimum(positions.astype(int), SIZE - 2)
    f = positions - lo
    out = np.zeros_like(positions)
    for dr in (0, 1):
        for dg in (0, 1):
            for db in (0, 1):
                w = ((f[:, 0] if dr else 1-f[:, 0]) *
                     (f[:, 1] if dg else 1-f[:, 1]) *
                     (f[:, 2] if db else 1-f[:, 2]))
                out += w[:, None] * values[lo[:, 2]+db, lo[:, 1]+dg, lo[:, 0]+dr]
    return out.reshape(shape)


def validate(directory):
    random = np.random.default_rng(20261221)
    # Held-out RGBs plus stress coverage near black, white, gamut faces.
    held = random.random((100_000, 3))
    dark = random.random((10_000, 3)) * 0.06
    bright = 1 - random.random((10_000, 3)) * 0.06
    faces = random.random((12_000, 3))
    faces[np.arange(len(faces)), random.integers(0, 3, len(faces))] = random.integers(0, 2, len(faces))
    gray = np.repeat(np.linspace(0, 1, 4097)[:, None], 3, axis=1)
    samples = np.vstack((held, dark, bright, faces, gray))
    recovered = encode_srgb(from_oklab(to_oklab(decode_srgb(samples))))
    assert np.max(np.abs(recovered - samples)) < 1e-9
    # Verify red-fast serialization and independent interpolator with identity.
    assert np.max(np.abs(sample_cube(grid(), samples) - samples)) < 1e-12
    report = {"grid_size": SIZE, "held_out_random": len(held),
              "stress_samples": len(samples) - len(held), "looks": {}}
    for look in LOOKS:
        values = read_cube(directory / look / f"{look}.cube")
        direct = transform(samples, look)
        predicted = sample_cube(values, samples)
        assert np.all(np.isfinite(values)) and np.min(values) >= 0 and np.max(values) <= 1
        assert np.min(predicted) >= -1e-12 and np.max(predicted) <= 1 + 1e-12
        black, white = (18/255, 247/255) if look == "vintage-fade" else (0, 1)
        assert np.max(np.abs(values[0, 0, 0] - black)) < 5.1e-9
        assert np.max(np.abs(values[-1, -1, -1] - white)) < 5.1e-9
        assert np.max(np.abs(values - transform(grid(), look))) < 5.1e-9
        ramp = predicted[-len(gray):]
        neutral_l = to_oklab(decode_srgb(ramp))[:, 0]
        assert np.min(np.diff(neutral_l)) >= -1e-9
        if look in ("documentary", "portrait", "bleach-bypass", "silver-gelatin"):
            assert np.max(np.ptp(ramp, axis=-1)) * 255 < 1.0
        if look == "silver-gelatin":
            assert np.max(np.ptp(predicted, axis=-1)) < 1e-12
        rgb_error = np.abs(predicted - direct) * 255
        de = np.linalg.norm(to_oklab(decode_srgb(predicted)) - to_oklab(decode_srgb(direct)), axis=-1)
        # This is Oklab Euclidean distance, not CIEDE2000.
        report["looks"][look] = {
            "mean_absolute_rgb_error_8bit_held_out": float(rgb_error[:len(held)].mean()),
            "p95_absolute_rgb_error_8bit_held_out": float(np.percentile(rgb_error[:len(held)], 95)),
            "max_absolute_rgb_error_8bit_all": float(rgb_error.max()),
            "mean_delta_ok_held_out": float(de[:len(held)].mean()),
            "p95_delta_ok_held_out": float(np.percentile(de[:len(held)], 95)),
            "max_delta_ok_all": float(de.max()),
            "max_gray_channel_spread_8bit": float(np.ptp(ramp, axis=-1).max()*255),
            "min_gray_lightness_step": float(np.diff(neutral_l).min()),
            "all_grid_values_in_gamut": True,
            "exact_black_and_white": look != "vintage-fade",
        }
        # Practical approximation gate; not a claim of perceptual invisibility.
        assert np.percentile(rgb_error[:len(held)], 95) < 0.5, look
        assert rgb_error.max() < 5.0, look
        assert np.percentile(de[:len(held)], 95) < 0.001, look
        assert de.max() < 0.01, look
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    for look in LOOKS:
        write_cube(args.output / look / f"{look}.cube", look, transform(grid(), look))
    report = validate(args.output)
    path = args.output / "validation" / "metrics.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
