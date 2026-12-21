# Vintage Fade

Gentler contrast, reduced chroma, lifted black and softer white, with a subtle warm cast. Intentional neutral endpoints at RGB 18 and 247.

**[Download vintage-fade.cube](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/original/mobile/vintage-fade/vintage-fade.cube)**

## When to use or avoid

- **Use:** Nostalgic street scenes, family photos and softly lit travel images. Lifts blacks and softens whites and color.
- **Avoid:** High-contrast architecture, crisp night scenes or flat images that need deep blacks and separation.

## Curated photo examples

Two subjects selected to demonstrate this LUT. Source on the left, LUT at 100% on the right. Software-rendered in sRGB; no additional grading.

**Lisbon tram.** Classic street palette and lifted blacks.

[![Vintage Fade before and after: Lisbon tram](../../../examples/vintage-fade/example-1.jpg)](../../../examples/vintage-fade/example-1.jpg)

Photo: [Bex Walton from London, England](https://commons.wikimedia.org/wiki/File:Yellow_tram_in_Lisbon,_Portugal.jpg) · [CC BY 2.0](https://creativecommons.org/licenses/by/2.0). Resized and LUT applied; image adaptation under the same license.

**Floral portrait.** Faded foliage and soft tonal contrast.

[![Vintage Fade before and after: Floral portrait](../../../examples/vintage-fade/example-2.jpg)](../../../examples/vintage-fade/example-2.jpg)

Photo: [Tiko Giorgadze domenika](https://commons.wikimedia.org/wiki/File:Sunlight_on_floral_face_(Unsplash).jpg) · [CC0](https://creativecommons.org/publicdomain/zero/1.0/deed.en). Resized and LUT applied; image adaptation under the same license.

## Photo showcase

| Source | Vintage Fade at 100% |
| :---: | :---: |
| [![Source](../../../lightroom/comparison/showcases/rampur-station.jpg)](../../../lightroom/comparison/showcases/rampur-station.jpg) | [![Result](showcase.jpg)](showcase.jpg) |

[View the common orange-building comparison](comparison.jpg) · [All original looks and photo attribution](../)

## Color conversion

![8-bit sRGB input and output swatches](color-conversion.png)

Representative RGB input and output values, directly calculated by trilinear interpolation of the published CUBE and rounded to the nearest 8-bit code. Skin-like values are illustrative.

<details>
<summary>Numerical swatches</summary>

| Sample | Input RGB | Output RGB |
| --- | --- | --- |
| Black | 0, 0, 0 | 18, 18, 18 |
| Deep gray | 32, 32, 32 | 50, 52, 46 |
| Dark gray | 64, 64, 64 | 78, 80, 74 |
| Mid gray | 128, 128, 128 | 139, 131, 122 |
| Light gray | 192, 192, 192 | 198, 185, 172 |
| White | 255, 255, 255 | 247, 247, 247 |
| Red | 255, 0, 0 | 225, 91, 76 |
| Green | 0, 255, 0 | 123, 239, 115 |
| Blue | 0, 0, 255 | 38, 80, 205 |
| Cyan | 0, 255, 255 | 130, 240, 240 |
| Magenta | 255, 0, 255 | 228, 102, 226 |
| Yellow | 255, 255, 0 | 244, 246, 130 |
| Light skin-like | 215, 166, 131 | 208, 165, 130 |
| Deep skin-like | 96, 61, 43 | 102, 80, 61 |
| Foliage | 80, 120, 50 | 100, 124, 76 |
| Sky | 85, 155, 210 | 118, 154, 184 |

</details>

## Technical details

- 33³ CUBE, SDR sRGB (encoded), 35,937 entries.
- Mean absolute RGB interpolation error: 0.036 / 255 across 100,000 random RGB samples.
- 95th percentile absolute RGB interpolation error: 0.116 / 255.
- Worst sampled channel error: 1.702 / 255 across 136,097 test colors.
- All grid values within gamut; intentional neutral 18/255 black and 247/255 white endpoints.

[Mathematical design](../COLOR_MATH.md) · [Validation details](../validation/metrics.json)

Software-rendered comparison; no new Snapseed validation. This is an original global creative color transform, not a proprietary profile or physical film-process emulation.
