# Film 10

Independent measured SDR sRGB LUT inspired by Lightroom Film-Inspired 10.

**[Download Film_10.cube](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/lightroom/film-inspired-10/Film_10.cube)**

## When to use or avoid

- **Use:** Snowy mountains, bright beaches and dramatic blue skies. Deepens shadows and increases contrast.
- **Avoid:** Low-light images and soft portraits; dark skin tones, foliage and shaded detail can become too dark.

## Curated photo examples

Two subjects selected to demonstrate this LUT. Source on the left, LUT at 100% on the right. Software-rendered in sRGB; no additional grading.

**Himalayan snow and lake.** Deep blue sky and bright snow.

[![Film 10 before and after: Himalayan snow and lake](../../examples/film-10/example-1.jpg)](../../examples/film-10/example-1.jpg)

Photo: [Vyacheslav Argenberg](https://commons.wikimedia.org/wiki/File:Mountains_in_snow,_Mountain_lake,_Chola_Valley,_Nepal,_Himalayas.jpg) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0). Resized and LUT applied; image adaptation under the same license.

**Thailand beach.** Bright sun, blue sky and water.

[![Film 10 before and after: Thailand beach](../../examples/film-10/example-2.jpg)](../../examples/film-10/example-2.jpg)

Photo: [Gkm563](https://commons.wikimedia.org/wiki/File:White_sand_beach_and_turquoise_sea_in_Thailand_(260).jpg) · [CC0](https://creativecommons.org/publicdomain/zero/1.0/deed.en). Resized and LUT applied; image adaptation under the same license.

## Photo showcase

Snow mountain — deep blues and strong contrast.

| Source | Film 10 at 100% |
| :---: | :---: |
| [![Source photograph](../comparison/showcases/snow-mountain.jpg)](../comparison/showcases/snow-mountain.jpg) | [![Film 10 applied](../comparison/showcases/Film_10.jpg)](../comparison/showcases/Film_10.jpg) |

[View the common orange-building comparison for this LUT](../comparison/Film_10.jpg) · [Compare all 12 looks and see photo attribution](../comparison/)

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
| Black | 0, 0, 0 | 30, 35, 37 | +30, +35, +37 |
| Deep grey | 32, 32, 32 | 36, 42, 45 | +4, +10, +13 |
| Dark grey | 64, 64, 64 | 48, 55, 58 | -16, -9, -6 |
| Mid grey | 128, 128, 128 | 125, 131, 134 | -3, +3, +6 |
| Light grey | 192, 192, 192 | 216, 217, 217 | +24, +25, +25 |
| White | 255, 255, 255 | 255, 255, 255 | +0, +0, +0 |
| Red | 255, 0, 0 | 255, 57, 0 | +0, +57, +0 |
| Green | 0, 255, 0 | 63, 237, 0 | +63, -18, +0 |
| Blue | 0, 0, 255 | 0, 30, 255 | +0, +30, +0 |
| Cyan | 0, 255, 255 | 158, 255, 255 | +158, +0, +0 |
| Magenta | 255, 0, 255 | 255, 0, 255 | +0, +0, +0 |
| Yellow | 255, 255, 0 | 255, 248, 0 | +0, -7, +0 |
| Light skin-like | 215, 166, 131 | 248, 187, 142 | +33, +21, +11 |
| Deep skin-like | 96, 61, 43 | 70, 55, 48 | -26, -6, +5 |
| Foliage | 80, 120, 50 | 63, 84, 47 | -17, -36, -3 |
| Sky | 85, 155, 210 | 88, 172, 234 | +3, +17, +24 |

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
| Mean RGB fit error (averaged samples) | 0.0836 / 255 |
| 95th percentile RGB fit error | 0.3136 / 255 |
| Maximum RGB fit error | 5.6087 / 255 |
| Mean CIEDE2000 fit error | 0.0272 |
| 95th percentile CIEDE2000 fit error | 0.0845 |
| Mean RGB error vs. individual inner patch pixels | 0.4933 / 255 |
| Within-patch RGB range, 95th percentile | 6 / 255 |
| Within-patch RGB range, maximum | 63 / 255 |

Fit metrics compare the LUT against the same measured chart colors, not held-out samples. Original TIFF metadata does not independently record the selected profile; profile names and strength rely on the supplied export labels and procedure. Within-patch variation can reflect spatial processing or quantization; a static LUT cannot model spatial effects. Snapseed compatibility is established for the same CUBE format via Film 04, not individually verified for this look.

## Use

Import the CUBE file into a compatible editor, using sRGB input and output. Start with 100% strength. Adjust to preference.

This is an independent approximation of rendered colors, not an official Adobe profile or a RAW camera calibration. No original Adobe profile file or code is included. Not affiliated with or endorsed by Adobe or Google. Redistribution rights for the referenced color rendering remain unconfirmed.
