# Film 01

Independent measured SDR sRGB LUT inspired by Lightroom Film-Inspired 01.

**[Download Film_01.cube](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/lightroom/film-inspired-01/Film_01.cube)**

## When to use or avoid

- **Use:** Colorful daylight street scenes, markets and architecture. Brightens warm midtones and makes greens more vivid.
- **Avoid:** Already saturated photos or natural-looking portraits; skin and foliage can become too intense.

## Curated photo examples

Two subjects selected to demonstrate this LUT. Source on the left, LUT at 100% on the right. Software-rendered in sRGB; no additional grading.

**Burano, Italy.** Vivid warm façades and cooler shadows.

[![Film 01 before and after: Burano, Italy](../../examples/film-01/example-1.jpg)](../../examples/film-01/example-1.jpg)

Photo: [Jorge Franganillo](https://commons.wikimedia.org/wiki/File:Canal_and_colourful_houses_in_Burano_(50416720017).jpg) · [CC BY 2.0](https://creativecommons.org/licenses/by/2.0). Resized and LUT applied; image adaptation under the same license.

**São Paulo market.** Strong reds, yellows and greens in a dense color scene.

[![Film 01 before and after: São Paulo market](../../examples/film-01/example-2.jpg)](../../examples/film-01/example-2.jpg)

Photo: [Wilfredo Rodríguez (Wilfredor)](https://commons.wikimedia.org/wiki/File:Municipal_Market_of_S%C3%A3o_Paulo_city.jpg) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0). Resized and LUT applied; image adaptation under the same license.

## Photo showcase

Orange building — vivid warm colors.

| Source | Film 01 at 100% |
| :---: | :---: |
| [![Source photograph](../comparison/reference.jpg)](../comparison/reference.jpg) | [![Film 01 applied](../comparison/Film_01.jpg)](../comparison/Film_01.jpg) |

[View the common orange-building comparison for this LUT](../comparison/Film_01.jpg) · [Compare all 12 looks and see photo attribution](../comparison/)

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
| Deep grey | 32, 32, 32 | 2, 22, 24 | -30, -10, -8 |
| Dark grey | 64, 64, 64 | 41, 63, 66 | -23, -1, +2 |
| Mid grey | 128, 128, 128 | 163, 147, 143 | +35, +19, +15 |
| Light grey | 192, 192, 192 | 220, 216, 215 | +28, +24, +23 |
| White | 255, 255, 255 | 255, 255, 255 | +0, +0, +0 |
| Red | 255, 0, 0 | 255, 0, 0 | +0, +0, +0 |
| Green | 0, 255, 0 | 0, 255, 0 | +0, +0, +0 |
| Blue | 0, 0, 255 | 106, 85, 255 | +106, +85, +0 |
| Cyan | 0, 255, 255 | 137, 255, 255 | +137, +0, +0 |
| Magenta | 255, 0, 255 | 255, 0, 255 | +0, +0, +0 |
| Yellow | 255, 255, 0 | 251, 255, 0 | -4, +0, +0 |
| Light skin-like | 215, 166, 131 | 250, 191, 137 | +35, +25, +6 |
| Deep skin-like | 96, 61, 43 | 107, 53, 31 | +11, -8, -12 |
| Foliage | 80, 120, 50 | 50, 147, 2 | -30, +27, -48 |
| Sky | 85, 155, 210 | 135, 174, 221 | +50, +19, +11 |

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
| Mean RGB fit error (averaged samples) | 0.0750 / 255 |
| 95th percentile RGB fit error | 0.3166 / 255 |
| Maximum RGB fit error | 4.9085 / 255 |
| Mean CIEDE2000 fit error | 0.0220 |
| 95th percentile CIEDE2000 fit error | 0.0730 |
| Mean RGB error vs. individual inner patch pixels | 0.2832 / 255 |
| Within-patch RGB range, 95th percentile | 2 / 255 |
| Within-patch RGB range, maximum | 14 / 255 |

Fit metrics compare the LUT against the same measured chart colors, not held-out samples. Original TIFF metadata does not independently record the selected profile; profile names and strength rely on the supplied export labels and procedure. Within-patch variation can reflect spatial processing or quantization; a static LUT cannot model spatial effects. Snapseed compatibility is established for the same CUBE format via Film 04, not individually verified for this look.

## Use

Import the CUBE file into a compatible editor, using sRGB input and output. Start with 100% strength. Adjust to preference.

This is an independent approximation of rendered colors, not an official Adobe profile or a RAW camera calibration. No original Adobe profile file or code is included. Not affiliated with or endorsed by Adobe or Google. Redistribution rights for the referenced color rendering remain unconfirmed.
