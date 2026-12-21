# Silver Gelatin

Neutral black-and-white conversion from linear-light luminance with stronger tonal separation. No grain or physical film simulation.

**[Download silver-gelatin.cube](silver-gelatin.cube)**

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
