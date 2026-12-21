# Color mathematics

## Input/output and references

Both ends use encoded SDR sRGB with D65 white. This is an image-referred transform, not RAW development, log conversion, HDR tone mapping, exposure correction, local processing or camera calibration.

The implementation uses the standard sRGB transfer functions, linear-light sRGB/Rec.709 relative luminance weights, and the published [Oklab matrices](https://bottosson.github.io/posts/oklab/) with tiny coefficient-rounding normalization to make the neutral axis exact. The general idea of fixed-hue chroma reduction is discussed in [CSS Color 4 gamut mapping](https://www.w3.org/TR/css-color-4/#gamut-mapping) and [Ottosson's gamut clipping article](https://bottosson.github.io/posts/gamutclipping/). Our creative curves, constants, protection functions and their combination are original design choices, not a standard color appearance model or a commercial film emulation.

For encoded channel x in [0,1]:

- Decode: x/12.92 if x ≤ 0.04045; otherwise ((x+0.055)/1.055)^2.4.
- Encode linear channel v: 12.92v if v ≤ 0.0031308; otherwise 1.055v^(1/2.4) − 0.055.
- Linear luminance Y = 0.2126R + 0.7152G + 0.0722B.
- Oklab: transform linear RGB to LMS, take component-wise cube roots, then apply the Oklab opponent matrix. Exact coefficients are in [generate.py](generate.py).

## Shared creative functions

Define smoothstep s(a,b,x) = t²(3−2t), where t = clamp((x−a)/(b−a),0,1). 
For perceptual lightness L, our tone curve is

`T(L;k,u) = L + L(1−L)[k(L−0.5)+u]`

where k controls contrast and u shifts the midtones. The curve retains its black and white endpoints. For color looks, the change T−L is multiplied by s(0,0.25,room), where room is 1−max(encoded RGB) when the change is positive and min(encoded RGB) otherwise. This smoothly limits the lightness change near the relevant display-gamut boundary. For gray, monotonicity is also tested after CUBE interpolation.

Prior to Oklab conversion in the color looks, a blue-boundary protection mixture is used:

- Let b = s(0.05,0.22,B−max(R,G)) and d = 1−s(0.015,0.15,min(R,G)), using encoded RGB.
- In linear light, mix a fraction 0.065bd toward the equal-channel gray Y. This provides margin near the non-convex blue cusp of the gamut.

Given target Oklab (L,a,b), if the linear RGB output is outside sRGB, search for a chroma multiplier in [0,1] with 25 bisection iterations, retaining an in-gamut lower bound. Use (L,sa,sb), preserving the target hue and lightness at this step. This is a conservative bounded search, not a claim to find the global maximum feasible chroma along every ray. No per-channel clipping is used other than floating-point roundoff at encoding. Exact source black and white are preserved except for the intentional endpoint compression in Vintage Fade.

## Documentary

- Tone: k = 0.32, u = 0.035.
- Scale both Oklab chromatic coordinates by 0.93.
- Preserve the neutral axis. The small blue-boundary mixture is the shared exception to pure hue-preserving chroma scaling.

Intent: slight midtone lift and contrast, with reduced chroma to avoid amplifying already processed mobile colors.

## Portrait

- Define C = sqrt(a²+b²) and hue h = atan2(b,a).
- Color-selective weight w = exp(−0.5(d/27°)²) × s(0.015,0.055,C), where d is the signed shortest angular distance from hue 48°.
- Tone: k = −0.38, u = 0.08 + 0.035w.
- Chroma multiplier: 0.89 + 0.09w.
- Neutral axis is retained. No face or ethnicity detection, no skin smoothing; the hue weight is a color-space rule and affects any similar colored pixels.

Intent: lower contrast and lift midtones gently, with less desaturation of many common warm skin-like colors.

## Cinematic Night

- Tone: k = 0.48, u = 0.075.
- Chroma multiplier: 0.98 − 0.10s(0.10,0.27,C).
- Shadow weight q = s(0.02,0.18,L) × [1 − s(0.28,0.67,L)].
- Highlight weight p = s(0.40,0.75,L) × [1 − s(0.83,1.00,L)].
- Protection m = [1 − 0.85s(0.045,0.17,C)] × s(0,0.11,min(R,G,B)) × s(0,0.12,1−max(R,G,B)).
- Add m[q(−0.014,−0.022) + p(0.009,0.016)] to the Oklab chromatic coordinates.
- The deliberate cool-shadow and warm-highlight tint can color neutral grays, unlike Documentary and Portrait.

Intent: separate mixed warm and cool lighting without tinting absolute black or white, with moderated color changes at saturated light sources.

## Cinematic Night Enhanced

An independently designed artistic variant of Cinematic Night. It changes the tonal weighting, hue targets and selective light treatment rather than scaling the Core transform. See the [Enhanced design equations and validation](cinematic-night-enhanced/COLOR_MATH.md).

## Silver Gelatin

Compute linear-light luminance Y, take L = cube_root(Y), and apply T(L; 0.95, 0.03). Cube the resulting neutral lightness and encode it as equal sRGB channels. This is a digital print-inspired monochrome conversion, not a physical model of silver halide film, paper, grain or development. A global LUT cannot add grain or depend on location or neighboring pixels.

## Classic creative looks

These five original transforms interpret widely used photographic aesthetics. They do not model particular film stocks, proprietary presets or chemical processes.

Define D(h,t) as the shortest signed angular distance from target hue t. Let
w(h,t,σ) = exp((cos(D(h,t))−1)/σ²), with σ in radians. All functions below use the Oklab L, opponent vector v=(a,b), chroma C=|v| and hue h after the shared blue-boundary pre-mixture.

Common classic tint protection m = [1−0.85s(0.045,0.17,C)] × s(0,0.14,min(R,G,B)) × s(0,0.16,1−max(R,G,B)).
Shadow q = s(0.03,0.20,L) × [1−s(0.30,0.70,L)].
Highlight p = s(0.40,0.73,L) × [1−s(0.85,1.00,L)].
RGB bounds use the encoded source.

### Teal & Orange

- Tone k=0.60, u=0.035 (guarded).
- Cool weight c=w(h,240°,34°), warm weight w=w(h,50°,33°).
- Edge e=s(0,0.22,min(R,G,B)) × s(0,0.22,1−max(R,G,B)).
- Blend weights A=0.40ec and B=0.15ew. Unit vectors T and O point to 195° (teal) and 50° (orange).
- Opponent vector: (0.91−0.42c)[(1−A−B)v+C(AT+BO)] + m[q(−0.024,−0.012)+p(0.018,0.027)].
- The cool-side chroma reduction leaves room for hue movement rather than forcing saturated colors against the RGB boundary.

### Teal & Orange Enhanced

An independent design with a bounded blue-to-teal RGB channel mix, partial lightness compensation, selective warm enrichment and skin-like hue protection. See the [Enhanced color mathematics and validation](teal-orange-enhanced/COLOR_MATH.md).

### Bleach Bypass

- Tone k=0.96, u=0.005 (guarded).
- Opponent vector 0.53v, exact gray-axis behavior before sampling.
- The result is a low-chroma, higher-contrast digital look, not a physical retained-silver process.

### Cross Process

- Tone k=0.72, u=0.015 (guarded).
- Opponent vector 0.85v + m[q(0.018,−0.022)+p(−0.022,0.037)].
- Separate cool/magenta shadows from yellow-green highlights.

### Vintage Fade

- Tone k=−0.32, u=0.025 (guarded).
- Convert the resulting neutral lightness to encoded sRGB gray g, then compress it to (18+229g)/255. Decode and take the cube root to get the target Oklab L.
- Opponent vector 0.66s(0,0.13,max(R,G,B))v + m[q(−0.007,0.010)+p(0.009,0.022)].
- Source black and white are explicitly anchored at equal-channel 18/255 and 247/255. This intentional floor and ceiling are not clipping errors.

### Golden Hour

- Tone k=0.12, u=0.065 (guarded).
- Warmth z=s(0.16,0.48,L) × [1−s(0.80,1,L)].
- Opponent vector 0.96v + mz(0.014,0.034).
- Warm the middle and upper tonal range while leaving pure black and white neutral.

## Grid and verification

33³ uniformly spaced encoded sRGB samples, with red index varying fastest. Serialized values have eight decimal places. Independent trilinear interpolation is compared to the analytic function on the held-out and stress test sets; all nodes must be finite and in gamut, each look must meet its specified black/white endpoints, neutral lightness must increase monotonically, and monochrome results must have identical channels. See [metrics.json](validation/metrics.json) for RGB errors and Euclidean Oklab distance (ΔE_OK, not CIEDE2000). The test thresholds are engineering tolerances, not just-noticeable-difference or application compatibility claims.

Creative parameters are deliberately fixed. Use a native editor's LUT strength control to change intensity. The same LUT applied to other color spaces or in a different interpolation pipeline may not give the same result.
