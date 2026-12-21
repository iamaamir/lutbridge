# Film 12

Independent measured SDR sRGB LUT inspired by Lightroom Film-Inspired 12.

**[Download Film_12.cube](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/lightroom/film-inspired-12/Film_12.cube)**

## When to use or avoid

- **Use:** Industrial interiors, urban dusk and subdued architecture. Deepens cool shadows and softens saturated colors.
- **Avoid:** Dim portraits or colorful flowers; dark warm tones can lose separation and vivid colors can become muted.

## Curated photo examples

Two subjects selected to demonstrate this LUT. Source on the left, LUT at 100% on the right. Software-rendered in sRGB; no additional grading.

**Industrial interior.** Restrained neutrals and shadow detail.

[![Film 12 before and after: Industrial interior](../../examples/film-12/example-1.jpg)](../../examples/film-12/example-1.jpg)

Photo: [Joshua Cooke](https://commons.wikimedia.org/wiki/File:Abandoned_industrial_hall_interior,_St._Louis,_Missouri.jpg) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0). Resized and LUT applied; image adaptation under the same license.

**San Francisco at dusk.** Cool urban colors and warm artificial lighting.

[![Film 12 before and after: San Francisco at dusk](../../examples/film-12/example-2.jpg)](../../examples/film-12/example-2.jpg)

Photo: [Dllu](https://commons.wikimedia.org/wiki/File:San_Francisco_City_Hall_as_seen_from_100_Van_Ness_at_dusk_(wide).jpg) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0). Resized and LUT applied; image adaptation under the same license.

## Photo showcase

Atrium — cool, restrained neutrals.

| Source | Film 12 at 100% |
| :---: | :---: |
| [![Source photograph](../comparison/showcases/atrium.jpg)](../comparison/showcases/atrium.jpg) | [![Film 12 applied](../comparison/showcases/Film_12.jpg)](../comparison/showcases/Film_12.jpg) |

[View the common orange-building comparison for this LUT](../comparison/Film_12.jpg) · [Compare all 12 looks and see photo attribution](../comparison/)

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
| Deep grey | 32, 32, 32 | 8, 15, 20 | -24, -17, -12 |
| Dark grey | 64, 64, 64 | 30, 43, 50 | -34, -21, -14 |
| Mid grey | 128, 128, 128 | 125, 133, 131 | -3, +5, +3 |
| Light grey | 192, 192, 192 | 210, 207, 202 | +18, +15, +10 |
| White | 255, 255, 255 | 255, 255, 255 | +0, +0, +0 |
| Red | 255, 0, 0 | 255, 90, 64 | +0, +90, +64 |
| Green | 0, 255, 0 | 166, 228, 176 | +166, -27, +176 |
| Blue | 0, 0, 255 | 66, 0, 247 | +66, +0, -8 |
| Cyan | 0, 255, 255 | 217, 252, 252 | +217, -3, -3 |
| Magenta | 255, 0, 255 | 255, 94, 247 | +0, +94, -8 |
| Yellow | 255, 255, 0 | 246, 245, 207 | -9, -10, +207 |
| Light skin-like | 215, 166, 131 | 222, 188, 162 | +7, +22, +31 |
| Deep skin-like | 96, 61, 43 | 62, 45, 39 | -34, -16, -4 |
| Foliage | 80, 120, 50 | 50, 89, 70 | -30, -31, +20 |
| Sky | 85, 155, 210 | 113, 170, 209 | +28, +15, -1 |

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
| Mean RGB fit error (averaged samples) | 0.0373 / 255 |
| 95th percentile RGB fit error | 0.1327 / 255 |
| Maximum RGB fit error | 4.2888 / 255 |
| Mean CIEDE2000 fit error | 0.0158 |
| 95th percentile CIEDE2000 fit error | 0.0529 |
| Mean RGB error vs. individual inner patch pixels | 0.3295 / 255 |
| Within-patch RGB range, 95th percentile | 1 / 255 |
| Within-patch RGB range, maximum | 1 / 255 |

Fit metrics compare the LUT against the same measured chart colors, not held-out samples. Original TIFF metadata does not independently record the selected profile; profile names and strength rely on the supplied export labels and procedure. Within-patch variation can reflect spatial processing or quantization; a static LUT cannot model spatial effects. Snapseed compatibility is established for the same CUBE format via Film 04, not individually verified for this look.

## Use

Import the CUBE file into a compatible editor, using sRGB input and output. Start with 100% strength. Adjust to preference.

This is an independent approximation of rendered colors, not an official Adobe profile or a RAW camera calibration. No original Adobe profile file or code is included. Not affiliated with or endorsed by Adobe or Google. Redistribution rights for the referenced color rendering remain unconfirmed.
