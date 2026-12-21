# Documentary

Restrained colors, modest midtone lift and subtle contrast for everyday and travel photography.

**[Download documentary.cube](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/original/mobile/documentary/documentary.cube)**

## When to use or avoid

- **Use:** Everyday street, travel and documentary photos that need restrained color and modest contrast.
- **Avoid:** Exact color reproduction or a deliberately dramatic grade; its subtle change may be insufficient for the latter.

## Curated photo examples

Two subjects selected to demonstrate this LUT. Source on the left, LUT at 100% on the right. Software-rendered in sRGB; no additional grading.

**Outdoor worker.** Natural color and tonal separation in a real scene.

[![Documentary before and after: Outdoor worker](../../../examples/documentary/example-1.jpg)](../../../examples/documentary/example-1.jpg)

Photo: [Shixart1985](https://commons.wikimedia.org/wiki/File:Man_carrying_bucket_while_walking_in_outdoor_space.jpg) · [CC BY 2.0](https://creativecommons.org/licenses/by/2.0). Resized and LUT applied; image adaptation under the same license.

**São Paulo market.** Mixed saturated colors and everyday detail.

[![Documentary before and after: São Paulo market](../../../examples/documentary/example-2.jpg)](../../../examples/documentary/example-2.jpg)

Photo: [Wilfredo Rodríguez (Wilfredor)](https://commons.wikimedia.org/wiki/File:Municipal_Market_of_S%C3%A3o_Paulo_city.jpg) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0). Resized and LUT applied; image adaptation under the same license.

## Photo showcase

| Source | Documentary at 100% |
| :---: | :---: |
| [![Source](../../../lightroom/comparison/showcases/temple.jpg)](../../../lightroom/comparison/showcases/temple.jpg) | [![Result](showcase.jpg)](showcase.jpg) |

[View the same orange-building photograph](comparison.jpg) · [All four looks and photo attribution](../)

## Color conversion

![8-bit sRGB input and output swatches](color-conversion.png)

Representative RGB input and output values, directly calculated by trilinear interpolation of the published CUBE and rounded to the nearest 8-bit code. Skin-like values are illustrative.

<details>
<summary>Numerical swatches</summary>

| Sample | Input RGB | Output RGB |
| --- | --- | --- |
| Black | 0, 0, 0 | 0, 0, 0 |
| Deep gray | 32, 32, 32 | 31, 31, 31 |
| Dark gray | 64, 64, 64 | 64, 64, 64 |
| Mid gray | 128, 128, 128 | 133, 133, 133 |
| Light gray | 192, 192, 192 | 199, 199, 199 |
| White | 255, 255, 255 | 255, 255, 255 |
| Red | 255, 0, 0 | 248, 39, 28 |
| Green | 0, 255, 0 | 58, 253, 52 |
| Blue | 0, 0, 255 | 14, 37, 237 |
| Cyan | 0, 255, 255 | 62, 253, 253 |
| Magenta | 255, 0, 255 | 249, 46, 249 |
| Yellow | 255, 255, 0 | 254, 255, 61 |
| Light skin-like | 215, 166, 131 | 217, 172, 139 |
| Deep skin-like | 96, 61, 43 | 95, 62, 45 |
| Foliage | 80, 120, 50 | 85, 122, 58 |
| Sky | 85, 155, 210 | 95, 160, 211 |

</details>

## Technical details

- 33³ CUBE, SDR sRGB (encoded), 35,937 entries.
- Mean absolute RGB interpolation error: 0.031 / 255 across 100,000 random RGB samples.
- 95th percentile absolute RGB interpolation error: 0.102 / 255.
- Worst sampled channel error: 1.275 / 255 across 136,097 test colors.
- All grid values within gamut; exact black and white endpoints.

[Mathematical design](../COLOR_MATH.md) · [Validation details](../validation/metrics.json)

Software-rendered comparison; no new Snapseed validation. This is an original global creative color transform, not a camera profile, spatial image enhancement, or copy of an existing commercial profile.
