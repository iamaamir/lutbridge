# Silver Gelatin

Neutral black-and-white conversion from linear-light luminance with stronger tonal separation. No grain or physical film simulation.

**[Download silver-gelatin.cube](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/original/mobile/silver-gelatin/silver-gelatin.cube)**

## When to use or avoid

- **Use:** Black-and-white street, mountains and architecture where light, texture and form matter more than color.
- **Avoid:** Photos whose story depends on color differences, or dark photos with little shadow detail.

## Curated photo examples

Two subjects selected to demonstrate this LUT. Source on the left, LUT at 100% on the right. Software-rendered in sRGB; no additional grading.

**Industrial interior.** Texture, blacks and bright openings.

[![Silver Gelatin before and after: Industrial interior](../../../examples/silver-gelatin/example-1.jpg)](../../../examples/silver-gelatin/example-1.jpg)

Photo: [Joshua Cooke](https://commons.wikimedia.org/wiki/File:Abandoned_industrial_hall_interior,_St._Louis,_Missouri.jpg) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0). Resized and LUT applied; image adaptation under the same license.

**Caucasus glacier.** Snow, rock and strong tonal structure.

[![Silver Gelatin before and after: Caucasus glacier](../../../examples/silver-gelatin/example-2.jpg)](../../../examples/silver-gelatin/example-2.jpg)

Photo: [Vyacheslav Argenberg](https://commons.wikimedia.org/wiki/File:Dombay,_Dzhuguturlyuchat_massif_and_glacier,_Caucasus_Mountains,_Karachay-Cherkessia.jpg) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0). Resized and LUT applied; image adaptation under the same license.

## Photo showcase

| Source | Silver Gelatin at 100% |
| :---: | :---: |
| [![Source](../../../lightroom/comparison/showcases/snow-mountain.jpg)](../../../lightroom/comparison/showcases/snow-mountain.jpg) | [![Result](showcase.jpg)](showcase.jpg) |

[View the same orange-building photograph](comparison.jpg) · [All four looks and photo attribution](../)

## Color conversion

![8-bit sRGB input and output swatches](color-conversion.png)

Representative RGB input and output values, directly calculated by trilinear interpolation of the published CUBE and rounded to the nearest 8-bit code. Skin-like values are illustrative.

<details>
<summary>Numerical swatches</summary>

| Sample | Input RGB | Output RGB |
| --- | --- | --- |
| Black | 0, 0, 0 | 0, 0, 0 |
| Deep gray | 32, 32, 32 | 23, 23, 23 |
| Dark gray | 64, 64, 64 | 58, 58, 58 |
| Mid gray | 128, 128, 128 | 137, 137, 137 |
| Light gray | 192, 192, 192 | 208, 208, 208 |
| White | 255, 255, 255 | 255, 255, 255 |
| Red | 255, 0, 0 | 136, 136, 136 |
| Green | 0, 255, 0 | 233, 233, 233 |
| Blue | 0, 0, 255 | 73, 73, 73 |
| Cyan | 0, 255, 255 | 240, 240, 240 |
| Magenta | 255, 0, 255 | 158, 158, 158 |
| Yellow | 255, 255, 0 | 251, 251, 251 |
| Light skin-like | 215, 166, 131 | 192, 192, 192 |
| Deep skin-like | 96, 61, 43 | 65, 65, 65 |
| Foliage | 80, 120, 50 | 114, 114, 114 |
| Sky | 85, 155, 210 | 162, 162, 162 |

</details>

## Technical details

- 33³ CUBE, SDR sRGB (encoded), 35,937 entries.
- Mean absolute RGB interpolation error: 0.027 / 255 across 100,000 random RGB samples.
- 95th percentile absolute RGB interpolation error: 0.077 / 255.
- Worst sampled channel error: 0.310 / 255 across 136,097 test colors.
- All grid values within gamut; exact black and white endpoints.

[Mathematical design](../COLOR_MATH.md) · [Validation details](../validation/metrics.json)

Software-rendered comparison; no new Snapseed validation. This is an original global creative color transform, not a camera profile, spatial image enhancement, or copy of an existing commercial profile.
