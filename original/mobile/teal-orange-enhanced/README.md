# Teal & Orange Enhanced

A more expressive complementary palette with richer teal blues, warm subjects, cleaner near-neutral highlights and hue-based protection for skin-like colors. This is the approved Ember design, an independent artistic transform rather than a strength increase of the original Teal & Orange LUT.

**[Download teal-orange-enhanced.cube](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/original/mobile/teal-orange-enhanced/teal-orange-enhanced.cube)**

## When to use or avoid

- **Use:** Complementary landscapes, coastal travel, warm architecture, environmental portraits and streets with contrasting warm and cool colors.
- **Avoid:** Images requiring true blues, exact color reproduction or already heavily graded photos. The LUT deliberately shifts blue toward cyan and teal; some high-contrast shadows become denser. Skin-like hue protection is not face detection.

## Core vs Enhanced

[![Teal & Orange and Teal & Orange Enhanced at 100%](../../../examples/teal-orange-enhanced/core-vs-enhanced.jpg)](../../../examples/teal-orange-enhanced/core-vs-enhanced.jpg)

## Curated examples

Source on the left, Enhanced at 100% on the right. The same sRGB image is used for both panels with no additional grading.

**Desert dunes.** Richer teal sky, orange sand and deep shade.

[![Desert dunes](../../../examples/teal-orange-enhanced/example-1.jpg)](../../../examples/teal-orange-enhanced/example-1.jpg)

Photo: [Joseph Argus](https://commons.wikimedia.org/wiki/File:Sloping_Sand_(Unsplash).jpg) · [CC0](https://creativecommons.org/publicdomain/zero/1.0/).

**Orange building.** Cyan-blue sky contrasts with the orange facade and green foliage.

[![Orange building](../../../examples/teal-orange-enhanced/example-2.jpg)](../../../examples/teal-orange-enhanced/example-2.jpg)

Photo: Aamir Khan ([@iamaamir](https://github.com/iamaamir)), used with permission; no separate reuse license is granted.

**Garden portrait.** Cool background and cleaner white clothing without the Core's global warm highlight tint.

[![Garden portrait](../../../examples/teal-orange-enhanced/example-3.jpg)](../../../examples/teal-orange-enhanced/example-3.jpg)

Photo: [Shixart1985](https://commons.wikimedia.org/wiki/File:Smiling_woman_with_curly_hair_relaxing_in_a_garden.jpg) · [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/). Resized and color-graded; adaptation under the same license.

## Technical details

- Author: Aamir Khan (@iamaamir).
- 33³ CUBE, encoded SDR sRGB input and output.
- Bounded blue-to-teal channel mix followed by selective Oklab tone and chroma adjustments and gamut mapping.
- 136,097 tested colors: mean held-out interpolation error 0.084, 95th percentile 0.275, maximum 1.811 (8-bit RGB code values). Exact black and white, monotonic gray lightness and valid in-gamut grid values.
- [Color math](COLOR_MATH.md) · [Generator](generate_enhanced.py) · [Validation](validate.py) · [Numerical results](metrics.json).

Numerically validated and visually reviewed on seven photographs. Previews were rendered in software using trilinear interpolation; on-device Snapseed rendering has not yet been validated. Not for RAW, log or HDR input. The original [Teal & Orange](../teal-orange/) remains available.
