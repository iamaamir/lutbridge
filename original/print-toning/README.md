# Photographic Print & Toning

Three original, math-driven toned monochrome looks. Inspired by historical photographic prints and darkroom toning, not physical process simulations.

| Look | Color direction | Good for |
| --- | --- | --- |
| [Cyanotype](cyanotype/) | Deep Prussian-blue shadows, pale blue midtones, ivory highlights | Botanicals, architecture, graphic shapes |
| [Platinum](platinum/) | Gentle warm-neutral grayscale, soft tonal separation | Portraits, fine-art landscapes, architecture |
| [Split Tone](split-tone/) | Cool slate shadows and warm ivory highlights | Twilight, portraits, editorial work |

Each LUT uses linear-light relative luminance, a controlled monotone tone curve and a smooth linear-light color ramp. See [color mathematics](COLOR_MATH.md), [validation](metrics.json) and [curated examples](../../examples/#photographic-print--toning).

Input/output: SDR sRGB, 33³ CUBE. All three remove original hue and saturation at 100%. Use as a starting point; correct exposure first, then refine locally. Author: [Aamir Khan (@iamaamir)](https://github.com/iamaamir).
