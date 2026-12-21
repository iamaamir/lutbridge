# Lightroom

This directory documents the conversion of authorized Lightroom creative looks to standard 3D LUTs for editors such as Snapseed.

## Workflow

1. Generate or obtain an sRGB reference chart with known RGB samples.
2. Import the chart into Lightroom and reset all edits.
3. Export a default-rendering reference at full resolution.
4. Apply the creative look at Amount 100 and export again.
5. Measure the resulting RGB values and interpolate them onto a regular 3D grid.
6. Export a `.cube` LUT and validate it against a color chart and independent photographs.

Use SDR sRGB, TIFF when available, no resizing, output sharpening, watermark or other edits.

## Validation

The initial private experiment used a 33 × 33 × 33 RGB grid (35,937 samples). A comparison of the Lightroom and Snapseed chart exports produced a mean CIEDE2000 difference of 0.22. One photographic comparison produced a mean difference of 2.51; the broad color rendition was closer. These results apply only to that experiment.

A 3D LUT approximates a rendered color transformation. It does not reproduce RAW camera calibration, adaptive adjustments or spatial effects.

## Contributions

Only contribute LUTs, reference images and other assets that you own or have permission to redistribute. Include their source and license. Proprietary Lightroom profile files and measured copies without confirmed redistribution rights are not included.

Lutbridge is an independent project and is not affiliated with Adobe or Google.
