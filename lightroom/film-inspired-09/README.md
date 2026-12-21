# Film 09

Independent measured SDR sRGB LUT inspired by Lightroom Film-Inspired 09.

**[Download Film_09.cube](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/lightroom/film-inspired-09/Film_09.cube)**

## When to use or avoid

- **Use:** Nostalgic street scenes, old buildings and soft editorial portraits. Lifts midtones and strongly reduces color intensity.
- **Avoid:** Vivid landscapes, neon scenes or images that depend on strong saturated reds, greens and blues.

## Curated photo examples

Two subjects selected to demonstrate this LUT. Source on the left, LUT at 100% on the right. Software-rendered in sRGB; no additional grading.

**Lisbon tram.** Vintage color and faded dark tones.

[![Film 09 before and after: Lisbon tram](../../examples/film-09/example-1.jpg)](../../examples/film-09/example-1.jpg)

Photo: [Bex Walton from London, England](https://commons.wikimedia.org/wiki/File:Yellow_tram_in_Lisbon,_Portugal.jpg) · [CC BY 2.0](https://creativecommons.org/licenses/by/2.0). Resized and LUT applied; image adaptation under the same license.

**Floral portrait.** Soft contrast and warm foliage.

[![Film 09 before and after: Floral portrait](../../examples/film-09/example-2.jpg)](../../examples/film-09/example-2.jpg)

Photo: [Tiko Giorgadze domenika](https://commons.wikimedia.org/wiki/File:Sunlight_on_floral_face_(Unsplash).jpg) · [CC0](https://creativecommons.org/publicdomain/zero/1.0/deed.en). Resized and LUT applied; image adaptation under the same license.

## Photo showcase

Rampur station — faded vintage tones.

| Source | Film 09 at 100% |
| :---: | :---: |
| [![Source photograph](../comparison/showcases/rampur-station.jpg)](../comparison/showcases/rampur-station.jpg) | [![Film 09 applied](../comparison/showcases/Film_09.jpg)](../comparison/showcases/Film_09.jpg) |

[View the common orange-building comparison for this LUT](../comparison/Film_09.jpg) · [Compare all 12 looks and see photo attribution](../comparison/)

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
| Black | 0, 0, 0 | 25, 33, 31 | +25, +33, +31 |
| Deep grey | 32, 32, 32 | 33, 42, 39 | +1, +10, +7 |
| Dark grey | 64, 64, 64 | 55, 65, 60 | -9, +1, -4 |
| Mid grey | 128, 128, 128 | 157, 159, 144 | +29, +31, +16 |
| Light grey | 192, 192, 192 | 217, 217, 206 | +25, +25, +14 |
| White | 255, 255, 255 | 225, 225, 216 | -30, -30, -39 |
| Red | 255, 0, 0 | 255, 106, 56 | +0, +106, +56 |
| Green | 0, 255, 0 | 213, 227, 189 | +213, -28, +189 |
| Blue | 0, 0, 255 | 121, 148, 223 | +121, +148, -32 |
| Cyan | 0, 255, 255 | 219, 225, 215 | +219, -30, -40 |
| Magenta | 255, 0, 255 | 245, 125, 231 | -10, +125, -24 |
| Yellow | 255, 255, 0 | 227, 224, 200 | -28, -31, +200 |
| Light skin-like | 215, 166, 131 | 232, 206, 174 | +17, +40, +43 |
| Deep skin-like | 96, 61, 43 | 76, 67, 53 | -20, +6, +10 |
| Foliage | 80, 120, 50 | 110, 132, 73 | +30, +12, +23 |
| Sky | 85, 155, 210 | 182, 205, 207 | +97, +50, -3 |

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
| Mean RGB fit error (averaged samples) | 0.0418 / 255 |
| 95th percentile RGB fit error | 0.1356 / 255 |
| Maximum RGB fit error | 3.7940 / 255 |
| Mean CIEDE2000 fit error | 0.0219 |
| 95th percentile CIEDE2000 fit error | 0.0670 |
| Mean RGB error vs. individual inner patch pixels | 0.4038 / 255 |
| Within-patch RGB range, 95th percentile | 3 / 255 |
| Within-patch RGB range, maximum | 9 / 255 |

Fit metrics compare the LUT against the same measured chart colors, not held-out samples. Original TIFF metadata does not independently record the selected profile; profile names and strength rely on the supplied export labels and procedure. Within-patch variation can reflect spatial processing or quantization; a static LUT cannot model spatial effects. Snapseed compatibility is established for the same CUBE format via Film 04, not individually verified for this look.

## Use

Import the CUBE file into a compatible editor, using sRGB input and output. Start with 100% strength. Adjust to preference.

This is an independent approximation of rendered colors, not an official Adobe profile or a RAW camera calibration. No original Adobe profile file or code is included. Not affiliated with or endorsed by Adobe or Google. Redistribution rights for the referenced color rendering remain unconfirmed.
