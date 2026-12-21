# Green optical-filter approximation

Emphasizes green tones, such as vegetation, and reduces the relative brightness of red and blue subjects.

**[Download optical-green.cube](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/original/optical-filters/green/optical-green.cube)**

## When to use or avoid

- **Use:** Monochrome foliage, gardens and landscapes. Makes green subjects brighter relative to red and blue.
- **Avoid:** Red flowers or blue subjects that must remain prominent; their gray tones can become too dark.

| Source | Green filter at 100% |
| :---: | :---: |
| [![Source photograph](../../../lightroom/comparison/reference.jpg)](../../../lightroom/comparison/reference.jpg) | [![Filtered monochrome](showcase.jpg)](showcase.jpg) |

[View common orange-building comparison](comparison.jpg) · [Compare all three filters and see photo attribution](../)

## Curated photo examples

Two subjects selected to demonstrate this LUT. Source on the left, LUT at 100% on the right. Software-rendered in sRGB; no additional grading.

**Red hibiscus.** Green leaves against red petals.

[![Green optical filter before and after: Red hibiscus](../../../examples/optical-green/example-1.jpg)](../../../examples/optical-green/example-1.jpg)

Photo: [Bernhard.rulla](https://commons.wikimedia.org/wiki/File:Red_flower_in_front_of_green_leaves.jpg) · [CC0](https://creativecommons.org/publicdomain/zero/1.0/deed.en). Resized and LUT applied; image adaptation under the same license.

**Alpine lake.** Foliage and grass separation from water.

[![Green optical filter before and after: Alpine lake](../../../examples/optical-green/example-2.jpg)](../../../examples/optical-green/example-2.jpg)

Photo: [Vyacheslav Argenberg](https://commons.wikimedia.org/wiki/File:Mountain_lake,_Mylgval_mountain_cirque,_Western_Caucasus.jpg) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0). Resized and LUT applied; image adaptation under the same license.

## Color conversion

Linear-light RGB weights: **0.10, 0.85, 0.05**. The output channels are identical; no contrast curve or additional tint is applied.

[![Color conversion chart for all three filters](../color-conversion.png)](../color-conversion.png)

| Sample | Source RGB | Green grayscale (each RGB channel) |
| --- | --- | ---: |
| Black | 0, 0, 0 | 0 |
| Deep gray | 32, 32, 32 | 32 |
| Dark gray | 64, 64, 64 | 64 |
| Mid gray | 128, 128, 128 | 128 |
| Light gray | 192, 192, 192 | 192 |
| White | 255, 255, 255 | 255 |
| Red | 255, 0, 0 | 89 |
| Green | 0, 255, 0 | 237 |
| Blue | 0, 0, 255 | 63 |
| Cyan | 0, 255, 255 | 243 |
| Magenta | 255, 0, 255 | 108 |
| Yellow | 255, 255, 0 | 249 |
| Light skin-like | 215, 166, 131 | 170 |
| Deep skin-like | 96, 61, 43 | 65 |
| Foliage | 80, 120, 50 | 114 |
| Sky | 85, 155, 210 | 153 |

## Validation

- SDR sRGB, 33³ CUBE, 35,937 rows.
- Mean absolute RGB interpolation error: 0.021 / 255 across 100,000 random inputs.
- 95th percentile error: 0.067 / 255.
- Maximum sampled error: 0.194 / 255 across 136,097 inputs.
- Maximum neutral-ramp error: 0.088 / 255.
- All grid entries in gamut and neutral; exact black and white.

[Mathematical design](../COLOR_MATH.md) · [Full numerical validation](../validation/metrics.json)

Use on a color photo, not one already in monochrome. This approximates broad optical-filter response in RGB, not a measured real lens filter. New Snapseed application validation is pending.
