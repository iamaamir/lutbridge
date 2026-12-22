# LUTBridge photo studio

Static, dependency-free GitHub Pages viewer. All application files are in `docs/`. No bundler, npm install, CDN libraries, backend, or photo upload.

## Publish

In repository **Settings → Pages → Build and deployment**, select **Deploy from a branch**, then **main** and **/docs**. Save. The intended URL is https://iamaamir.github.io/lutbridge/. GitHub Pages settings are separate from the source commit. Increment the asset version query in the HTML when changing its associated CSS or JavaScript, so cached files from older deployments do not initialize the wrong layout.

For a local preview, run from the repository root:

```sh
python -m http.server 8000 --directory docs
```

Open http://localhost:8000/. Internet access is needed to fetch the selected public LUT from raw.githubusercontent.com. All photos stay in browser memory. No external fonts or analytics.

## Share links

Use **Share look** below the thumbnail strip to send the selected LUT, or **Share category** in the look browser to send the current collection. On supported devices the native share menu opens; otherwise the link is copied, or displayed for manual copying.

- `https://iamaamir.github.io/lutbridge/share/lut/cinematic-night-enhanced/` opens that LUT on the default demo photo.
- `https://iamaamir.github.io/lutbridge/share/category/film/` opens the Film category on the Original preview. The other category values are `all`, `mobile`, and `mono`.

Each new share link is a static HTML page with its own Open Graph title, description, canonical URL and JPEG example. Link-preview crawlers can read the metadata without JavaScript. Each LUT uses the graded photograph from its first curated example; categories use a representative LUT. The photos include creator and license credits, with source and license links in **Photo details & about LUTBridge**. The viewer itself still starts with its default demo photograph. Older query links (`?lut=...` and `?category=...`) still open the matching viewer state, but their social preview is generic. Messaging services control caching and presentation; the actual WhatsApp card may vary.

Links contain only the public LUT ID or category. Imported photos, filenames, intensity and other private editing state are not included. Unknown IDs and categories fall back to the default viewer.

## Color fidelity

- The catalogue pins the exact verified CUBE files to commit `b77dfd6c2d980c51563d51738095647eacef3dfb` and records their SHA-256 hashes. The application verifies bytes before parsing them. Downloads use the same verified bytes. No duplicate LUT files.
- The engine uses Float64 encoded SDR sRGB values, the same red-fast storage, eight trilinear weights and accumulation order as the repository Python `sample_cube`. Strength blends original with graded encoded RGB, followed by NumPy-compatible ties-to-even rounding to 8-bit. Alpha is preserved by the pixel transform.
- A Web Worker performs preview and export processing off the UI thread. Preview is limited to 1400 pixels on the long side. Export is a lossless PNG at the original dimensions up to 16 MP or 4096 pixels per side; larger photos are resized, and the output dimensions are shown. Metadata (including EXIF) is not retained.
- Same input RGB bytes produce the same output as the reference. Browser decoding, ICC conversion, resizing, transparency premultiplication and display profiles can differ from Python/Pillow or Snapseed. Use SDR sRGB JPEG, PNG or WebP. RAW, log and HDR are not supported. LUTs are creative color-grading foundations, not finished photos.
- The viewer defaults to Night street and Cinematic Night Enhanced, with intensity at 100%. Use the swipeable look strip or **Browse all** to select any of the 26 LUTs. Original bypasses the LUT entirely; CUBE download is disabled until a verified LUT is selected.
- Thumbnails are generated at full strength from the matching demo photograph using the Python reference and verified CUBE files. Imported photos use the clearly labeled night-street sample thumbnails to avoid fetching all LUTs on mobile.

## Validation

From the repository root with the existing Python/NumPy environment and Node installed:

```sh
python docs/tests/verify.py
```

This verifies all 26 LUT SHA-256 hashes, then compares the exact JavaScript engine against the existing Python reference using 136,097 normalized RGB samples per LUT and 16,648 RGBA pixels at strengths 0%, 37% and 100%. The test permits at most one 8-bit code value due to rounding; the recorded run had zero differences. The production worker was also exercised through Node’s native worker threads for both preview and export across 156 LUT requests and two Original (no-LUT) requests, with byte-identical results. See [validation results](tests/validation.json).

For real-device validation, open `tests/browser.html` under the hosted site and select **Run tests**. It fetches the 26 LUTs (about 31 MB), checks hashes, exercises both worker paths at the three strengths against independently generated Python fixtures, and checks an opaque sRGB canvas round trip. The browser-specific test is supplied for device validation; it does not establish Snapseed parity. The local test run did not have an executable browser. Run `node --test docs/tests/links.test.mjs` to check share URL routing, privacy, native share and copy fallbacks. The interactive UI smoke test at `tests/ui.html` also checks deep-link navigation and the mobile bottom sheet and fixed actions, desktop layout, filtering, Original mode, intensity reset, sample switching and verified download state. Regenerate the four thumbnail sprites with `python docs/tests/generate-thumbnails.py`. When adding or replacing LUTs, update the catalogue revision, paths, hashes, thumbnail indices and reference fixtures together.

Regenerate the static share pages and compressed preview JPEGs after changing the catalogue, curated examples, or viewer HTML:

```sh
python docs/tests/generate-share-pages.py
python docs/tests/generate-share-pages.py --check
python docs/tests/verify-share-pages.py
node --test docs/tests/links.test.mjs
```

The share generator uses the existing Pillow authoring environment and DejaVu Sans font. No runtime libraries or server are required. The 26 JPEGs are extracted from the already graded side of the published example comparisons and individually compressed to at most 240 KB. The generated pages use the same viewer code and static metadata; do not edit the generated pages by hand.

## Sample photographs

All images are resized and converted to sRGB where needed. The four thumbnail sprites use the published LUTs at full strength applied to their respective sample photos.

- Desert dunes: [Joseph Argus](https://commons.wikimedia.org/wiki/File:Sloping_Sand_(Unsplash).jpg), [CC0](https://creativecommons.org/publicdomain/zero/1.0/).
- Quebec at dusk: [Wilfredo Rodríguez (Wilfredor)](https://commons.wikimedia.org/wiki/File:Chateau_Frontenac_at_dusk_in_Quebec_City.jpg), [CC0](https://creativecommons.org/publicdomain/zero/1.0/).
- Night street and orange building: Aamir Khan (@iamaamir), used with permission for the project; no separate reuse license is granted.

All visual comparisons use the existing CUBE files. No LUT values were modified.

