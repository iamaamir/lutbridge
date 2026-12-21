# Cross Process

An expressive color split with cool/magenta shadows and yellow-green highlights. A creative interpretation, not the response of a particular film or processing chemistry.

**[Download cross-process.cube](https://raw.githubusercontent.com/iamaamir/lutbridge/refs/heads/main/original/mobile/cross-process/cross-process.cube)**

## When to use or avoid

- **Use:** Creative travel and editorial scenes with mixed colors. Adds magenta-cool shadows and yellow-green highlights.
- **Avoid:** Natural skin tones, white interiors or product photography; the deliberate color cast can look unnatural.

## Curated photo examples

Two subjects selected to demonstrate this LUT. Source on the left, LUT at 100% on the right. Software-rendered in sRGB; no additional grading.

**Malapascua beach.** Cyan sea and green tropical foliage.

[![Cross Process before and after: Malapascua beach](../../../examples/cross-process/example-1.jpg)](../../../examples/cross-process/example-1.jpg)

Photo: [Vyacheslav Argenberg](https://commons.wikimedia.org/wiki/File:Malapascua_(island),_Tropical_beach,_Turquoise_water,_Philippines.jpg) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0). Resized and LUT applied; image adaptation under the same license.

**Burano, Italy.** Color shifts across contrasting painted buildings.

[![Cross Process before and after: Burano, Italy](../../../examples/cross-process/example-2.jpg)](../../../examples/cross-process/example-2.jpg)

Photo: [Jorge Franganillo](https://commons.wikimedia.org/wiki/File:Canal_and_colourful_houses_in_Burano_(50416720017).jpg) · [CC BY 2.0](https://creativecommons.org/licenses/by/2.0). Resized and LUT applied; image adaptation under the same license.

## Photo showcase

| Source | Cross Process at 100% |
| :---: | :---: |
| [![Source](../../../lightroom/comparison/showcases/beach.jpg)](../../../lightroom/comparison/showcases/beach.jpg) | [![Result](showcase.jpg)](showcase.jpg) |

[View the common orange-building comparison](comparison.jpg) · [All original looks and photo attribution](../)

## Color conversion

![8-bit sRGB input and output swatches](color-conversion.png)

Representative RGB input and output values, directly calculated by trilinear interpolation of the published CUBE and rounded to the nearest 8-bit code. Skin-like values are illustrative.

<details>
<summary>Numerical swatches</summary>

| Sample | Input RGB | Output RGB |
| --- | --- | --- |
| Black | 0, 0, 0 | 0, 0, 0 |
| Deep gray | 32, 32, 32 | 32, 25, 38 |
| Dark gray | 64, 64, 64 | 63, 56, 70 |
| Mid gray | 128, 128, 128 | 132, 137, 121 |
| Light gray | 192, 192, 192 | 199, 209, 178 |
| White | 255, 255, 255 | 255, 255, 255 |
| Red | 255, 0, 0 | 240, 59, 45 |
| Green | 0, 255, 0 | 85, 250, 78 |
| Blue | 0, 0, 255 | 16, 50, 224 |
| Cyan | 0, 255, 255 | 91, 251, 250 |
| Magenta | 255, 0, 255 | 243, 68, 241 |
| Yellow | 255, 255, 0 | 253, 254, 90 |
| Light skin-like | 215, 166, 131 | 215, 180, 120 |
| Deep skin-like | 96, 61, 43 | 92, 57, 56 |
| Foliage | 80, 120, 50 | 87, 121, 62 |
| Sky | 85, 155, 210 | 100, 165, 198 |

</details>

## Technical details

- 33³ CUBE, SDR sRGB (encoded), 35,937 entries.
- Mean absolute RGB interpolation error: 0.054 / 255 across 100,000 random RGB samples.
- 95th percentile absolute RGB interpolation error: 0.165 / 255.
- Worst sampled channel error: 1.200 / 255 across 136,097 test colors.
- All grid values within gamut; exact black and white endpoints.

[Mathematical design](../COLOR_MATH.md) · [Validation details](../validation/metrics.json)

Software-rendered comparison; no new Snapseed validation. This is an original global creative color transform, not a proprietary profile or physical film-process emulation.
