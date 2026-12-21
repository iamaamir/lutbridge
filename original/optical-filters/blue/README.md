# Blue optical-filter approximation

Emphasizes blue hues and darkens warm-colored subjects; useful for expressive, gritty tonal separation and lighter skies.

**[Download optical-blue.cube](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/original/optical-filters/blue/optical-blue.cube)**

## When to use or avoid

- **Use:** Expressive monochrome portraits, blue skies and water. Brightens blues and darkens warm colors.
- **Avoid:** Flattering skin or dramatic dark skies; red skin tones become darker and sky contrast can be reduced.

| Source | Blue filter at 100% |
| :---: | :---: |
| [![Source photograph](../../../lightroom/comparison/showcases/portrait.jpg)](../../../lightroom/comparison/showcases/portrait.jpg) | [![Filtered monochrome](showcase.jpg)](showcase.jpg) |

[View common orange-building comparison](comparison.jpg) · [Compare all three filters and see photo attribution](../)

## Curated photo examples

Two subjects selected to demonstrate this LUT. Source on the left, LUT at 100% on the right. Software-rendered in sRGB; no additional grading.

**Natural-light portrait.** Skin and blue-channel tonal response.

[![Blue optical filter before and after: Natural-light portrait](../../../examples/optical-blue/example-1.jpg)](../../../examples/optical-blue/example-1.jpg)

Photo: [Lies Thru a Lens](https://commons.wikimedia.org/wiki/File:Natural_Light_Portrait_of_Rosie_(20710648621).jpg) · [CC BY 2.0](https://creativecommons.org/licenses/by/2.0). Resized and LUT applied; image adaptation under the same license.

**Andaman shore.** Blue sky and water relative to warm sand.

[![Blue optical filter before and after: Andaman shore](../../../examples/optical-blue/example-2.jpg)](../../../examples/optical-blue/example-2.jpg)

Photo: [Vyacheslav Argenberg](https://commons.wikimedia.org/wiki/File:Havelock_Island,_Mangrove_tree_on_the_beach,_Andaman_Islands.jpg) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0). Resized and LUT applied; image adaptation under the same license.

## Color conversion

Linear-light RGB weights: **0.03, 0.17, 0.80**. The output channels are identical; no contrast curve or additional tint is applied.

[![Color conversion chart for all three filters](../color-conversion.png)](../color-conversion.png)

| Sample | Source RGB | Blue grayscale (each RGB channel) |
| --- | --- | ---: |
| Black | 0, 0, 0 | 0 |
| Deep gray | 32, 32, 32 | 32 |
| Dark gray | 64, 64, 64 | 64 |
| Mid gray | 128, 128, 128 | 128 |
| Light gray | 192, 192, 192 | 192 |
| White | 255, 255, 255 | 255 |
| Red | 255, 0, 0 | 48 |
| Green | 0, 255, 0 | 115 |
| Blue | 0, 0, 255 | 231 |
| Cyan | 0, 255, 255 | 252 |
| Magenta | 255, 0, 255 | 235 |
| Yellow | 255, 255, 0 | 124 |
| Light skin-like | 215, 166, 131 | 141 |
| Deep skin-like | 96, 61, 43 | 49 |
| Foliage | 80, 120, 50 | 69 |
| Sky | 85, 155, 210 | 199 |

## Validation

- SDR sRGB, 33³ CUBE, 35,937 rows.
- Mean absolute RGB interpolation error: 0.022 / 255 across 100,000 random inputs.
- 95th percentile error: 0.064 / 255.
- Maximum sampled error: 0.193 / 255 across 136,097 inputs.
- Maximum neutral-ramp error: 0.110 / 255.
- All grid entries in gamut and neutral; exact black and white.

[Mathematical design](../COLOR_MATH.md) · [Full numerical validation](../validation/metrics.json)

Use on a color photo, not one already in monochrome. This approximates broad optical-filter response in RGB, not a measured real lens filter. New Snapseed application validation is pending.
