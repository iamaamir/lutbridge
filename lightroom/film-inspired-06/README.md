# Film 06

Independent measured SDR sRGB LUT inspired by Lightroom Film-Inspired 06.

**[Download Film_06.cube](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/lightroom/film-inspired-06/Film_06.cube)**

## When to use or avoid

- **Use:** Soft daylight portraits and warm street scenes. Adds gentle warmth and shifts greens toward yellow.
- **Avoid:** Already warm indoor light or lush landscapes where accurate green foliage matters.

## Curated photo examples

Two subjects selected to demonstrate this LUT. Source on the left, LUT at 100% on the right. Software-rendered in sRGB; no additional grading.

**Natural-light portrait.** Skin tones and soft background.

[![Film 06 before and after: Natural-light portrait](../../examples/film-06/example-1.jpg)](../../examples/film-06/example-1.jpg)

Photo: [Lies Thru a Lens](https://commons.wikimedia.org/wiki/File:Natural_Light_Portrait_of_Rosie_(20710648621).jpg) · [CC BY 2.0](https://creativecommons.org/licenses/by/2.0). Resized and LUT applied; image adaptation under the same license.

**Lisbon tram.** Warm yellow paint and softened tonal transitions.

[![Film 06 before and after: Lisbon tram](../../examples/film-06/example-2.jpg)](../../examples/film-06/example-2.jpg)

Photo: [Bex Walton from London, England](https://commons.wikimedia.org/wiki/File:Yellow_tram_in_Lisbon,_Portugal.jpg) · [CC BY 2.0](https://creativecommons.org/licenses/by/2.0). Resized and LUT applied; image adaptation under the same license.

## Photo showcase

Portrait — warm, softer skin tones.

| Source | Film 06 at 100% |
| :---: | :---: |
| [![Source photograph](../comparison/showcases/portrait.jpg)](../comparison/showcases/portrait.jpg) | [![Film 06 applied](../comparison/showcases/Film_06.jpg)](../comparison/showcases/Film_06.jpg) |

[View the common orange-building comparison for this LUT](../comparison/Film_06.jpg) · [Compare all 12 looks and see photo attribution](../comparison/)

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
| Black | 0, 0, 0 | 19, 17, 15 | +19, +17, +15 |
| Deep grey | 32, 32, 32 | 39, 35, 32 | +7, +3, +0 |
| Dark grey | 64, 64, 64 | 68, 62, 56 | +4, -2, -8 |
| Mid grey | 128, 128, 128 | 147, 138, 130 | +19, +10, +2 |
| Light grey | 192, 192, 192 | 209, 204, 199 | +17, +12, +7 |
| White | 255, 255, 255 | 255, 255, 255 | +0, +0, +0 |
| Red | 255, 0, 0 | 255, 48, 0 | +0, +48, +0 |
| Green | 0, 255, 0 | 180, 253, 114 | +180, -2, +114 |
| Blue | 0, 0, 255 | 0, 94, 255 | +0, +94, +0 |
| Cyan | 0, 255, 255 | 117, 255, 254 | +117, +0, -1 |
| Magenta | 255, 0, 255 | 255, 22, 255 | +0, +22, +0 |
| Yellow | 255, 255, 0 | 255, 255, 63 | +0, +0, +63 |
| Light skin-like | 215, 166, 131 | 232, 178, 134 | +17, +12, +3 |
| Deep skin-like | 96, 61, 43 | 100, 60, 37 | +4, -1, -6 |
| Foliage | 80, 120, 50 | 109, 122, 49 | +29, +2, -1 |
| Sky | 85, 155, 210 | 99, 188, 216 | +14, +33, +6 |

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
| Mean RGB fit error (averaged samples) | 0.0365 / 255 |
| 95th percentile RGB fit error | 0.1180 / 255 |
| Maximum RGB fit error | 2.5152 / 255 |
| Mean CIEDE2000 fit error | 0.0150 |
| 95th percentile CIEDE2000 fit error | 0.0521 |
| Mean RGB error vs. individual inner patch pixels | 0.3102 / 255 |
| Within-patch RGB range, 95th percentile | 1 / 255 |
| Within-patch RGB range, maximum | 1 / 255 |

Fit metrics compare the LUT against the same measured chart colors, not held-out samples. Original TIFF metadata does not independently record the selected profile; profile names and strength rely on the supplied export labels and procedure. Within-patch variation can reflect spatial processing or quantization; a static LUT cannot model spatial effects. Snapseed compatibility is established for the same CUBE format via Film 04, not individually verified for this look.

## Use

Import the CUBE file into a compatible editor, using sRGB input and output. Start with 100% strength. Adjust to preference.

This is an independent approximation of rendered colors, not an official Adobe profile or a RAW camera calibration. No original Adobe profile file or code is included. Not affiliated with or endorsed by Adobe or Google. Redistribution rights for the referenced color rendering remain unconfirmed.
