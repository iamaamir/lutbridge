# Film 04

A measured, independently generated color transformation inspired by Lightroom's Film-Inspired 04 look. It produces cool shadows, golden midtones and a softly compressed tonal response.

**[Download Film_04.cube](Film_04.cube)**

## Color chart comparison

| Lightroom Film-Inspired 04 | Snapseed with Film 04 |
| :---: | :---: |
| ![Lightroom rendered chart](lightroom-chart.png) | ![Snapseed rendered chart](snapseed-chart.png) |

The previews are resized to 760 × 760 pixels. All metrics below use the original full-resolution chart exports (3040 × 3040 pixels).

## Technical specifications

| Property | Value |
| --- | --- |
| Format | 3D CUBE |
| Grid | 33 × 33 × 33 |
| RGB samples | 35,937 |
| Input / output | SDR sRGB |
| Reference amount | 100% |
| Tested Lightroom version | Android 12.1.02 |
| Tested Snapseed version | Android 4.2.6.1046503647 |

## Validation

| Metric | Result |
| --- | ---: |
| Mean RGB reconstruction error vs. TIFF (fit) | 0.0242 / 255 |
| Mean RGB error, Lightroom vs. Snapseed chart | 0.4615 / 255 |
| Mean CIEDE2000 color difference, chart | 0.2191 |
| Chart colors within ΔE₀₀ 1 | 97.87% |
| Chart colors within ΔE₀₀ 2 | 99.94% |
| Mean CIEDE2000 difference, one test photograph | 2.51 |

The chart test verifies the sampled mapping and its application in Snapseed, not performance on independently sampled colors. Snapseed exports have no embedded ICC profile and were treated as sRGB. The reference JPEG records Film-Inspired 04 at amount 100; the photographic reference lacks independent profile metadata. Results may vary with image processing, interpolation, compression and color management.

## Use in Snapseed

Import `Film_04.cube` through the LUT import feature. Apply at 100% for the tested reference strength, or reduce the strength to suit the photograph.

## Limitations and attribution

This is an independent approximation of rendered colors, not Adobe's original RAW profile or an implementation of Lightroom's complete processing pipeline. No original Adobe profile files or code are included. The project is not affiliated with or endorsed by Adobe or Google. Redistribution rights for the referenced color rendering have not been independently confirmed.
