# Teal & Orange Enhanced — color mathematics

Encoded SDR sRGB input and output. See [shared mathematics](../COLOR_MATH.md) for transfer functions, Oklab conversion, smoothstep, hue weighting and fixed-hue chroma reduction.

The artistic target is a complementary teal and amber palette, with richer cool colors than Core, selective warm enrichment, and cleaner highlights. The transform is not a calibrated film simulation.

## Transform

Let r, g, b be encoded sRGB channels, S smoothstep, and Q = (b−g)S(0,0.24,b−g)S(0,0.50,b−r). First apply the following bounded channel mix:

- r' = r
- g' = g + 0.49Q
- b' = b − 0.21Q

Both altered channels are convex combinations of g and b. This moves blue toward teal continuously even at saturated blue boundaries rather than allowing the hue rotation to disappear at the sRGB faces. Earlier designs introduced abrupt sky color changes; this mapping was selected after visual and numerical tests.

Decode the mixed RGB and use the shared blue-boundary pre-mixture with coefficient 0.10. Convert to Oklab and anchor exact neutral inputs at zero chroma.

Let L, v=(a,b), C=|v| and h be the resulting Oklab lightness, opponent vector, chroma and hue. Let H(t,w)=exp((cos(D(h,t))−1)/w²), where D is the shortest angular distance and w is in radians.

- Hue weights: cool (220°,60°), warm (58°,40°), green (145°,34°) and skin-like (47°,26°). Confidence, skin-like protection, tone windows and edge weights use smoothstep as defined in the generator.
- Base lightness delta T(L;0.86,0.018)−L. Subtract up to 0.030 from cool ambient tones. Compensate for 43% of the lightness change introduced by crossfeed, smoothly weighted by the original blue excess and blue-color confidence. Add up to 0.035 to existing warm tones with skin-like protection. Apply a soft shoulder −0.10L(1−L)S(0.62,0.97,L). Multiply the combined delta by S(0,0.24,room) where room is the relevant mixed-RGB boundary distance.
- Chroma multiplier starts at 0.98, with selective cool reduction of up to 0.07 and green reduction of up to 0.15. Warm enrichment up to 0.08 is selectively reduced in skin-like hues.
- Add 0.026(−0.96,−0.28) to the opponent vector, weighted by low-to-mid lightness, RGB edge room, chroma and skin-like protection. The shade window is S(0.09,0.25,L)[1−S(0.43,0.73,L)].
- Selectively enrich existing warm hues with (0.019,0.026), with smooth lightness, edge, hue, chroma and skin-like gates. No global orange highlight tint.

Map any remaining out-of-gamut colors with the shared bounded fixed-hue chroma reducer, encode to sRGB and explicitly preserve exact input black and white. The [generator](generate_enhanced.py) is the executable definition of all coefficients. All 35,937 table entries are identical to the visually approved Ember candidate.

## Reproduce and validate

With Python and NumPy installed (see the [mobile collection](../README.md)), run from this folder:

```sh
python generate_enhanced.py
python validate.py
```

The validator compares trilinear interpolation against the defining transform for 100,000 seeded random colors and 36,097 stress colors. Gates: held-out RGB p95 < 0.5 code values, all-sample RGB maximum < 5 code values, held-out Oklab p95 < 0.001, all-sample Oklab maximum < 0.01, monotonic gray lightness, valid gamut nodes and exact endpoints. All pass. [Metrics](metrics.json).

These are interpolation and tonal-behavior tests, not proof of aesthetic quality or verified Snapseed compatibility. A global 3D LUT cannot add grain, halation or local exposure correction.
