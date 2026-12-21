# Monochrome optical-filter collection

[Browse two curated photo examples for each LUT](../../examples/).

Three original **digital approximations** of common red, green and blue black-and-white optical filters for mobile photography. They convert a color SDR sRGB photograph into neutral monochrome, not a colored tint.

[![Source, neutral monochrome and all three optical-filter looks](comparison.jpg)](comparison.jpg)

| Filter | Linear-light RGB weights | Typical use | CUBE |
| --- | --- | --- | --- |
| [Red](red/) | 0.88, 0.11, 0.01 | Dark skies, cloud separation, bright warm colors | [Download](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/original/optical-filters/red/optical-red.cube) |
| [Green](green/) | 0.10, 0.85, 0.05 | Foliage and separation of green subjects from reds and blues | [Download](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/original/optical-filters/green/optical-green.cube) |
| [Blue](blue/) | 0.03, 0.17, 0.80 | Brighter blue skies, darker warm-colored subjects, expressive portraits | [Download](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/original/optical-filters/blue/optical-blue.cube) |

The weights are intentionally designed, not fitted to a particular manufacturer's filter. They sum to one, so the analytic response to neutral gray is identical for every filter. Positive coefficients and an increasing sRGB transfer function retain a monotonic response to each channel. No creative contrast curve, tint or grain has been added.

## Individual showcases

[![Three selected before-and-after photographs](showcases.jpg)](showcases.jpg)

[All three filters and a neutral monochrome baseline on eight photographs](validation/all-photos.jpg).

Photographs by Aamir Khan ([@iamaamir](https://github.com/iamaamir)), used with permission for this project; no separate reuse license is granted for the photographs. Filters are software-rendered at 100% using trilinear interpolation. The baseline uses standard sRGB linear-light relative luminance weights, not the Silver Gelatin creative tone curve.

## Color conversion

[![Encoded RGB color patches and their neutral, red, green and blue grayscale responses](color-conversion.png)](color-conversion.png)

Example: a pure encoded sRGB blue (0, 0, 255) becomes gray 25 with the Red filter, 63 with Green and 231 with Blue. Pure gray input remains neutral and analytically unchanged.

[Full equations and limitations](COLOR_MATH.md) · [Numerical swatches](validation/swatches.json)

## Validation

Each 33³ CUBE contains 35,937 samples. The serialized LUT was tested on 100,000 random RGB inputs plus 36,097 stress samples, using the same engineering tolerances as the original mobile collection.

| Filter | Mean absolute RGB error / 255 | 95th percentile / 255 | Maximum error / 255, all samples |
| --- | ---: | ---: | ---: |
| Red | 0.019 | 0.066 | 0.243 |
| Green | 0.021 | 0.067 | 0.194 |
| Blue | 0.022 | 0.064 | 0.193 |

All three preserve exact black and white, yield identical R/G/B channels, and are monotonic on all grid axes. The maximum neutral-ramp interpolation error is 0.111 of an 8-bit code value or less. Numerical results measure fidelity to our defined equations, not physical-filter or visual matching.

[Full numerical results](validation/metrics.json) · [24 photographed filter results, tonal statistics](validation/photo-metrics.json) · [Generator](generate.py)

## Generate and render

From this folder, use the shared dependencies from the mobile collection:

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r ../mobile/requirements.txt
python generate.py
python render.py
```

Import a CUBE into a compatible editor and apply it to a **color** SDR sRGB photo at 100% for the full effect. A lower strength may restore some original color if the editor blends RGB values.

**Status:** numerical validation and software-rendered examples completed. New CUBEs have not yet been individually validated in Snapseed. Real optical behavior depends on spectra, filter transmission and sensor sensitivity; these are creative RGB-domain approximations.
