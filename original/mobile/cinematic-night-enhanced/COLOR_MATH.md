# Cinematic Night Enhanced — color mathematics

Encoded SDR sRGB input and output. See [shared mathematics](../COLOR_MATH.md) for sRGB transfer functions, Oklab conversion, smoothstep, hue weighting and fixed-hue chroma reduction.

The artistic target is steel-blue ambient light, clean near-black tones and existing warm practical lights, without a global orange tint or strong teal cast. It is not a calibrated film simulation.

## Transform

Let L, v=(a,b), C=|v| and h be the Oklab lightness, chromatic vector, chroma and hue. Let S denote smoothstep and H(t,w)=exp((cos(D(h,t))−1)/w²), where D is the shortest angular hue distance and w is expressed in radians.

1. Decode sRGB. Use the shared blue-boundary pre-mixture with a coefficient of 0.10 instead of 0.065, then convert to Oklab. Set exactly neutral input's chromatic coordinates to zero.
2. Define hue weights for cool (255°,49°), green (145°,34°), warm (65°,39°) and skin-like (48°,25°). The latter is chroma-gated and is not face detection. Use smooth chroma gates to limit selective adjustments near neutral and highly saturated colors.
3. Set the base lightness difference to T(L;0.90,−0.035)−L. Add a gentle highlight shoulder −0.19 L(1−L)S(0.65,0.96,L). Add up to 0.035 to existing warm mid-to-high tones, and subtract up to 0.075 from cool ambient tones, with the smooth hue, chroma, tonal and gamut-room weights in the generator.
4. Scale chroma with mild global and green-selective reduction. Smoothly mix existing cool colors toward 253° and existing warm colors toward 63°. Weight the blend by input hue, chroma, lightness and distance from the RGB cube boundary.
5. Introduce a low-to-mid lightness tint of (−0.008,−0.033) in Oklab opponent coordinates, smoothly attenuated by chroma and skin-like color weights. The tonal window S(0.15,0.32,L)[1−S(0.46,0.72,L)] leaves near-black and bright tones outside the tint window. Selectively enrich existing warm lights with (0.012,0.020), gated by hue, chroma and tonal range.
6. Apply the shared gamut mapper and encode to sRGB. Exact input black and white remain exact.

The [generator](generate_enhanced.py) is the executable definition of every gate and coefficient. All 35,937 table entries are identical to the visually approved Blue Hour candidate. The table is not a blend with Core.

## Reproduce and validate

With Python and NumPy installed (see the [mobile collection](../README.md)), run from this folder:

```sh
python generate_enhanced.py
python validate.py
```

The validator independently compares trilinear interpolation against the defining transform for 100,000 seeded random colors and 36,097 stress colors. Gates: held-out RGB p95 < 0.5 code values, all-sample RGB maximum < 5 code values, held-out Oklab p95 < 0.001, all-sample Oklab maximum < 0.01, monotonic gray lightness, valid gamut nodes and exact endpoints. All pass. [Metrics](metrics.json).

These are interpolation and tonal-behavior tests, not a claim of aesthetic accuracy, perceptual invisibility, or verified Snapseed compatibility. A 3D LUT cannot apply local exposure corrections, grain or halation.
