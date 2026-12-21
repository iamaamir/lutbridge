# Teal & Orange

A restrained teal-and-orange palette with cooler shadows, warmer highlights and selective movement of cool hues toward teal. Designed for mixed light and complementary colors, with saturation protection near gamut boundaries.

**[Download teal-orange.cube](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/original/mobile/teal-orange/teal-orange.cube)**

For richer teal blues and cleaner neutral highlights, try [Teal & Orange Enhanced](../teal-orange-enhanced/). This original Core LUT is unchanged.

## When to use or avoid

- **Use:** Street scenes, sunsets and architecture with complementary warm and cool colors. Adds teal shadows and warm highlights.
- **Avoid:** Already heavily graded images, skin-critical portraits or scenes needing true blues and neutral grays.

## Curated photo examples

Two subjects selected to demonstrate this LUT. Source on the left, LUT at 100% on the right. Software-rendered in sRGB; no additional grading.

**Tokyo taxi.** Warm street lights and cooler signs.

[![Teal & Orange before and after: Tokyo taxi](../../../examples/teal-orange/example-1.jpg)](../../../examples/teal-orange/example-1.jpg)

Photo: [Basile Morin](https://commons.wikimedia.org/wiki/File:Green_and_yellow_taxi_at_night_in_Yasukuni-dori_Avenue,_Shinjuku,_Tokyo.jpg) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0). Resized and LUT applied; image adaptation under the same license.

**Desert dunes.** Orange sand against blue sky.

[![Teal & Orange before and after: Desert dunes](../../../examples/teal-orange/example-2.jpg)](../../../examples/teal-orange/example-2.jpg)

Photo: [Joseph Argus joseph_argus](https://commons.wikimedia.org/wiki/File:Sloping_Sand_(Unsplash).jpg) · [CC0](https://creativecommons.org/publicdomain/zero/1.0/deed.en). Resized and LUT applied; image adaptation under the same license.

## Photo showcase

| Source | Teal & Orange at 100% |
| :---: | :---: |
| [![Source](../../../lightroom/comparison/showcases/night-street.jpg)](../../../lightroom/comparison/showcases/night-street.jpg) | [![Result](showcase.jpg)](showcase.jpg) |

[View the common orange-building comparison](comparison.jpg) · [All original looks and photo attribution](../)

## Color conversion

![8-bit sRGB input and output swatches](color-conversion.png)

Representative RGB input and output values, directly calculated by trilinear interpolation of the published CUBE and rounded to the nearest 8-bit code. Skin-like values are illustrative.

<details>
<summary>Numerical swatches</summary>

| Sample | Input RGB | Output RGB |
| --- | --- | --- |
| Black | 0, 0, 0 | 0, 0, 0 |
| Deep gray | 32, 32, 32 | 13, 33, 36 |
| Dark gray | 64, 64, 64 | 46, 65, 68 |
| Mid gray | 128, 128, 128 | 143, 133, 124 |
| Light gray | 192, 192, 192 | 220, 198, 183 |
| White | 255, 255, 255 | 255, 255, 255 |
| Red | 255, 0, 0 | 246, 46, 34 |
| Green | 0, 255, 0 | 72, 251, 65 |
| Blue | 0, 0, 255 | 35, 73, 182 |
| Cyan | 0, 255, 255 | 121, 247, 247 |
| Magenta | 255, 0, 255 | 245, 60, 244 |
| Yellow | 255, 255, 0 | 254, 255, 71 |
| Light skin-like | 215, 166, 131 | 233, 169, 124 |
| Deep skin-like | 96, 61, 43 | 82, 66, 52 |
| Foliage | 80, 120, 50 | 86, 123, 60 |
| Sky | 85, 155, 210 | 134, 161, 171 |

</details>

## Technical details

- 33³ CUBE, SDR sRGB (encoded), 35,937 entries.
- Mean absolute RGB interpolation error: 0.075 / 255 across 100,000 random RGB samples.
- 95th percentile absolute RGB interpolation error: 0.245 / 255.
- Worst sampled channel error: 3.190 / 255 across 136,097 test colors.
- All grid values within gamut; exact black and white endpoints.

[Mathematical design](../COLOR_MATH.md) · [Validation details](../validation/metrics.json)

Software-rendered comparison; no new Snapseed validation. This is an original global creative color transform, not a proprietary profile or physical film-process emulation.
