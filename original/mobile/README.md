# Original mobile photography LUTs

Four original creative looks for mobile photographs, designed in SDR sRGB. No existing commercial profile is copied or sampled. The transforms are mathematical, global, and reproducible.

[![Four LUTs on one photograph](comparison.jpg)](comparison.jpg)

| Look | Recommended subjects | CUBE |
| --- | --- | --- |
| [Documentary](documentary/) | Street, travel, everyday photographs | [Download](documentary/documentary.cube) |
| [Portrait](portrait/) | People, indoor light | [Download](portrait/portrait.cube) |
| [Cinematic Night](cinematic-night/) | Mixed urban lighting, night streets | [Download](cinematic-night/cinematic-night.cube) |
| [Silver Gelatin](silver-gelatin/) | Monochrome architecture, landscape, street | [Download](silver-gelatin/silver-gelatin.cube) |

## Individual showcases

[![Source and LUT results for four selected photographs](showcases.jpg)](showcases.jpg)

[See all four LUTs on all eight test photographs](validation/all-photos.jpg).

The source is the same sRGB JPEG used in the earlier comparison; the output is the published LUT applied at 100% using trilinear interpolation. There are no other edits. Photographs by Aamir Khan ([@iamaamir](https://github.com/iamaamir)), used with permission for this project; no separate reuse license is granted for the photographs.

## Color pipeline

1. Decode encoded sRGB with its piecewise transfer function to linear-light RGB.
2. For color looks, convert linear RGB to Oklab. Adjust perceptual lightness and chroma independently; for Cinematic Night only, apply a controlled opponent-color tint.
3. Reduce chroma at constant Oklab lightness and hue if the target falls outside sRGB. Near blue boundaries, smoothly mix a small amount of linear-luminance gray before the perceptual transform to avoid abrupt gamut transitions.
4. Re-encode to sRGB. Silver Gelatin takes a separate linear-light luminance path and produces exactly equal R, G, B channels.
5. Sample the analytic transform on a 33 × 33 × 33 RGB grid. Write red-fast CUBE entries with eight decimal places.

[Detailed equations and parameters](COLOR_MATH.md) · [Reproducible generator](generate.py)

## Numerical validation

The serialized LUTs were compared to their defining equations on 100,000 seeded random RGB colors that are not training samples, plus 36,097 stress samples (near-black, near-white, gamut faces and a dense neutral ramp). This measures interpolation fidelity, not aesthetic quality or application accuracy.

| Look | Mean absolute RGB error / 255 | 95th percentile absolute RGB error / 255 | Worst absolute RGB error / 255 (all samples) |
| --- | ---: | ---: | ---: |
| Documentary | 0.031 | 0.102 | 1.275 |
| Portrait | 0.027 | 0.094 | 0.713 |
| Cinematic Night | 0.063 | 0.198 | 4.521 |
| Silver Gelatin | 0.027 | 0.077 | 0.310 |

All four LUTs have valid in-gamut grid entries, exact black and white endpoints, and monotonic gray lightness. Documentary and Portrait have at most one 8-bit code value of interpolated RGB spread on neutral ramps; Silver Gelatin is exactly monochrome. Cinematic Night deliberately tints gray tones. In the eight-photo test, none of the 32 renders increased the fraction of pixels with any channel at an 8-bit endpoint; exact endpoint counts are not a measurement of recoverable detail.

[Full numerical results](validation/metrics.json) · [Photo endpoint metrics](validation/photo-metrics.json) · [Color swatches](validation/swatches.json)

## Generate and test

From this folder, create a Python virtual environment, install the dependencies, generate and validate the CUBE files, and render the photographs already in this repository:

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python generate.py
python render.py
```

The four CUBE files are 33³, with 35,937 entries each. Import the relevant CUBE into an editor that accepts SDR sRGB 3D LUTs. Start at 100%, then reduce strength if desired.

**Status:** original creative v1, numerically verified and rendered on eight photos in software. The new files have not yet been imported or validated in Snapseed. They are not intended for log, RAW or HDR input.
