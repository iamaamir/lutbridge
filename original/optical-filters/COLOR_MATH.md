# Optical filters: color mathematics

A physical optical filter modifies light before capture. In a simplified monochrome sensor model, its exposure-normalized response for spectral radiance E(λ), filter transmission T(λ) and sensor sensitivity S(λ) is proportional to the integral of E(λ)T(λ)S(λ) over wavelength. See [Finlayson and Zhu, Designing Color Filters That Make Cameras More Colorimetric](https://ieeexplore.ieee.org/ielx7/83/9263394/09266578.pdf) (physical filters modify the effective spectral sensitivity).

An already-rendered mobile sRGB pixel contains only three color components after camera processing. The original spectrum is not recoverable in general; [camera metamerism](https://doi.org/10.2352/CIC.2015.23.1.art00029) is one reason. Therefore the following is an original **RGB channel-response approximation**, not a spectrally calibrated simulation, physical transmission measurement, film stock match or reconstruction of the missing spectrum.

Traditional monochrome filters tend to increase the relative rendering brightness of colors similar to their passband, and reduce that of opposing colors. See [LEE Filters, black-and-white photography](https://www.lightq.cz/data/MMA/1783/f4812_1_100mm-System-Brochure.pdf#page=26).

## Digital response

For an encoded sRGB pixel (R,G,B), normalize to [0,1]. Decode each channel using the sRGB transfer function:

`D(x) = x/12.92` for x ≤ 0.04045; otherwise `D(x) = ((x+0.055)/1.055)^2.4`.

Calculate an exposure-normalized, filter-weighted linear RGB intensity:

`I = wR × D(R) + wG × D(G) + wB × D(B)`.

| Response | wR | wG | wB |
| --- | ---: | ---: | ---: |
| Neutral baseline (relative luminance) | 0.2126 | 0.7152 | 0.0722 |
| Red | 0.88 | 0.11 | 0.01 |
| Green | 0.10 | 0.85 | 0.05 |
| Blue | 0.03 | 0.17 | 0.80 |

The designed weights give strong but non-exclusive dominance to the selected channel; they are not percentages of wavelength transmission or standard Rec.709 luminance coefficients. All weights are positive and sum to one. Thus I is a convex combination of valid linear RGB components, remains within [0,1], and equals the input linear gray value when the three channels are equal. The neutral baseline uses the standard relative luminance coefficients, whereas the filters deliberately depart from them.

Re-encode the scalar I:

`E(I) = 12.92I` for I ≤ 0.0031308; otherwise `E(I) = 1.055 I^(1/2.4) − 0.055`.

Output the same encoded value in all channels: (E(I), E(I), E(I)).

The analytic tone response is identity on the neutral axis. No separate contrast curve, clipping, chroma, spatial processing or exposure correction is included. A colored lens filter's real light loss would require camera exposure compensation; these normalized RGB weights deliberately do not simulate absolute light loss.

## Serialization and numerical tests

The transform is sampled on 33³ equally spaced **encoded** sRGB grid points, with the red index varying fastest. The CUBE stores identical output R/G/B values to eight decimal places. The existing mobile generator's sRGB functions and CUBE reader/sampler are reused.

Test the parsed grid against the analytic function using a reproducible random set plus dark, light, gamut-face and neutral-ramp stress samples. Verify:
- every grid value is finite and in gamut;
- all three output channels match;
- black and white endpoints are exact;
- the sampled grid is monotonic on each input channel;
- the analytic neutral ramp is identity and its interpolated deviation is bounded;
- pure-primary responses confirm the intended red/green/blue channel ordering and weights.

The [metrics](validation/metrics.json) report error from LUT discretization, not similarity to a physical filter or accuracy in Snapseed. The [swatches](validation/swatches.json) use 8-bit rounded outputs; neutral B&W is the analytic reference without a LUT.

Apply directly to a **color** source. A photograph already converted to black and white has lost the hue-dependent information required for these filters. These transforms are intended for SDR sRGB, not RAW, log, HDR or arbitrary wide-gamut RGB.
