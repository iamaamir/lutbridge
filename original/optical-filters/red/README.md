# Red optical-filter approximation

Emphasizes warm/red colors and suppresses blue, producing dark skies and pronounced separation of clouds and snow.

**[Download optical-red.cube](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/original/optical-filters/red/optical-red.cube)**

## When to use or avoid

- **Use:** Monochrome landscapes with blue skies, clouds or red flowers against green foliage. Lightens red relative to blue and green.
- **Avoid:** Scenes dominated by blue subjects that should remain bright, or portraits where natural tonal separation is important.

| Source | Red filter at 100% |
| :---: | :---: |
| [![Source photograph](../../../lightroom/comparison/showcases/snow-mountain.jpg)](../../../lightroom/comparison/showcases/snow-mountain.jpg) | [![Filtered monochrome](showcase.jpg)](showcase.jpg) |

[View common orange-building comparison](comparison.jpg) · [Compare all three filters and see photo attribution](../)

## Curated photo examples

Two subjects selected to demonstrate this LUT. Source on the left, LUT at 100% on the right. Software-rendered in sRGB; no additional grading.

**Himalayan snow and lake.** Blue sky darkening and bright snow.

[![Red optical filter before and after: Himalayan snow and lake](../../../examples/optical-red/example-1.jpg)](../../../examples/optical-red/example-1.jpg)

Photo: [Vyacheslav Argenberg](https://commons.wikimedia.org/wiki/File:Mountains_in_snow,_Mountain_lake,_Chola_Valley,_Nepal,_Himalayas.jpg) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0). Resized and LUT applied; image adaptation under the same license.

**Red hibiscus.** Red petals lightened relative to green leaves.

[![Red optical filter before and after: Red hibiscus](../../../examples/optical-red/example-2.jpg)](../../../examples/optical-red/example-2.jpg)

Photo: [Bernhard.rulla](https://commons.wikimedia.org/wiki/File:Red_flower_in_front_of_green_leaves.jpg) · [CC0](https://creativecommons.org/publicdomain/zero/1.0/deed.en). Resized and LUT applied; image adaptation under the same license.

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
