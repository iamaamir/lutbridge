# LUTBridge

Mathematics-driven CUBE LUTs for mobile photo editing in Snapseed and other compatible editors.

**LUTBridge LUTs are starting points for color grading, not one-click finished photographs.** They establish a predictable color palette and tonal direction. The photographer remains responsible for adapting the look to each image.

LUTBridge author: [Aamir Khan (@iamaamir)](https://github.com/iamaamir).

- [Original mobile photography collection](original/mobile/) — eleven reproducible, mathematically defined SDR sRGB looks (nine Core and two Enhanced).
- [Monochrome optical-filter collection](original/optical-filters/) — three linear-light digital channel-response approximations (red, green and blue).
- [Photographic Print & Toning](original/print-toning/) — three original toned monochrome looks: Cyanotype, Platinum and Split Tone.
- [Lightroom-inspired collection](lightroom/) — 12 independently generated approximations of rendered colors, with the collection's own technical notes and limitations.

**[Browse curated before-and-after photo examples and direct CUBE downloads for all 29 LUTs](examples/).**

**Browser studio:** [Preview LUTBridge locally or host the studio on GitHub Pages](docs/README.md). Dependency-free, private photo processing, with numerical parity tests against the Python reference. Each look has an expandable **About this look** guide to help you choose and understand it. The public viewer has optional [usage analytics](docs/README.md#usage-analytics); photos and filenames never leave the device.

## How to use LUTBridge

**Correct before the LUT. Grade with the LUT. Refine after the LUT.**

1. **Correct:** Establish appropriate exposure, white balance and shadow/highlight detail on a correctly prepared image. Follow the collection's input color-space requirements.
2. **Grade:** Apply a LUT to establish the creative color palette or monochrome tonal response. Adjust strength if needed.
3. **Refine:** Make photo-specific changes to curves, local contrast, selective colors, dodge and burn, and finishing effects.

Core LUTs provide a restrained, flexible foundation. Enhanced LUTs provide a more defined artistic direction. Both are intended as starting points for the color grade, not replacements for image-specific editing.

A LUT is a fixed, global color transformation. It does not understand composition, subject, lighting or the intent of a photograph. The same LUT can suit one image and need substantial refinement on another. The examples demonstrate the color transformation, not a guarantee of a finished result.

## Design philosophy

**A mathematically accurate LUT is not necessarily a visually compelling LUT.**

Color mathematics defines a predictable transformation. Photography and artistic judgment determine whether that transformation suits an image. We evaluate both, rather than treating numerical accuracy as a measure of visual quality.

- **Core** — the existing original mobile LUTs: restrained, mathematically defined looks designed as practical editing starting points.
- **Enhanced** — the artistic design direction for independently designed artistic grades with a distinct palette, tonal response and color separation. These are not simply stronger Core LUTs. Candidates are reviewed against Core on real photographs before publication.
- **Optical** — digital monochrome approximations using defined linear-light RGB channel weights; no claim of a particular physical filter's spectral response.

- **Print & Toning** — linear-light luminance and smooth, monotone artistic palettes inspired by historic prints.

### Color mathematics and validation

The original color LUTs work in SDR sRGB. Some looks first apply a bounded encoded-RGB channel mix. They decode to linear-light RGB, use Oklab for perceptual lightness, chroma and hue adjustments, compress out-of-gamut colors, then encode back to sRGB. Monochrome looks use linear-light channel weighting. The transforms are sampled into 33³ CUBE files with red-fast ordering.

Numerical validation compares the serialized LUT's trilinear interpolation against its defining transform on held-out and stress-test colors. It checks interpolation error, gamut bounds and tonal behavior. It is not proof of aesthetic quality, physical film matching, or identical rendering in every editor. The film-inspired collection instead reports its measured chart-fit results and their limitations.

- [Original mobile color mathematics](original/mobile/COLOR_MATH.md) and [validation results](original/mobile/validation/metrics.json)
- [Optical-filter color mathematics](original/optical-filters/COLOR_MATH.md) and [validation results](original/optical-filters/validation/metrics.json)

- [Print & Toning color mathematics](original/print-toning/COLOR_MATH.md) and [validation results](original/print-toning/metrics.json)

Enhanced development uses the same mathematical discipline, with visual comparison against real photographs as an additional acceptance criterion. [Cinematic Night Enhanced](original/mobile/cinematic-night-enhanced/) is the first release: a distinct steel-blue and amber palette, independently designed rather than a strength increase of [Cinematic Night](original/mobile/cinematic-night/). [Teal & Orange Enhanced](original/mobile/teal-orange-enhanced/) adds richer teal blues and selective warm tones while protecting skin-like hues. Both original Core looks remain available.

