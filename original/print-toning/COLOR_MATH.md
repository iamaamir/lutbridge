# Color mathematics — Photographic Print & Toning

These are original digital interpretations of photographic printing and toning. They do not model the chemistry, spectral sensitivity, paper texture or grain of a physical print. All three discard source chroma at full strength.

## Transform

1. Decode SDR sRGB using the standard piecewise transfer function: for encoded channel `x ≤ 0.04045`, `linear = x / 12.92`; otherwise `linear = ((x + 0.055) / 1.055)^2.4`.
2. Compute linear relative luminance `Y = 0.2126 R + 0.7152 G + 0.0722 B`. Encode Y using the inverse sRGB transfer function to obtain g, a neutral gray coordinate.
3. Shape contrast with `t = g + g(1-g)[c(g-0.5)+l]`. The endpoints stay 0 and 1. The derivative remains positive for all three parameter pairs below: `t' = 1 + (1-2g)[c(g-0.5)+l] + c g(1-g)`.
4. Decode five artistic sRGB control colors to linear light. Compute a quartic Bézier color ramp with weights `(1-t)^4, 4(1-t)^3t, 6(1-t)^2t², 4(1-t)t³, t⁴`. The weights are nonnegative and sum to one. The linear RGB output is a convex combination of in-gamut colors. Each control channel increases, so the ramp is strictly monotone in relative luminance. Intermediate controls shape the curve; they are not colors the ramp must pass through.
5. Encode the result to SDR sRGB and sample it on a uniform 33³ RGB grid, red fastest. The editor uses trilinear interpolation.

| Look | c | l | sRGB control colors (dark to light) |
| --- | ---: | ---: | --- |
| Cyanotype | 0.28 | 0 | #071F3B → #124778 → #538CB5 → #A5CBDE → #F3F5EB |
| Platinum | −0.20 | 0.035 | #151311 → #45423F → #84807A → #C5C1B7 → #F1EFE6 |
| Split Tone | 0.32 | 0.01 | #151F2C → #3D5266 → #858684 → #C7BBA2 → #F5E9D1 |

The palettes and tone parameters are artistic choices, not measurements of historic prints. Platinum intentionally uses a softer warm-neutral palette; Cyanotype uses deep blue and paper ivory; Split Tone transitions from cool slate to warm ivory. Reduced intensity mixes back original color in the viewer.

## Numerical validation

The existing independent Python trilinear sampler tests the serialized CUBE against the analytic transform on 304,097 RGB inputs per look (random, dark/bright stress inputs and a 4,097-point neutral ramp). Errors are absolute channel differences scaled to 8-bit code values, before pixel rounding. All LUTs are finite and in gamut; sampled neutral luminance strictly increases.

| Look | 99th-percentile error | Maximum error |
| --- | ---: | ---: |
| Cyanotype | 0.1292 | 0.2908 |
| Platinum | 0.1635 | 0.2986 |
| Split Tone | 0.1100 | 0.2493 |

See [metrics](metrics.json) for hashes, palette parameters and neutral swatches. These tests establish numerical fidelity to the defining transform, not physical print matching or aesthetic quality. The browser engine is tested separately against the serialized tables.

Regenerate with `python original/print-toning/generate.py` from the repository root, or add `--check` to verify checked-in files. Uses the existing NumPy authoring environment; no browser dependency.
