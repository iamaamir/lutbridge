# LUTBridge photo studio

Static, dependency-free GitHub Pages viewer. All application files are in `docs/`. No bundler, npm install, CDN libraries, backend, or photo upload.

## Publish

In repository **Settings → Pages → Build and deployment**, select **Deploy from a branch**, then **main** and **/docs**. Save. The intended URL is https://iamaamir.github.io/lutbridge/. GitHub Pages settings are separate from the source commit.

For a local preview, run from the repository root:

```sh
python -m http.server 8000 --directory docs
```

Open http://localhost:8000/. Internet access is needed to fetch the selected public LUT from raw.githubusercontent.com. All photos stay in browser memory. No external fonts or analytics.

## Color fidelity

- The catalogue pins the exact verified CUBE files to commit `b77dfd6c2d980c51563d51738095647eacef3dfb` and records their SHA-256 hashes. The application verifies bytes before parsing them. Downloads use the same verified bytes. No duplicate LUT files.
- The engine uses Float64 encoded SDR sRGB values, the same red-fast storage, eight trilinear weights and accumulation order as the repository Python `sample_cube`. Strength blends original with graded encoded RGB, followed by NumPy-compatible ties-to-even rounding to 8-bit. Alpha is preserved by the pixel transform.
- A Web Worker performs preview and export processing off the UI thread. Preview is limited to 1400 pixels on the long side. Export is a lossless PNG at the original dimensions up to 16 MP or 4096 pixels per side; larger photos are resized, and the output dimensions are shown. Metadata (including EXIF) is not retained.
- Same input RGB bytes produce the same output as the reference. Browser decoding, ICC conversion, resizing, transparency premultiplication and display profiles can differ from Python/Pillow or Snapseed. Use SDR sRGB JPEG, PNG or WebP. RAW, log and HDR are not supported. LUTs are creative color-grading foundations, not finished photos.
- Look thumbnails show the desert sample, not the user's imported photo.

## Validation

From the repository root with the existing Python/NumPy environment and Node installed:

```sh
python docs/tests/verify.py
```

This verifies all 26 LUT SHA-256 hashes, then compares the exact JavaScript engine against the existing Python reference using 136,097 normalized RGB samples per LUT and 16,648 RGBA pixels at strengths 0%, 37% and 100%. The test permits at most one 8-bit code value due to rounding; the recorded run had zero differences. The production worker was also exercised through Node’s native worker threads for both preview and export across 156 requests, with byte-identical results. See [validation results](tests/validation.json).

For real-device validation, open `tests/browser.html` under the hosted site and select **Run tests**. It fetches the 26 LUTs (about 31 MB), checks hashes, exercises both worker paths at the three strengths against independently generated Python fixtures, and checks an opaque sRGB canvas round trip. The browser-specific test is supplied for device validation; it does not establish Snapseed parity. The local test run did not have an executable browser. When adding or replacing LUTs, update the catalogue revision, paths, hashes, thumbnails and reference fixtures together.

## Sample photographs

All images are resized and converted to sRGB where needed. The thumbnail sprite uses the published LUTs at full strength applied to the desert sample.

- Desert dunes and thumbnail sprite: [Joseph Argus](https://commons.wikimedia.org/wiki/File:Sloping_Sand_(Unsplash).jpg), [CC0](https://creativecommons.org/publicdomain/zero/1.0/).
- Quebec at dusk: [Wilfredo Rodríguez (Wilfredor)](https://commons.wikimedia.org/wiki/File:Chateau_Frontenac_at_dusk_in_Quebec_City.jpg), [CC0](https://creativecommons.org/publicdomain/zero/1.0/).
- Orange building: Aamir Khan (@iamaamir), used with permission for the project; no separate reuse license is granted.

All visual comparisons use the existing CUBE files. No LUT values were modified.
