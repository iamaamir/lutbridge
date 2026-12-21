# Film 08

Independent measured SDR sRGB LUT inspired by Lightroom Film-Inspired 08.

**[Download Film_08.cube](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/lightroom/film-inspired-08/Film_08.cube)**

## When to use or avoid

- **Use:** Desert scenes, woodland and earthy street photography. Adds subtle yellow-green warmth without a strong saturation boost.
- **Avoid:** Clean neutral whites, blue-rich scenes or dark forest scenes where shadow detail is already weak.

## Curated photo examples

Two subjects selected to demonstrate this LUT. Source on the left, LUT at 100% on the right. Software-rendered in sRGB; no additional grading.

**Desert dunes.** Earth tones and shaded sand.

[![Film 08 before and after: Desert dunes](../../examples/film-08/example-1.jpg)](../../examples/film-08/example-1.jpg)

Photo: [Joseph Argus joseph_argus](https://commons.wikimedia.org/wiki/File:Sloping_Sand_(Unsplash).jpg) · [CC0](https://creativecommons.org/publicdomain/zero/1.0/deed.en). Resized and LUT applied; image adaptation under the same license.

**Forest sunlight.** Muted foliage and warm light.

[![Film 08 before and after: Forest sunlight](../../examples/film-08/example-2.jpg)](../../examples/film-08/example-2.jpg)

Photo: [CLAUDIA DEA](https://commons.wikimedia.org/wiki/File:Sunbeams_through_the_forest.jpg) · [CC BY 2.0](https://creativecommons.org/licenses/by/2.0). Resized and LUT applied; image adaptation under the same license.

## Photo showcase

Rampur station — subtle warm, earthy tones.

| Source | Film 08 at 100% |
| :---: | :---: |
| [![Source photograph](../comparison/showcases/rampur-station.jpg)](../comparison/showcases/rampur-station.jpg) | [![Film 08 applied](../comparison/showcases/Film_08.jpg)](../comparison/showcases/Film_08.jpg) |

[View the common orange-building comparison for this LUT](../comparison/Film_08.jpg) · [Compare all 12 looks and see photo attribution](../comparison/)

This is a software-rendered preview, not a Snapseed export.

## Color chart comparison

| Reference chart | LUT preview (software-rendered) |
| :---: | :---: |
| ![Reference chart](reference-chart.png) | ![LUT simulation](lut-preview.png) |

The previews are 760 × 760 pixels. The LUT preview was rendered numerically, **not exported from Snapseed**. Metrics were calculated using the full-resolution 3040 × 3040 sRGB TIFF and the reference chart.

## Color conversion

![Input and output color swatches calculated from the LUT](color-conversion.png)

Representative 8-bit sRGB input and output values at 100% strength, calculated from the published CUBE using trilinear interpolation and rounded to the nearest integer. Skin-like, foliage and sky samples are illustrative RGB values, not measured real-world subjects. These are numerical predictions, not new application validation.

<details>
<summary>RGB values and channel changes</summary>

| Sample | Input RGB | Output RGB | ΔR, ΔG, ΔB |
| --- | --- | --- | --- |
| Black | 0, 0, 0 | 0, 0, 0 | +0, +0, +0 |
| Deep grey | 32, 32, 32 | 18, 24, 24 | -14, -8, -8 |
| Dark grey | 64, 64, 64 | 53, 61, 57 | -11, -3, -7 |
| Mid grey | 128, 128, 128 | 136, 137, 118 | +8, +9, -10 |
| Light grey | 192, 192, 192 | 201, 200, 188 | +9, +8, -4 |
| White | 255, 255, 255 | 255, 255, 255 | +0, +0, +0 |
| Red | 255, 0, 0 | 255, 45, 30 | +0, +45, +30 |
| Green | 0, 255, 0 | 96, 255, 51 | +96, +0, +51 |
| Blue | 0, 0, 255 | 61, 39, 246 | +61, +39, -9 |
| Cyan | 0, 255, 255 | 85, 255, 255 | +85, +0, +0 |
| Magenta | 255, 0, 255 | 252, 88, 255 | -3, +88, +0 |
| Yellow | 255, 255, 0 | 252, 255, 54 | -3, +0, +54 |
| Light skin-like | 215, 166, 131 | 219, 178, 127 | +4, +12, -4 |
| Deep skin-like | 96, 61, 43 | 85, 58, 39 | -11, -3, -4 |
| Foliage | 80, 120, 50 | 75, 124, 48 | -5, +4, -2 |
| Sky | 85, 155, 210 | 98, 156, 194 | +13, +1, -16 |

</details>

## Technical specifications

| Property | Value |
| --- | --- |
| Format | 3D CUBE |
| Grid | 33 × 33 × 33 |
| RGB samples | 35,937 |
| Input / output | SDR sRGB |
| Reference amount | 100% (reported export procedure) |

## Validation

| Metric | Result |
| --- | ---: |
| Mean RGB fit error (averaged samples) | 0.0128 / 255 |
| 95th percentile RGB fit error | 0.0359 / 255 |
| Maximum RGB fit error | 1.0331 / 255 |
| Mean CIEDE2000 fit error | 0.0049 |
| 95th percentile CIEDE2000 fit error | 0.0132 |
| Mean RGB error vs. individual inner patch pixels | 0.3198 / 255 |
| Within-patch RGB range, 95th percentile | 1 / 255 |
| Within-patch RGB range, maximum | 1 / 255 |

Fit metrics compare the LUT against the same measured chart colors, not held-out samples. Original TIFF metadata does not independently record the selected profile; profile names and strength rely on the supplied export labels and procedure. Within-patch variation can reflect spatial processing or quantization; a static LUT cannot model spatial effects. Snapseed compatibility is established for the same CUBE format via Film 04, not individually verified for this look.

## Use

Import the CUBE file into a compatible editor, using sRGB input and output. Start with 100% strength. Adjust to preference.

This is an independent approximation of rendered colors, not an official Adobe profile or a RAW camera calibration. No original Adobe profile file or code is included. Not affiliated with or endorsed by Adobe or Google. Redistribution rights for the referenced color rendering remain unconfirmed.
