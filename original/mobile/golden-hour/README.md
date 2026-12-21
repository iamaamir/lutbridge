# Golden Hour

Warm golden midtones and highlights with a gentle lift. Keeps the black and white endpoints neutral; no simulated lighting or local exposure changes.

**[Download golden-hour.cube](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/original/mobile/golden-hour/golden-hour.cube)**

## When to use or avoid

- **Use:** Warm outdoor portraits, sunlit landscapes and late-afternoon streets. Adds golden warmth and lifts midtones.
- **Avoid:** Already orange sunsets, warm indoor lighting or neutral product photos; additional warmth may be excessive.

## Curated photo examples

Two subjects selected to demonstrate this LUT. Source on the left, LUT at 100% on the right. Software-rendered in sRGB; no additional grading.

**Desert dunes.** Warm sunlit sand and deep shadows.

[![Golden Hour before and after: Desert dunes](../../../examples/golden-hour/example-1.jpg)](../../../examples/golden-hour/example-1.jpg)

Photo: [Joseph Argus joseph_argus](https://commons.wikimedia.org/wiki/File:Sloping_Sand_(Unsplash).jpg) · [CC0](https://creativecommons.org/publicdomain/zero/1.0/deed.en). Resized and LUT applied; image adaptation under the same license.

**Garden portrait.** Golden warmth across skin and neutral clothing.

[![Golden Hour before and after: Garden portrait](../../../examples/golden-hour/example-2.jpg)](../../../examples/golden-hour/example-2.jpg)

Photo: [Shixart1985](https://commons.wikimedia.org/wiki/File:Smiling_woman_with_curly_hair_relaxing_in_a_garden.jpg) · [CC BY 2.0](https://creativecommons.org/licenses/by/2.0). Resized and LUT applied; image adaptation under the same license.

## Photo showcase

| Source | Golden Hour at 100% |
| :---: | :---: |
| [![Source](../../../lightroom/comparison/showcases/beach.jpg)](../../../lightroom/comparison/showcases/beach.jpg) | [![Result](showcase.jpg)](showcase.jpg) |

[View the common orange-building comparison](comparison.jpg) · [All original looks and photo attribution](../)

## Color conversion

![8-bit sRGB input and output swatches](color-conversion.png)

Representative RGB input and output values, directly calculated by trilinear interpolation of the published CUBE and rounded to the nearest 8-bit code. Skin-like values are illustrative.

<details>
<summary>Numerical swatches</summary>

| Sample | Input RGB | Output RGB |
| --- | --- | --- |
| Black | 0, 0, 0 | 0, 0, 0 |
| Deep gray | 32, 32, 32 | 36, 33, 31 |
| Dark gray | 64, 64, 64 | 77, 65, 52 |
| Mid gray | 128, 128, 128 | 149, 130, 110 |
| Light gray | 192, 192, 192 | 214, 193, 173 |
| White | 255, 255, 255 | 255, 255, 255 |
| Red | 255, 0, 0 | 251, 28, 19 |
| Green | 0, 255, 0 | 43, 254, 38 |
| Blue | 0, 0, 255 | 14, 30, 242 |
| Cyan | 0, 255, 255 | 46, 254, 254 |
| Magenta | 255, 0, 255 | 252, 33, 251 |
| Yellow | 255, 255, 0 | 254, 255, 45 |
| Light skin-like | 215, 166, 131 | 230, 166, 112 |
| Deep skin-like | 96, 61, 43 | 108, 60, 23 |
| Foliage | 80, 120, 50 | 97, 122, 37 |
| Sky | 85, 155, 210 | 106, 159, 201 |

</details>

## Technical details

- 33³ CUBE, SDR sRGB (encoded), 35,937 entries.
- Mean absolute RGB interpolation error: 0.064 / 255 across 100,000 random RGB samples.
- 95th percentile absolute RGB interpolation error: 0.224 / 255.
- Worst sampled channel error: 3.629 / 255 across 136,097 test colors.
- All grid values within gamut; exact black and white endpoints.

[Mathematical design](../COLOR_MATH.md) · [Validation details](../validation/metrics.json)

Software-rendered comparison; no new Snapseed validation. This is an original global creative color transform, not a proprietary profile or physical film-process emulation.
