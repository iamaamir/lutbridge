# Film 10

Independent measured SDR sRGB LUT inspired by Lightroom Film-Inspired 10.

**[Download Film_10.cube](Film_10.cube)**

## Color chart comparison

| Lightroom export | Software-rendered LUT preview |
| :---: | :---: |
| ![Lightroom reference chart](lightroom-chart.png) | ![LUT simulation](lut-preview.png) |

The previews are 760 × 760 pixels. The LUT preview was rendered numerically, **not exported from Snapseed**. Metrics were calculated using the full-resolution 3040 × 3040 sRGB TIFF and the reference chart.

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
