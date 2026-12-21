# Film 11

Independent measured SDR sRGB LUT inspired by Lightroom Film-Inspired 11.

**[Download Film_11.cube](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/lightroom/film-inspired-11/Film_11.cube)**

## When to use or avoid

- **Use:** Pastel beaches, soft twilight and warm architecture. Adds pink-red warmth to highlights with cooler shadows.
- **Avoid:** Already red or orange sunsets, bright skin and neutral whites; red highlights can become too intense or clip.

## Curated photo examples

Two subjects selected to demonstrate this LUT. Source on the left, LUT at 100% on the right. Software-rendered in sRGB; no additional grading.

**Quebec at dusk.** Pink highlight tint in a twilight sky.

[![Film 11 before and after: Quebec at dusk](../../examples/film-11/example-1.jpg)](../../examples/film-11/example-1.jpg)

Photo: [Wilfredo Rodríguez (Wilfredor)](https://commons.wikimedia.org/wiki/File:Chateau_Frontenac_at_dusk_in_Quebec_City.jpg) · [CC0](https://creativecommons.org/publicdomain/zero/1.0/deed.en). Resized and LUT applied; image adaptation under the same license.

**Malapascua beach.** Warm pastel highlights and cyan water.

[![Film 11 before and after: Malapascua beach](../../examples/film-11/example-2.jpg)](../../examples/film-11/example-2.jpg)

Photo: [Vyacheslav Argenberg](https://commons.wikimedia.org/wiki/File:Malapascua_(island),_Tropical_beach,_Turquoise_water,_Philippines.jpg) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0). Resized and LUT applied; image adaptation under the same license.

## Photo showcase

Beach — pink highlights.

| Source | Film 11 at 100% |
| :---: | :---: |
| [![Source photograph](../comparison/showcases/beach.jpg)](../comparison/showcases/beach.jpg) | [![Film 11 applied](../comparison/showcases/Film_11.jpg)](../comparison/showcases/Film_11.jpg) |

[View the common orange-building comparison for this LUT](../comparison/Film_11.jpg) · [Compare all 12 looks and see photo attribution](../comparison/)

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
| Black | 0, 0, 0 | 0, 0, 3 | +0, +0, +3 |
| Deep grey | 32, 32, 32 | 15, 19, 28 | -17, -13, -4 |
| Dark grey | 64, 64, 64 | 58, 61, 68 | -6, -3, +4 |
| Mid grey | 128, 128, 128 | 153, 141, 132 | +25, +13, +4 |
| Light grey | 192, 192, 192 | 247, 208, 194 | +55, +16, +2 |
| White | 255, 255, 255 | 255, 243, 235 | +0, -12, -20 |
| Red | 255, 0, 0 | 255, 0, 0 | +0, +0, +0 |
| Green | 0, 255, 0 | 21, 255, 0 | +21, +0, +0 |
| Blue | 0, 0, 255 | 61, 0, 248 | +61, +0, -7 |
| Cyan | 0, 255, 255 | 159, 250, 236 | +159, -5, -19 |
| Magenta | 255, 0, 255 | 255, 0, 246 | +0, +0, -9 |
| Yellow | 255, 255, 0 | 255, 243, 0 | +0, -12, +0 |
| Light skin-like | 215, 166, 131 | 255, 182, 126 | +40, +16, -5 |
| Deep skin-like | 96, 61, 43 | 103, 53, 38 | +7, -8, -5 |
| Foliage | 80, 120, 50 | 71, 133, 31 | -9, +13, -19 |
| Sky | 85, 155, 210 | 123, 173, 214 | +38, +18, +4 |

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
| Mean RGB fit error (averaged samples) | 0.0436 / 255 |
| 95th percentile RGB fit error | 0.1831 / 255 |
| Maximum RGB fit error | 2.3761 / 255 |
| Mean CIEDE2000 fit error | 0.0116 |
| 95th percentile CIEDE2000 fit error | 0.0352 |
| Mean RGB error vs. individual inner patch pixels | 0.2717 / 255 |
| Within-patch RGB range, 95th percentile | 1 / 255 |
| Within-patch RGB range, maximum | 1 / 255 |

Fit metrics compare the LUT against the same measured chart colors, not held-out samples. Original TIFF metadata does not independently record the selected profile; profile names and strength rely on the supplied export labels and procedure. Within-patch variation can reflect spatial processing or quantization; a static LUT cannot model spatial effects. Snapseed compatibility is established for the same CUBE format via Film 04, not individually verified for this look.

## Use

Import the CUBE file into a compatible editor, using sRGB input and output. Start with 100% strength. Adjust to preference.

This is an independent approximation of rendered colors, not an official Adobe profile or a RAW camera calibration. No original Adobe profile file or code is included. Not affiliated with or endorsed by Adobe or Google. Redistribution rights for the referenced color rendering remain unconfirmed.
