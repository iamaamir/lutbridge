# Film 05

Independent measured SDR sRGB LUT inspired by Lightroom Film-Inspired 05.

**[Download Film_05.cube](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/lightroom/film-inspired-05/Film_05.cube)**

## When to use or avoid

- **Use:** Tropical water, bright skies and neon lights. Lifts tones and shifts blues toward cyan.
- **Avoid:** Strong sunlight on faces or already bright images; skin can become too warm and bright colors too pale.

## Curated photo examples

Two subjects selected to demonstrate this LUT. Source on the left, LUT at 100% on the right. Software-rendered in sRGB; no additional grading.

**Sardinia coast.** Cyan water, blue sky and warm sand.

[![Film 05 before and after: Sardinia coast](../../examples/film-05/example-1.jpg)](../../examples/film-05/example-1.jpg)

Photo: [Fabio Pani](https://commons.wikimedia.org/wiki/File:Turquoise_sea_at_San_Gemiliano_beach,_Tortol%C3%AC,_Sardinia,_Italy.jpg) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0). Resized and LUT applied; image adaptation under the same license.

**Tokyo neon.** Bright colored signs and blue-hour sky.

[![Film 05 before and after: Tokyo neon](../../examples/film-05/example-2.jpg)](../../examples/film-05/example-2.jpg)

Photo: [Basile Morin](https://commons.wikimedia.org/wiki/File:Buildings_with_colorful_neon_street_signs_at_blue_hour,_Shinjuku,_Tokyo.jpg) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0). Resized and LUT applied; image adaptation under the same license.

## Photo showcase

Beach — bright cyan and warm sand.

| Source | Film 05 at 100% |
| :---: | :---: |
| [![Source photograph](../comparison/showcases/beach.jpg)](../comparison/showcases/beach.jpg) | [![Film 05 applied](../comparison/showcases/Film_05.jpg)](../comparison/showcases/Film_05.jpg) |

[View the common orange-building comparison for this LUT](../comparison/Film_05.jpg) · [Compare all 12 looks and see photo attribution](../comparison/)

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
| Black | 0, 0, 0 | 29, 28, 24 | +29, +28, +24 |
| Deep grey | 32, 32, 32 | 48, 47, 40 | +16, +15, +8 |
| Dark grey | 64, 64, 64 | 72, 76, 64 | +8, +12, +0 |
| Mid grey | 128, 128, 128 | 151, 160, 143 | +23, +32, +15 |
| Light grey | 192, 192, 192 | 222, 227, 219 | +30, +35, +27 |
| White | 255, 255, 255 | 255, 255, 255 | +0, +0, +0 |
| Red | 255, 0, 0 | 255, 95, 0 | +0, +95, +0 |
| Green | 0, 255, 0 | 0, 255, 3 | +0, +0, +3 |
| Blue | 0, 0, 255 | 59, 113, 255 | +59, +113, +0 |
| Cyan | 0, 255, 255 | 176, 255, 252 | +176, +0, -3 |
| Magenta | 255, 0, 255 | 255, 0, 255 | +0, +0, +0 |
| Yellow | 255, 255, 0 | 255, 255, 0 | +0, +0, +0 |
| Light skin-like | 215, 166, 131 | 253, 195, 135 | +38, +29, +4 |
| Deep skin-like | 96, 61, 43 | 112, 71, 41 | +16, +10, -2 |
| Foliage | 80, 120, 50 | 68, 147, 29 | -12, +27, -21 |
| Sky | 85, 155, 210 | 137, 203, 232 | +52, +48, +22 |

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
| Mean RGB fit error (averaged samples) | 0.0680 / 255 |
| 95th percentile RGB fit error | 0.2844 / 255 |
| Maximum RGB fit error | 3.6703 / 255 |
| Mean CIEDE2000 fit error | 0.0240 |
| 95th percentile CIEDE2000 fit error | 0.0825 |
| Mean RGB error vs. individual inner patch pixels | 0.3041 / 255 |
| Within-patch RGB range, 95th percentile | 2 / 255 |
| Within-patch RGB range, maximum | 11 / 255 |

Fit metrics compare the LUT against the same measured chart colors, not held-out samples. Original TIFF metadata does not independently record the selected profile; profile names and strength rely on the supplied export labels and procedure. Within-patch variation can reflect spatial processing or quantization; a static LUT cannot model spatial effects. Snapseed compatibility is established for the same CUBE format via Film 04, not individually verified for this look.

## Use

Import the CUBE file into a compatible editor, using sRGB input and output. Start with 100% strength. Adjust to preference.

This is an independent approximation of rendered colors, not an official Adobe profile or a RAW camera calibration. No original Adobe profile file or code is included. Not affiliated with or endorsed by Adobe or Google. Redistribution rights for the referenced color rendering remain unconfirmed.
