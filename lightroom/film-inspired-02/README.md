# Film 02

Independent measured SDR sRGB LUT inspired by Lightroom Film-Inspired 02.

**[Download Film_02.cube](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/lightroom/film-inspired-02/Film_02.cube)**

## When to use or avoid

- **Use:** Alpine lakes, green landscapes and colorful buildings. Deepens cool shadows and enriches greens.
- **Avoid:** Dim portraits or shaded interiors; cool shadows can become too dark or strongly tinted.

## Curated photo examples

Two subjects selected to demonstrate this LUT. Source on the left, LUT at 100% on the right. Software-rendered in sRGB; no additional grading.

**Alpine lake.** Cool water against green slopes.

[![Film 02 before and after: Alpine lake](../../examples/film-02/example-1.jpg)](../../examples/film-02/example-1.jpg)

Photo: [Vyacheslav Argenberg](https://commons.wikimedia.org/wiki/File:Mountain_lake,_Mylgval_mountain_cirque,_Western_Caucasus.jpg) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0). Resized and LUT applied; image adaptation under the same license.

**Burano canal.** Blue sky against warm buildings.

[![Film 02 before and after: Burano canal](../../examples/film-02/example-2.jpg)](../../examples/film-02/example-2.jpg)

Photo: [Ethan Doyle White](https://commons.wikimedia.org/wiki/File:Canal_in_Burano.JPG) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0). Resized and LUT applied; image adaptation under the same license.

## Photo showcase

Orange building — cool blues and rich greens.

| Source | Film 02 at 100% |
| :---: | :---: |
| [![Source photograph](../comparison/reference.jpg)](../comparison/reference.jpg) | [![Film 02 applied](../comparison/Film_02.jpg)](../comparison/Film_02.jpg) |

[View the common orange-building comparison for this LUT](../comparison/Film_02.jpg) · [Compare all 12 looks and see photo attribution](../comparison/)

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
| Black | 0, 0, 0 | 11, 5, 0 | +11, +5, +0 |
| Deep grey | 32, 32, 32 | 12, 17, 11 | -20, -15, -21 |
| Dark grey | 64, 64, 64 | 13, 58, 73 | -51, -6, +9 |
| Mid grey | 128, 128, 128 | 146, 133, 139 | +18, +5, +11 |
| Light grey | 192, 192, 192 | 202, 200, 209 | +10, +8, +17 |
| White | 255, 255, 255 | 255, 255, 255 | +0, +0, +0 |
| Red | 255, 0, 0 | 255, 0, 0 | +0, +0, +0 |
| Green | 0, 255, 0 | 0, 255, 0 | +0, +0, +0 |
| Blue | 0, 0, 255 | 101, 80, 253 | +101, +80, -2 |
| Cyan | 0, 255, 255 | 110, 254, 255 | +110, -1, +0 |
| Magenta | 255, 0, 255 | 248, 0, 255 | -7, +0, +0 |
| Yellow | 255, 255, 0 | 241, 255, 0 | -14, +0, +0 |
| Light skin-like | 215, 166, 131 | 239, 184, 141 | +24, +18, +10 |
| Deep skin-like | 96, 61, 43 | 104, 49, 20 | +8, -12, -23 |
| Foliage | 80, 120, 50 | 2, 138, 15 | -78, +18, -35 |
| Sky | 85, 155, 210 | 125, 162, 217 | +40, +7, +7 |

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
| Mean RGB fit error (averaged samples) | 0.0745 / 255 |
| 95th percentile RGB fit error | 0.3107 / 255 |
| Maximum RGB fit error | 4.3387 / 255 |
| Mean CIEDE2000 fit error | 0.0228 |
| 95th percentile CIEDE2000 fit error | 0.0765 |
| Mean RGB error vs. individual inner patch pixels | 0.3013 / 255 |
| Within-patch RGB range, 95th percentile | 2 / 255 |
| Within-patch RGB range, maximum | 12 / 255 |

Fit metrics compare the LUT against the same measured chart colors, not held-out samples. Original TIFF metadata does not independently record the selected profile; profile names and strength rely on the supplied export labels and procedure. Within-patch variation can reflect spatial processing or quantization; a static LUT cannot model spatial effects. Snapseed compatibility is established for the same CUBE format via Film 04, not individually verified for this look.

## Use

Import the CUBE file into a compatible editor, using sRGB input and output. Start with 100% strength. Adjust to preference.

This is an independent approximation of rendered colors, not an official Adobe profile or a RAW camera calibration. No original Adobe profile file or code is included. Not affiliated with or endorsed by Adobe or Google. Redistribution rights for the referenced color rendering remain unconfirmed.
