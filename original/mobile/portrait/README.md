# Portrait

Softened contrast, gently lifted midtones and selective protection for warm skin-like hues. No skin smoothing or face detection.

**[Download portrait.cube](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/original/mobile/portrait/portrait.cube)**

## When to use or avoid

- **Use:** People in soft daylight or indoor light. Gently lifts darker tones and protects skin-like hues.
- **Avoid:** Punchy action shots or scenes that need deep blacks and vibrant backgrounds; softened contrast may reduce impact.

## Curated photo examples

Two subjects selected to demonstrate this LUT. Source on the left, LUT at 100% on the right. Software-rendered in sRGB; no additional grading.

**Garden portrait.** Skin in soft natural light.

[![Portrait before and after: Garden portrait](../../../examples/portrait/example-1.jpg)](../../../examples/portrait/example-1.jpg)

Photo: [Shixart1985](https://commons.wikimedia.org/wiki/File:Smiling_woman_with_curly_hair_relaxing_in_a_garden.jpg) · [CC BY 2.0](https://creativecommons.org/licenses/by/2.0). Resized and LUT applied; image adaptation under the same license.

**Natural-light portrait.** Skin, highlights and color restraint.

[![Portrait before and after: Natural-light portrait](../../../examples/portrait/example-2.jpg)](../../../examples/portrait/example-2.jpg)

Photo: [Lies Thru a Lens](https://commons.wikimedia.org/wiki/File:Natural_Light_Portrait_of_Rosie_(20710648621).jpg) · [CC BY 2.0](https://creativecommons.org/licenses/by/2.0). Resized and LUT applied; image adaptation under the same license.

## Photo showcase

| Source | Portrait at 100% |
| :---: | :---: |
| [![Source](../../../lightroom/comparison/showcases/portrait.jpg)](../../../lightroom/comparison/showcases/portrait.jpg) | [![Result](showcase.jpg)](showcase.jpg) |

[View the same orange-building photograph](comparison.jpg) · [All four looks and photo attribution](../)

## Color conversion

![8-bit sRGB input and output swatches](color-conversion.png)

Representative RGB input and output values, directly calculated by trilinear interpolation of the published CUBE and rounded to the nearest 8-bit code. Skin-like values are illustrative.

<details>
<summary>Numerical swatches</summary>

| Sample | Input RGB | Output RGB |
| --- | --- | --- |
| Black | 0, 0, 0 | 0, 0, 0 |
| Deep gray | 32, 32, 32 | 40, 40, 40 |
| Dark gray | 64, 64, 64 | 72, 72, 72 |
| Mid gray | 128, 128, 128 | 131, 131, 131 |
| Light gray | 192, 192, 192 | 190, 190, 190 |
| White | 255, 255, 255 | 255, 255, 255 |
| Red | 255, 0, 0 | 251, 28, 19 |
| Green | 0, 255, 0 | 73, 251, 66 |
| Blue | 0, 0, 255 | 14, 44, 230 |
| Cyan | 0, 255, 255 | 78, 252, 252 |
| Magenta | 255, 0, 255 | 246, 58, 245 |
| Yellow | 255, 255, 0 | 254, 254, 75 |
| Light skin-like | 215, 166, 131 | 215, 167, 133 |
| Deep skin-like | 96, 61, 43 | 106, 71, 53 |
| Foliage | 80, 120, 50 | 88, 124, 63 |
| Sky | 85, 155, 210 | 95, 156, 204 |

</details>

## Technical details

- 33³ CUBE, SDR sRGB (encoded), 35,937 entries.
- Mean absolute RGB interpolation error: 0.027 / 255 across 100,000 random RGB samples.
- 95th percentile absolute RGB interpolation error: 0.094 / 255.
- Worst sampled channel error: 0.713 / 255 across 136,097 test colors.
- All grid values within gamut; exact black and white endpoints.

[Mathematical design](../COLOR_MATH.md) · [Validation details](../validation/metrics.json)

Software-rendered comparison; no new Snapseed validation. This is an original global creative color transform, not a camera profile, spatial image enhancement, or copy of an existing commercial profile.
