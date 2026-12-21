# Red optical-filter approximation

Emphasizes warm/red colors and suppresses blue, producing dark skies and pronounced separation of clouds and snow.

**[Download optical-red.cube](optical-red.cube)**

| Source | Red filter at 100% |
| :---: | :---: |
| [![Source photograph](../../../lightroom/comparison/showcases/snow-mountain.jpg)](../../../lightroom/comparison/showcases/snow-mountain.jpg) | [![Filtered monochrome](showcase.jpg)](showcase.jpg) |

[View common orange-building comparison](comparison.jpg) · [Compare all three filters and see photo attribution](../)

## Color conversion

Linear-light RGB weights: **0.88, 0.11, 0.01**. The output channels are identical; no contrast curve or additional tint is applied.

[![Color conversion chart for all three filters](../color-conversion.png)](../color-conversion.png)

| Sample | Source RGB | Red grayscale (each RGB channel) |
| --- | --- | ---: |
| Black | 0, 0, 0 | 0 |
| Deep gray | 32, 32, 32 | 32 |
| Dark gray | 64, 64, 64 | 64 |
| Mid gray | 128, 128, 128 | 128 |
| Light gray | 192, 192, 192 | 192 |
| White | 255, 255, 255 | 255 |
| Red | 255, 0, 0 | 241 |
| Green | 0, 255, 0 | 93 |
| Blue | 0, 0, 255 | 25 |
| Cyan | 0, 255, 255 | 97 |
| Magenta | 255, 0, 255 | 242 |
| Yellow | 255, 255, 0 | 254 |
| Light skin-like | 215, 166, 131 | 210 |
| Deep skin-like | 96, 61, 43 | 93 |
| Foliage | 80, 120, 50 | 85 |
| Sky | 85, 155, 210 | 98 |

## Validation

- SDR sRGB, 33³ CUBE, 35,937 rows.
- Mean absolute RGB interpolation error: 0.019 / 255 across 100,000 random inputs.
- 95th percentile error: 0.066 / 255.
- Maximum sampled error: 0.243 / 255 across 136,097 inputs.
- Maximum neutral-ramp error: 0.071 / 255.
- All grid entries in gamut and neutral; exact black and white.

[Mathematical design](../COLOR_MATH.md) · [Full numerical validation](../validation/metrics.json)

Use on a color photo, not one already in monochrome. This approximates broad optical-filter response in RGB, not a measured real lens filter. New Snapseed application validation is pending.
