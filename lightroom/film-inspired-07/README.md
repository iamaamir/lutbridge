# Film 07

Independent measured SDR sRGB LUT inspired by Lightroom Film-Inspired 07.

**[Download Film_07.cube](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/lightroom/film-inspired-07/Film_07.cube)**

## When to use or avoid

- **Use:** Night streets, dusk and mixed artificial light. Adds blue-violet shadows against warmer midtones.
- **Avoid:** Neutral interiors or dark portraits; shaded skin and neutral surfaces can acquire a violet cast.

## Curated photo examples

Two subjects selected to demonstrate this LUT. Source on the left, LUT at 100% on the right. Software-rendered in sRGB; no additional grading.

**Tokyo taxi.** Colored signs and blue-violet shadows.

[![Film 07 before and after: Tokyo taxi](../../examples/film-07/example-1.jpg)](../../examples/film-07/example-1.jpg)

Photo: [Basile Morin](https://commons.wikimedia.org/wiki/File:Green_and_yellow_taxi_at_night_in_Yasukuni-dori_Avenue,_Shinjuku,_Tokyo.jpg) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0). Resized and LUT applied; image adaptation under the same license.

**Quebec at night.** Colored illumination against a dark sky.

[![Film 07 before and after: Quebec at night](../../examples/film-07/example-2.jpg)](../../examples/film-07/example-2.jpg)

Photo: [Wilfredo Rodríguez (Wilfredor)](https://commons.wikimedia.org/wiki/File:Price_Building_illuminated_at_night_in_Quebec_City.jpg) · [CC0](https://creativecommons.org/publicdomain/zero/1.0/deed.en). Resized and LUT applied; image adaptation under the same license.

## Photo showcase

Night street — blue-violet shadows.

| Source | Film 07 at 100% |
| :---: | :---: |
| [![Source photograph](../comparison/showcases/night-street.jpg)](../comparison/showcases/night-street.jpg) | [![Film 07 applied](../comparison/showcases/Film_07.jpg)](../comparison/showcases/Film_07.jpg) |

[View the common orange-building comparison for this LUT](../comparison/Film_07.jpg) · [Compare all 12 looks and see photo attribution](../comparison/)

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
| Black | 0, 0, 0 | 0, 1, 0 | +0, +1, +0 |
| Deep grey | 32, 32, 32 | 19, 19, 30 | -13, -13, -2 |
| Dark grey | 64, 64, 64 | 56, 53, 70 | -8, -11, +6 |
| Mid grey | 128, 128, 128 | 150, 136, 137 | +22, +8, +9 |
| Light grey | 192, 192, 192 | 215, 206, 202 | +23, +14, +10 |
| White | 255, 255, 255 | 255, 255, 255 | +0, +0, +0 |
| Red | 255, 0, 0 | 255, 90, 72 | +0, +90, +72 |
| Green | 0, 255, 0 | 75, 255, 48 | +75, +0, +48 |
| Blue | 0, 0, 255 | 0, 0, 255 | +0, +0, +0 |
| Cyan | 0, 255, 255 | 123, 255, 255 | +123, +0, +0 |
| Magenta | 255, 0, 255 | 255, 0, 255 | +0, +0, +0 |
| Yellow | 255, 255, 0 | 255, 255, 44 | +0, +0, +44 |
| Light skin-like | 215, 166, 131 | 238, 184, 143 | +23, +18, +12 |
| Deep skin-like | 96, 61, 43 | 96, 51, 49 | +0, -10, +6 |
| Foliage | 80, 120, 50 | 82, 126, 58 | +2, +6, +8 |
| Sky | 85, 155, 210 | 118, 166, 219 | +33, +11, +9 |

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
| Mean RGB fit error (averaged samples) | 0.0249 / 255 |
| 95th percentile RGB fit error | 0.0921 / 255 |
| Maximum RGB fit error | 2.1303 / 255 |
| Mean CIEDE2000 fit error | 0.0085 |
| 95th percentile CIEDE2000 fit error | 0.0303 |
| Mean RGB error vs. individual inner patch pixels | 0.3057 / 255 |
| Within-patch RGB range, 95th percentile | 1 / 255 |
| Within-patch RGB range, maximum | 1 / 255 |

Fit metrics compare the LUT against the same measured chart colors, not held-out samples. Original TIFF metadata does not independently record the selected profile; profile names and strength rely on the supplied export labels and procedure. Within-patch variation can reflect spatial processing or quantization; a static LUT cannot model spatial effects. Snapseed compatibility is established for the same CUBE format via Film 04, not individually verified for this look.

## Use

Import the CUBE file into a compatible editor, using sRGB input and output. Start with 100% strength. Adjust to preference.

This is an independent approximation of rendered colors, not an official Adobe profile or a RAW camera calibration. No original Adobe profile file or code is included. Not affiliated with or endorsed by Adobe or Google. Redistribution rights for the referenced color rendering remain unconfirmed.
