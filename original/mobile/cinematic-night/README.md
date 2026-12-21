# Cinematic Night

Cool, blue-green shadows and gently warm highlights with protection for saturated lights. Neutral grays can intentionally acquire color.

**[Download cinematic-night.cube](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/original/mobile/cinematic-night/cinematic-night.cube)**

For a more atmospheric, steel-blue and amber night grade, try [Cinematic Night Enhanced](../cinematic-night-enhanced/). This original Core LUT is unchanged.

## When to use or avoid

- **Use:** Night streets, lit buildings and blue-hour scenes. Separates cool shadows from warm artificial lights.
- **Avoid:** Daylight scenes or neutral portraits that need accurate whites; shadows can acquire a blue-green cast.

## Curated photo examples

Two subjects selected to demonstrate this LUT. Source on the left, LUT at 100% on the right. Software-rendered in sRGB; no additional grading.

**Tokyo neon.** Blue-hour shadows and bright signs.

[![Cinematic Night before and after: Tokyo neon](../../../examples/cinematic-night/example-1.jpg)](../../../examples/cinematic-night/example-1.jpg)

Photo: [Basile Morin](https://commons.wikimedia.org/wiki/File:Buildings_with_colorful_neon_street_signs_at_blue_hour,_Shinjuku,_Tokyo.jpg) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0). Resized and LUT applied; image adaptation under the same license.

**Quebec at dusk.** Warm windows against darker twilight.

[![Cinematic Night before and after: Quebec at dusk](../../../examples/cinematic-night/example-2.jpg)](../../../examples/cinematic-night/example-2.jpg)

Photo: [Wilfredo Rodríguez (Wilfredor)](https://commons.wikimedia.org/wiki/File:Chateau_Frontenac_at_dusk_in_Quebec_City.jpg) · [CC0](https://creativecommons.org/publicdomain/zero/1.0/deed.en). Resized and LUT applied; image adaptation under the same license.

## Photo showcase

| Source | Cinematic Night at 100% |
| :---: | :---: |
| [![Source](../../../lightroom/comparison/showcases/night-street.jpg)](../../../lightroom/comparison/showcases/night-street.jpg) | [![Result](showcase.jpg)](showcase.jpg) |

[View the same orange-building photograph](comparison.jpg) · [All four looks and photo attribution](../)

## Color conversion

![8-bit sRGB input and output swatches](color-conversion.png)

Representative RGB input and output values, directly calculated by trilinear interpolation of the published CUBE and rounded to the nearest 8-bit code. Skin-like values are illustrative.

<details>
<summary>Numerical swatches</summary>

| Sample | Input RGB | Output RGB |
| --- | --- | --- |
| Black | 0, 0, 0 | 0, 0, 0 |
| Deep gray | 32, 32, 32 | 19, 33, 42 |
| Dark gray | 64, 64, 64 | 54, 67, 76 |
| Mid gray | 128, 128, 128 | 141, 136, 132 |
| Light gray | 192, 192, 192 | 212, 201, 191 |
| White | 255, 255, 255 | 255, 255, 255 |
| Red | 255, 0, 0 | 243, 52, 39 |
| Green | 0, 255, 0 | 76, 251, 70 |
| Blue | 0, 0, 255 | 15, 46, 229 |
| Cyan | 0, 255, 255 | 49, 254, 254 |
| Magenta | 255, 0, 255 | 245, 61, 244 |
| Yellow | 255, 255, 0 | 254, 255, 70 |
| Light skin-like | 215, 166, 131 | 230, 171, 128 |
| Deep skin-like | 96, 61, 43 | 90, 66, 57 |
| Foliage | 80, 120, 50 | 86, 126, 59 |
| Sky | 85, 155, 210 | 102, 163, 213 |

</details>

## Technical details

- 33³ CUBE, SDR sRGB (encoded), 35,937 entries.
- Mean absolute RGB interpolation error: 0.063 / 255 across 100,000 random RGB samples.
- 95th percentile absolute RGB interpolation error: 0.198 / 255.
- Worst sampled channel error: 4.521 / 255 across 136,097 test colors.
- All grid values within gamut; exact black and white endpoints.

[Mathematical design](../COLOR_MATH.md) · [Validation details](../validation/metrics.json)

Software-rendered comparison; no new Snapseed validation. This is an original global creative color transform, not a camera profile, spatial image enhancement, or copy of an existing commercial profile.
