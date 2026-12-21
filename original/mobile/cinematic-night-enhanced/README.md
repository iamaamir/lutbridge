# Cinematic Night Enhanced

A more atmospheric night grade with steel-blue shadows, deeper ambient tones and selectively enriched amber lights. This is an independent artistic design, not the original Cinematic Night LUT at higher strength.

**[Download cinematic-night-enhanced.cube](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/original/mobile/cinematic-night-enhanced/cinematic-night-enhanced.cube)**

## When to use or avoid

- **Use:** Blue-hour architecture, night streets, mixed artificial lighting and illuminated cityscapes.
- **Avoid:** Severely underexposed images, neutral portraits, and scenes requiring accurate color reproduction. Dark ambient tones may become denser, and midtone neutrals can acquire a deliberate cool tint.

## Core vs Enhanced

[![Cinematic Night and Cinematic Night Enhanced at 100%](../../../examples/cinematic-night-enhanced/core-vs-enhanced.jpg)](../../../examples/cinematic-night-enhanced/core-vs-enhanced.jpg)

## Curated examples

Source on the left, Enhanced at 100% on the right. The same sRGB image is used for both panels with no additional grading.

**Quebec at dusk.** Slate-blue twilight and amber architectural lights.

[![Quebec at dusk](../../../examples/cinematic-night-enhanced/example-1.jpg)](../../../examples/cinematic-night-enhanced/example-1.jpg)

Photo: [Wilfredo Rodríguez (Wilfredor)](https://commons.wikimedia.org/wiki/File:Chateau_Frontenac_at_dusk_in_Quebec_City.jpg) · [CC0](https://creativecommons.org/publicdomain/zero/1.0/).

**Tokyo neon.** Deep blue sky and contrasting bright signs.

[![Tokyo neon](../../../examples/cinematic-night-enhanced/example-2.jpg)](../../../examples/cinematic-night-enhanced/example-2.jpg)

Photo: [Basile Morin](https://commons.wikimedia.org/wiki/File:Buildings_with_colorful_neon_street_signs_at_blue_hour,_Shinjuku,_Tokyo.jpg) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Resized and color-graded; adaptation under the same license.

**Night street.** Separation of orange street lights, cool reflections and deep shadows.

[![Night street](../../../examples/cinematic-night-enhanced/example-3.jpg)](../../../examples/cinematic-night-enhanced/example-3.jpg)

Photo: Aamir Khan ([@iamaamir](https://github.com/iamaamir)), used with permission; no separate reuse license granted.

## Technical details

- Author: Aamir Khan (@iamaamir).
- 33³ CUBE, encoded SDR sRGB input and output.
- Independent Oklab-based tone and color transformation with gamut mapping.
- 136,097 tested colors: mean held-out interpolation error 0.081, 95th percentile 0.260, maximum 1.577 (8-bit RGB code values). Exact black and white, monotonic gray lightness and valid in-gamut grid values.
- [Color math](COLOR_MATH.md) · [Generator](generate_enhanced.py) · [Validation](validate.py) · [Numerical results](metrics.json).

Numerically validated and visually reviewed on four photographs. Previews were rendered in software using trilinear interpolation; on-device Snapseed rendering has not yet been validated. Not for RAW, log or HDR input. The original [Cinematic Night](../cinematic-night/) remains available.
