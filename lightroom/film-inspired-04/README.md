# Film 04

A measured, independently generated color transformation inspired by Lightroom's Film-Inspired 04 look. It produces cool shadows, golden midtones and a softly compressed tonal response.

**[Download Film_04.cube](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/lightroom/film-inspired-04/Film_04.cube)**

## When to use or avoid

- **Use:** Coastal scenes, forests and soft daylight. Adds golden midtones, cool shadows and a muted film-like palette.
- **Avoid:** Product photos or scenes that depend on pure whites and vivid blues; the warm cast and muted color can change their appearance.

## Curated photo examples

Two subjects selected to demonstrate this LUT. Source on the left, LUT at 100% on the right. Software-rendered in sRGB; no additional grading.

**Andaman shore.** Muted sand, water and shaded foliage.

[![Film 04 before and after: Andaman shore](../../examples/film-04/example-1.jpg)](../../examples/film-04/example-1.jpg)

Photo: [Vyacheslav Argenberg](https://commons.wikimedia.org/wiki/File:Havelock_Island,_Mangrove_tree_on_the_beach,_Andaman_Islands.jpg) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0). Resized and LUT applied; image adaptation under the same license.

**Forest sunlight.** Warm midtones and cooler shade.

[![Film 04 before and after: Forest sunlight](../../examples/film-04/example-2.jpg)](../../examples/film-04/example-2.jpg)

Photo: [CLAUDIA DEA](https://commons.wikimedia.org/wiki/File:Sunbeams_through_the_forest.jpg) · [CC BY 2.0](https://creativecommons.org/licenses/by/2.0). Resized and LUT applied; image adaptation under the same license.

## Photo showcase

Beach — soft, muted coastal colors.

| Source | Film 04 at 100% |
| :---: | :---: |
| [![Source photograph](../comparison/showcases/beach.jpg)](../comparison/showcases/beach.jpg) | [![Film 04 applied](../comparison/showcases/Film_04.jpg)](../comparison/showcases/Film_04.jpg) |

[View the common orange-building comparison for this LUT](../comparison/Film_04.jpg) · [Compare all 12 looks and see photo attribution](../comparison/)

This is a software-rendered preview, not a Snapseed export.

## Color chart comparison

| Reference chart | Snapseed chart |
| :---: | :---: |
| ![Reference chart](reference-chart.png) | ![Snapseed rendered chart](snapseed-chart.png) |

The previews are resized to 760 × 760 pixels. All metrics below use the original full-resolution chart exports (3040 × 3040 pixels).

## Color conversion

![Input and output color swatches calculated from the LUT](color-conversion.png)

Representative 8-bit sRGB input and output values at 100% strength, calculated from the published CUBE using trilinear interpolation and rounded to the nearest integer. Skin-like, foliage and sky samples are illustrative RGB values, not measured real-world subjects. These are numerical predictions, not new application validation.

<details>
<summary>RGB values and channel changes</summary>

| Sample | Input RGB | Output RGB | ΔR, ΔG, ΔB |
| --- | --- | --- | --- |
| Black | 0, 0, 0 | 10, 24, 28 | +10, +24, +28 |
| Deep grey | 32, 32, 32 | 26, 43, 46 | -6, +11, +14 |
| Dark grey | 64, 64, 64 | 64, 76, 72 | +0, +12, +8 |
| Mid grey | 128, 128, 128 | 160, 155, 129 | +32, +27, +1 |
| Light grey | 192, 192, 192 | 205, 201, 183 | +13, +9, -9 |
| White | 255, 255, 255 | 255, 255, 255 | +0, +0, +0 |
| Red | 255, 0, 0 | 255, 80, 33 | +0, +80, +33 |
| Green | 0, 255, 0 | 130, 250, 84 | +130, -5, +84 |
| Blue | 0, 0, 255 | 109, 10, 245 | +109, +10, -10 |
| Cyan | 0, 255, 255 | 118, 255, 253 | +118, +0, -2 |
| Magenta | 255, 0, 255 | 255, 90, 245 | +0, +90, -10 |
| Yellow | 255, 255, 0 | 255, 251, 100 | +0, -4, +100 |
| Light skin-like | 215, 166, 131 | 220, 185, 133 | +5, +19, +2 |
| Deep skin-like | 96, 61, 43 | 108, 73, 55 | +12, +12, +12 |
| Foliage | 80, 120, 50 | 92, 149, 54 | +12, +29, +4 |
| Sky | 85, 155, 210 | 142, 175, 196 | +57, +20, -14 |

</details>

## Technical specifications

| Property | Value |
| --- | --- |
| Format | 3D CUBE |
| Grid | 33 × 33 × 33 |
| RGB samples | 35,937 |
| Input / output | SDR sRGB |
| Reference amount | 100% |
| Tested Lightroom version | Android 12.1.02 |
| Tested Snapseed version | Android 4.2.6.1046503647 |

## Validation

| Metric | Result |
| --- | ---: |
| Mean RGB reconstruction error vs. TIFF (fit) | 0.0242 / 255 |
| Mean RGB error, reference vs. Snapseed chart | 0.4615 / 255 |
| Mean CIEDE2000 color difference, chart | 0.2191 |
| Chart colors within ΔE₀₀ 1 | 97.87% |
| Chart colors within ΔE₀₀ 2 | 99.94% |
| Mean CIEDE2000 difference, one test photograph | 2.51 |

The chart test verifies the sampled mapping and its application in Snapseed, not performance on independently sampled colors. Snapseed exports have no embedded ICC profile and were treated as sRGB. The reference JPEG records Film-Inspired 04 at amount 100; the photographic reference lacks independent profile metadata. Results may vary with image processing, interpolation, compression and color management.

## Use in Snapseed

Import `Film_04.cube` through the LUT import feature. Apply at 100% for the tested reference strength, or reduce the strength to suit the photograph.

## Limitations and attribution

This is an independent approximation of rendered colors, not Adobe's original RAW profile or an implementation of Lightroom's complete processing pipeline. No original Adobe profile files or code are included. The project is not affiliated with or endorsed by Adobe or Google. Redistribution rights for the referenced color rendering have not been independently confirmed.
