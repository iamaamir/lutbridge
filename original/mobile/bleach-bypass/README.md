# Bleach Bypass

A higher-contrast, low-chroma digital interpretation of the bleach-bypass aesthetic. Industrial, dramatic and neutral; not a chemical process simulation.

**[Download bleach-bypass.cube](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/original/mobile/bleach-bypass/bleach-bypass.cube)**

## When to use or avoid

- **Use:** Industrial settings, weathered surfaces and dramatic street scenes. Reduces color and strengthens contrast.
- **Avoid:** Soft portraits or underexposed scenes; muted skin and dark shadows can become harsh.

## Curated photo examples

Two subjects selected to demonstrate this LUT. Source on the left, LUT at 100% on the right. Software-rendered in sRGB; no additional grading.

**Abandoned tank.** Metal texture and desaturated shadows.

[![Bleach Bypass before and after: Abandoned tank](../../../examples/bleach-bypass/example-1.jpg)](../../../examples/bleach-bypass/example-1.jpg)

Photo: [darkday from Brisbane, Australia](https://commons.wikimedia.org/wiki/File:Abandoned_Tank_(16546449646).jpg) · [CC BY 2.0](https://creativecommons.org/licenses/by/2.0). Resized and LUT applied; image adaptation under the same license.

**Outdoor worker.** Contrast and muted clothing and surroundings.

[![Bleach Bypass before and after: Outdoor worker](../../../examples/bleach-bypass/example-2.jpg)](../../../examples/bleach-bypass/example-2.jpg)

Photo: [Shixart1985](https://commons.wikimedia.org/wiki/File:Man_carrying_bucket_while_walking_in_outdoor_space.jpg) · [CC BY 2.0](https://creativecommons.org/licenses/by/2.0). Resized and LUT applied; image adaptation under the same license.

## Photo showcase

| Source | Bleach Bypass at 100% |
| :---: | :---: |
| [![Source](../../../lightroom/comparison/showcases/atrium.jpg)](../../../lightroom/comparison/showcases/atrium.jpg) | [![Result](showcase.jpg)](showcase.jpg) |

[View the common orange-building comparison](comparison.jpg) · [All original looks and photo attribution](../)

## Color conversion

![8-bit sRGB input and output swatches](color-conversion.png)

Representative RGB input and output values, directly calculated by trilinear interpolation of the published CUBE and rounded to the nearest 8-bit code. Skin-like values are illustrative.

<details>
<summary>Numerical swatches</summary>

| Sample | Input RGB | Output RGB |
| --- | --- | --- |
| Black | 0, 0, 0 | 0, 0, 0 |
| Deep gray | 32, 32, 32 | 27, 27, 27 |
| Dark gray | 64, 64, 64 | 57, 57, 57 |
| Mid gray | 128, 128, 128 | 135, 135, 135 |
| Light gray | 192, 192, 192 | 207, 207, 207 |
| White | 255, 255, 255 | 255, 255, 255 |
| Red | 255, 0, 0 | 206, 100, 86 |
| Green | 0, 255, 0 | 147, 237, 140 |
| Blue | 0, 0, 255 | 41, 76, 172 |
| Cyan | 0, 255, 255 | 157, 241, 240 |
| Magenta | 255, 0, 255 | 214, 116, 211 |
| Yellow | 255, 255, 0 | 249, 252, 162 |
| Light skin-like | 215, 166, 131 | 208, 182, 164 |
| Deep skin-like | 96, 61, 43 | 80, 62, 52 |
| Foliage | 80, 120, 50 | 95, 117, 82 |
| Sky | 85, 155, 210 | 127, 162, 191 |

</details>

## Technical details

- 33³ CUBE, SDR sRGB (encoded), 35,937 entries.
- Mean absolute RGB interpolation error: 0.049 / 255 across 100,000 random RGB samples.
- 95th percentile absolute RGB interpolation error: 0.135 / 255.
- Worst sampled channel error: 0.885 / 255 across 136,097 test colors.
- All grid values within gamut; exact black and white endpoints.

[Mathematical design](../COLOR_MATH.md) · [Validation details](../validation/metrics.json)

Software-rendered comparison; no new Snapseed validation. This is an original global creative color transform, not a proprietary profile or physical film-process emulation.
