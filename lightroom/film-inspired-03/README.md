# Film 03

Independent measured SDR sRGB LUT inspired by Lightroom Film-Inspired 03.

**[Download Film_03.cube](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/lightroom/film-inspired-03/Film_03.cube)**

## When to use or avoid

- **Use:** Daylight portraits, street and travel. Lifts midtones while keeping neutral grays nearly neutral.
- **Avoid:** Very bright scenes or subjects that require exact cyan and yellow reproduction; these colors can become paler.

## Curated photo examples

Two subjects selected to demonstrate this LUT. Source on the left, LUT at 100% on the right. Software-rendered in sRGB; no additional grading.

**Garden portrait.** Natural daylight skin and soft background.

[![Film 03 before and after: Garden portrait](../../examples/film-03/example-1.jpg)](../../examples/film-03/example-1.jpg)

Photo: [Shixart1985](https://commons.wikimedia.org/wiki/File:Smiling_woman_with_curly_hair_relaxing_in_a_garden.jpg) · [CC BY 2.0](https://creativecommons.org/licenses/by/2.0). Resized and LUT applied; image adaptation under the same license.

**Lisbon tram.** Daylight contrast and street colors.

[![Film 03 before and after: Lisbon tram](../../examples/film-03/example-2.jpg)](../../examples/film-03/example-2.jpg)

Photo: [Bex Walton from London, England](https://commons.wikimedia.org/wiki/File:Yellow_tram_in_Lisbon,_Portugal.jpg) · [CC BY 2.0](https://creativecommons.org/licenses/by/2.0). Resized and LUT applied; image adaptation under the same license.

## Photo showcase

Temple — natural daylight contrast.

| Source | Film 03 at 100% |
| :---: | :---: |
| [![Source photograph](../comparison/showcases/temple.jpg)](../comparison/showcases/temple.jpg) | [![Film 03 applied](../comparison/showcases/Film_03.jpg)](../comparison/showcases/Film_03.jpg) |

[View the common orange-building comparison for this LUT](../comparison/Film_03.jpg) · [Compare all 12 looks and see photo attribution](../comparison/)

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
| Deep grey | 32, 32, 32 | 27, 28, 28 | -5, -4, -4 |
| Dark grey | 64, 64, 64 | 63, 63, 63 | -1, -1, -1 |
| Mid grey | 128, 128, 128 | 143, 143, 143 | +15, +15, +15 |
| Light grey | 192, 192, 192 | 216, 217, 216 | +24, +25, +24 |
| White | 255, 255, 255 | 255, 255, 255 | +0, +0, +0 |
| Red | 255, 0, 0 | 255, 33, 29 | +0, +33, +29 |
| Green | 0, 255, 0 | 0, 245, 0 | +0, -10, +0 |
| Blue | 0, 0, 255 | 0, 0, 255 | +0, +0, +0 |
| Cyan | 0, 255, 255 | 180, 255, 255 | +180, +0, +0 |
| Magenta | 255, 0, 255 | 255, 50, 255 | +0, +50, +0 |
| Yellow | 255, 255, 0 | 250, 255, 132 | -5, +0, +132 |
| Light skin-like | 215, 166, 131 | 238, 192, 157 | +23, +26, +26 |
| Deep skin-like | 96, 61, 43 | 103, 57, 37 | +7, -4, -6 |
| Foliage | 80, 120, 50 | 42, 110, 26 | -38, -10, -24 |
| Sky | 85, 155, 210 | 102, 171, 230 | +17, +16, +20 |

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
| Mean RGB fit error (averaged samples) | 0.0704 / 255 |
| 95th percentile RGB fit error | 0.2610 / 255 |
| Maximum RGB fit error | 4.9853 / 255 |
| Mean CIEDE2000 fit error | 0.0183 |
| 95th percentile CIEDE2000 fit error | 0.0581 |
| Mean RGB error vs. individual inner patch pixels | 0.3686 / 255 |
| Within-patch RGB range, 95th percentile | 3 / 255 |
| Within-patch RGB range, maximum | 17 / 255 |

Fit metrics compare the LUT against the same measured chart colors, not held-out samples. Original TIFF metadata does not independently record the selected profile; profile names and strength rely on the supplied export labels and procedure. Within-patch variation can reflect spatial processing or quantization; a static LUT cannot model spatial effects. Snapseed compatibility is established for the same CUBE format via Film 04, not individually verified for this look.

## Use

Import the CUBE file into a compatible editor, using sRGB input and output. Start with 100% strength. Adjust to preference.

This is an independent approximation of rendered colors, not an official Adobe profile or a RAW camera calibration. No original Adobe profile file or code is included. Not affiliated with or endorsed by Adobe or Google. Redistribution rights for the referenced color rendering remain unconfirmed.
