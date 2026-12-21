# LUTBridge

Creative CUBE LUTs for mobile photo editing in Snapseed and other compatible editors.

LUTBridge author: [Aamir Khan (@iamaamir)](https://github.com/iamaamir).

- [Original mobile photography collection](original/mobile/) — eleven reproducible, mathematically defined SDR sRGB looks (nine Core and two Enhanced).
- [Monochrome optical-filter collection](original/optical-filters/) — three linear-light digital channel-response approximations (red, green and blue).
- [Lightroom-inspired collection](lightroom/) — 12 independently generated approximations of rendered colors, with the collection's own technical notes and limitations.

**[Browse curated before-and-after photo examples and direct CUBE downloads for all 26 LUTs](examples/).**

## Design philosophy

**A mathematically accurate LUT is not necessarily a visually compelling LUT.**

Color mathematics defines a predictable transformation. Photography and artistic judgment determine whether that transformation suits an image. We evaluate both, rather than treating numerical accuracy as a measure of visual quality.

- **Core** — the existing original mobile LUTs: restrained, mathematically defined looks designed as practical editing starting points.
- **Enhanced** — the artistic design direction for independently designed artistic grades with a distinct palette, tonal response and color separation. These are not simply stronger Core LUTs. Candidates are reviewed against Core on real photographs before publication.
- **Optical** — digital monochrome approximations using defined linear-light RGB channel weights; no claim of a particular physical filter's spectral response.

### Color mathematics and validation

The original color LUTs work in SDR sRGB. Some looks first apply a bounded encoded-RGB channel mix. They decode to linear-light RGB, use Oklab for perceptual lightness, chroma and hue adjustments, compress out-of-gamut colors, then encode back to sRGB. Monochrome looks use linear-light channel weighting. The transforms are sampled into 33³ CUBE files with red-fast ordering.

Numerical validation compares the serialized LUT's trilinear interpolation against its defining transform on held-out and stress-test colors. It checks interpolation error, gamut bounds and tonal behavior. It is not proof of aesthetic quality, physical film matching, or identical rendering in every editor. The film-inspired collection instead reports its measured chart-fit results and their limitations.

- [Original mobile color mathematics](original/mobile/COLOR_MATH.md) and [validation results](original/mobile/validation/metrics.json)
- [Optical-filter color mathematics](original/optical-filters/COLOR_MATH.md) and [validation results](original/optical-filters/validation/metrics.json)

Enhanced development uses the same mathematical discipline, with visual comparison against real photographs as an additional acceptance criterion. [Cinematic Night Enhanced](original/mobile/cinematic-night-enhanced/) is the first release: a distinct steel-blue and amber palette, independently designed rather than a strength increase of [Cinematic Night](original/mobile/cinematic-night/). [Teal & Orange Enhanced](original/mobile/teal-orange-enhanced/) adds richer teal blues and selective warm tones while protecting skin-like hues. Both original Core looks remain available.
