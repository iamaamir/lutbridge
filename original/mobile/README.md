# Original mobile photography LUTs

[Browse curated photo examples for each LUT](../../examples/).

Eleven original creative looks (nine Core and two Enhanced) for mobile photographs, designed in SDR sRGB. No existing commercial profile is copied or sampled. The transforms are mathematical, global, and reproducible.

[![Nine Core LUTs on one photograph](comparison.jpg)](comparison.jpg)

| Look | Recommended subjects | CUBE |
| --- | --- | --- |
| [Documentary](documentary/) | Street, travel, everyday photographs | [Download](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/original/mobile/documentary/documentary.cube) |
| [Portrait](portrait/) | People, indoor light | [Download](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/original/mobile/portrait/portrait.cube) |
| [Cinematic Night](cinematic-night/) | Mixed urban lighting, night streets | [Download](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/original/mobile/cinematic-night/cinematic-night.cube) |
| [Cinematic Night Enhanced](cinematic-night-enhanced/) | Atmospheric night streets, lit architecture, blue hour | [Download](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/original/mobile/cinematic-night-enhanced/cinematic-night-enhanced.cube) |
| [Silver Gelatin](silver-gelatin/) | Monochrome architecture, landscape, street | [Download](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/original/mobile/silver-gelatin/silver-gelatin.cube) |
| [Teal & Orange](teal-orange/) | Street, architecture, complementary colors | [Download](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/original/mobile/teal-orange/teal-orange.cube) |
| [Teal & Orange Enhanced](teal-orange-enhanced/) | Complementary landscapes, coastal travel, warm architecture | [Download](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/original/mobile/teal-orange-enhanced/teal-orange-enhanced.cube) |
| [Bleach Bypass](bleach-bypass/) | Industrial, dramatic architecture and street | [Download](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/original/mobile/bleach-bypass/bleach-bypass.cube) |
| [Cross Process](cross-process/) | Travel, daylight, editorial | [Download](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/original/mobile/cross-process/cross-process.cube) |
| [Vintage Fade](vintage-fade/) | Nostalgic street, travel, family photographs | [Download](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/original/mobile/vintage-fade/vintage-fade.cube) |
| [Golden Hour](golden-hour/) | Warm travel scenes and portraits | [Download](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/original/mobile/golden-hour/golden-hour.cube) |

## Enhanced comparisons

[![Cinematic Night vs Cinematic Night Enhanced at 100%](../../examples/cinematic-night-enhanced/core-vs-enhanced.jpg)](../../examples/cinematic-night-enhanced/core-vs-enhanced.jpg)

Photo: [Wilfredo Rodríguez (Wilfredor)](https://commons.wikimedia.org/wiki/File:Chateau_Frontenac_at_dusk_in_Quebec_City.jpg) · [CC0](https://creativecommons.org/publicdomain/zero/1.0/). Resized and LUTs applied; see [Cinematic Night Enhanced](cinematic-night-enhanced/) for three source comparisons.

[![Teal & Orange vs Teal & Orange Enhanced at 100%](../../examples/teal-orange-enhanced/core-vs-enhanced.jpg)](../../examples/teal-orange-enhanced/core-vs-enhanced.jpg)

Photos: [Joseph Argus](https://commons.wikimedia.org/wiki/File:Sloping_Sand_(Unsplash).jpg) · [CC0](https://creativecommons.org/publicdomain/zero/1.0/); Aamir Khan, used with permission. See [Teal & Orange Enhanced](teal-orange-enhanced/) for three source comparisons.

## Core individual showcases

[![Source and LUT results for nine selected photographs](showcases.jpg)](showcases.jpg)

[Four foundational LUTs on all eight test photographs](validation/all-photos.jpg) · [Five classic LUTs on all eight test photographs](validation/all-classic-photos.jpg).

For the Core comparison, the source is the same sRGB JPEG used in the earlier comparison; the output is the published LUT applied at 100% using trilinear interpolation. There are no other edits. Photographs by Aamir Khan ([@iamaamir](https://github.com/iamaamir)), used with permission for this project; no separate reuse license is granted for the photographs.

## Color pipeline

1. For Teal & Orange Enhanced, first apply a bounded encoded-RGB blue-to-teal channel mix. Decode encoded sRGB with its piecewise transfer function to linear-light RGB.
2. For color looks, convert linear RGB to Oklab. Adjust perceptual lightness and chroma independently; for stylized looks, apply controlled opponent-color tints and selective hue changes.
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
| Cinematic Night Enhanced | 0.081 | 0.260 | 1.577 |
| Silver Gelatin | 0.027 | 0.077 | 0.310 |
| Teal & Orange | 0.075 | 0.245 | 3.190 |
| Teal & Orange Enhanced | 0.084 | 0.275 | 1.811 |
| Bleach Bypass | 0.049 | 0.135 | 0.885 |
| Cross Process | 0.054 | 0.165 | 1.200 |
| Vintage Fade | 0.036 | 0.116 | 1.702 |
| Golden Hour | 0.064 | 0.224 | 3.629 |

All nine Core LUTs have valid in-gamut grid entries and monotonic gray lightness. Eight preserve exact black and white; Vintage Fade deliberately maps black to neutral 18 and white to neutral 247 (8-bit sRGB). Documentary, Portrait and Bleach Bypass retain a nearly neutral gray ramp (maximum channel spread below one 8-bit code value); Silver Gelatin is exactly monochrome. Other stylized looks deliberately tint intermediate gray tones. Both Enhanced LUTs independently pass gamut, black/white endpoint and monotonic gray lightness tests; see [Cinematic Night Enhanced metrics](cinematic-night-enhanced/metrics.json) and [Teal & Orange Enhanced metrics](teal-orange-enhanced/metrics.json). Core photo endpoint counts are included for all 72 renders and do not measure recoverable detail. In 71 of 72 renders the fraction of pixels at any 8-bit channel endpoint did not increase; Golden Hour on Rampur station increased it by 0.038 percentage points.

[Full numerical results](validation/metrics.json) · [Photo endpoint metrics](validation/photo-metrics.json) · [Color swatches](validation/swatches.json)

## Generate and test

From this folder, create a Python virtual environment, install the dependencies, generate and validate the CUBE files, and render the photographs already in this repository:

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python generate.py
python render.py
python cinematic-night-enhanced/generate_enhanced.py
python cinematic-night-enhanced/validate.py
python teal-orange-enhanced/generate_enhanced.py
python teal-orange-enhanced/validate.py
```

All eleven CUBE files are 33³, with 35,937 entries each. Import the relevant CUBE into an editor that accepts SDR sRGB 3D LUTs. Start at 100%, then reduce strength if desired.

**Status:** Core v2 and both Enhanced LUTs, numerically verified and previewed on real photos in software. The new files have not yet been imported or validated in Snapseed. They are not intended for log, RAW or HDR input.
