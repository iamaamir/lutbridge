# Cross Process

An expressive color split with cool/magenta shadows and yellow-green highlights. A creative interpretation, not the response of a particular film or processing chemistry.

**[Download cross-process.cube](cross-process.cube)**

## Photo showcase

| Source | Cross Process at 100% |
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
| Deep gray | 32, 32, 32 | 32, 25, 38 |
| Dark gray | 64, 64, 64 | 63, 56, 70 |
| Mid gray | 128, 128, 128 | 132, 137, 121 |
| Light gray | 192, 192, 192 | 199, 209, 178 |
| White | 255, 255, 255 | 255, 255, 255 |
| Red | 255, 0, 0 | 240, 59, 45 |
| Green | 0, 255, 0 | 85, 250, 78 |
| Blue | 0, 0, 255 | 16, 50, 224 |
| Cyan | 0, 255, 255 | 91, 251, 250 |
| Magenta | 255, 0, 255 | 243, 68, 241 |
| Yellow | 255, 255, 0 | 253, 254, 90 |
| Light skin-like | 215, 166, 131 | 215, 180, 120 |
| Deep skin-like | 96, 61, 43 | 92, 57, 56 |
| Foliage | 80, 120, 50 | 87, 121, 62 |
| Sky | 85, 155, 210 | 100, 165, 198 |

</details>

## Technical details

- 33³ CUBE, SDR sRGB (encoded), 35,937 entries.
- Mean absolute RGB interpolation error: 0.054 / 255 across 100,000 random RGB samples.
- 95th percentile absolute RGB interpolation error: 0.165 / 255.
- Worst sampled channel error: 1.200 / 255 across 136,097 test colors.
- All grid values within gamut; exact black and white endpoints.

[Mathematical design](../COLOR_MATH.md) · [Validation details](../validation/metrics.json)

Software-rendered comparison; no new Snapseed validation. This is an original global creative color transform, not a proprietary profile or physical film-process emulation.
