# LUTBridge photo studio

Static, dependency-free GitHub Pages viewer. All application files are in `docs/`. No bundler, npm install, CDN libraries, backend, or photo upload.

## Publish

In repository **Settings → Pages → Build and deployment**, select **Deploy from a branch**, then **main** and **/docs**. Save. The intended URL is https://iamaamir.github.io/lutbridge/. GitHub Pages settings are separate from the source commit. Increment the asset version query in the HTML when changing its associated CSS or JavaScript, so cached files from older deployments do not initialize the wrong layout.

For a local preview, run from the repository root:

```sh
python -m http.server 8000 --directory docs
```

Open http://localhost:8000/. Internet access is needed to fetch the selected public LUT from raw.githubusercontent.com. All photos stay in browser memory. No external fonts. Usage analytics is enabled only on the public production site, not local previews or embedded tests.

## Usage analytics

The public studio sends usage counts to [GoatCounter](https://lutbridge.goatcounter.com/) through its documented browser counting endpoint, with no third-party JavaScript, tracking cookies, credentials, referrer, query strings, photo content, filenames, or editing state. GoatCounter may derive aggregate metadata such as browser and coarse location from the request; see its [privacy policy](https://www.goatcounter.com/help/privacy). Turn off **Allow usage analytics** in **Photo details & about LUTBridge** or open **Usage analytics** in the footer. The preference is stored locally, and browser Do Not Track / Global Privacy Control signals take precedence. If storage is unavailable, analytics is off.

Pageviews use only known public share routes or the studio root. Events use fixed names and catalogue IDs:

| Event | Meaning |
| --- | --- |
| `lut-select/<id>` | Explicit selection of a LUT |
| `lut-preview/<id>` | First successful render after that explicit selection |
| `lut-download-click/<id>` | Click on a verified CUBE download link |
| `lut-share-click/<id>`, `category-share-click/<category>` | Share link activation |
| `category-opened/<category>` | Open or select a category |
| `photo-opened` | A local photo was decoded successfully |
| `photo-export-started/<id>` | A PNG download was initiated |

Default previews, changing intensity, and automatic sample changes do not inflate the selection/preview data. GoatCounter may deduplicate, filter or miss counts; blocked or opted-out requests are not measured. These are observed site interactions, not completed file downloads or Snapseed usage. Direct raw GitHub downloads are outside the viewer. No analytics failures are allowed to block editing.

Run `node --test docs/tests/analytics.test.mjs` for event validation, opt-out and failure-isolation checks.

## Share links

Use **Share look** below the thumbnail strip to send the selected LUT, or **Share category** in the look browser to send the current collection. On supported devices the native share menu opens; otherwise the link is copied, or displayed for manual copying.

- `https://iamaamir.github.io/lutbridge/share/lut/cinematic-night-enhanced/` opens that LUT on its recommended sample photograph.
- `https://iamaamir.github.io/lutbridge/share/category/film/` opens the Film category on the Original preview. The other category values are `all`, `mobile`, `print`, and `mono`.

Each new share link is a static HTML page with its own Open Graph title, description, canonical URL and JPEG example. Link-preview crawlers can read the metadata without JavaScript. Each LUT uses the graded photograph from its first curated example; categories use a representative LUT. The photos include creator and license credits, with source and license links in **Photo details & about LUTBridge**. The viewer starts on the corresponding recommended source photograph, then applies the unchanged LUT in the browser. Older query links (`?lut=...` and `?category=...`) still open the matching viewer state, but their social preview is generic. Messaging services control caching and presentation; the actual WhatsApp card may vary.

Links contain only the public LUT ID or category. Imported photos, filenames, intensity and other private editing state are not included. Unknown IDs and categories fall back to the default viewer.

## About this look

Expand **About this look** below the selected look's summary. Each LUT explains what it is, what visibly changes, when and why to use it, when to avoid it, and how the transform works. The technical link leads to the corresponding color mathematics or collection notes. The guide updates for each selection, including Original.

The **Print** category contains Cyanotype, Platinum and Split Tone. They remove original chroma at full strength and map linear-light luminance to original artistic tonal palettes. They also appear in **Mono**. These are starting points, not physical print simulations.

## Smart samples

- **Smart samples** (default): each of the 29 LUTs opens a curated ungraded source photograph from the examples gallery. Seventeen distinct sources are reused where appropriate. Original bypasses the LUT without switching the photo.
- **Keep photo:** freezes the current sample while browsing looks. Selecting one of the four fixed samples also freezes the photo. The before/after slider still compares the same source with the selected look.
- **Open photo:** imports a local file and immediately locks the photo against automatic switching, including while the image is decoding. Explicitly choosing Smart samples or another sample exits local-photo mode.

The expanded **Samples** menu exposes these controls. Only the current source and applicable thumbnail sheet are loaded. Smart sample photos and sprite JPEGs are at most 200 KB each. The viewer applies its LUT to the ungraded source; thumbnails are separate precomputed illustrations. The share card remains a credited, already-graded example. The sample manifest records the source, author, license, and file hashes.

To rebuild from the existing repository examples and verified LUT files:

```sh
python docs/tests/generate-smart-samples.py
python docs/tests/verify-smart-samples.py
```

Each photo is extracted from the ungraded left-hand panel of the published comparison, resized/recompressed, and kept under the original photo license. Thumbnail tiles are LUT-applied adaptations under the corresponding source licenses, as recorded in [samples.json](samples.json) and [photo sources](../examples/SOURCES.md). This uses existing Python/Pillow/NumPy authoring tools; the viewer remains dependency-free.

## Color fidelity

- The catalogue pins the exact verified CUBE files to commit `8a054b2ecc4e80c87b18e0f53102115674fb6bda` and records their SHA-256 hashes. The application verifies bytes before parsing them. Downloads use the same verified bytes. No duplicate LUT files.
- The engine uses Float64 encoded SDR sRGB values, the same red-fast storage, eight trilinear weights and accumulation order as the repository Python `sample_cube`. Strength blends original with graded encoded RGB, followed by NumPy-compatible ties-to-even rounding to 8-bit. Alpha is preserved by the pixel transform.
- A Web Worker performs preview and export processing off the UI thread. Preview is limited to 1400 pixels on the long side. Export is a lossless PNG at the original dimensions up to 16 MP or 4096 pixels per side; larger photos are resized, and the output dimensions are shown. Metadata (including EXIF) is not retained.
- Same input RGB bytes produce the same output as the reference. Browser decoding, ICC conversion, resizing, transparency premultiplication and display profiles can differ from Python/Pillow or Snapseed. Use SDR sRGB JPEG, PNG or WebP. RAW, log and HDR are not supported. LUTs are creative color-grading foundations, not finished photos.
- The viewer defaults to Quebec at dusk and Cinematic Night Enhanced, with intensity at 100%. Use the swipeable look strip or **Browse all** to select any of the 29 LUTs. Original bypasses the LUT entirely; CUBE download is disabled until a verified LUT is selected.
- Smart thumbnails use each look’s recommended photo. Fixed thumbnails apply every LUT to the same photo. Both are generated at full strength with the verified Python reference. Imported photos use the labeled night-street thumbnails to avoid fetching every LUT on mobile.

## Validation

From the repository root with the existing Python/NumPy environment and Node installed:

```sh
python docs/tests/verify.py
```

This verifies all 29 LUT SHA-256 hashes, then compares the exact JavaScript engine against the existing Python reference using 136,097 normalized RGB samples per LUT and 16,648 RGBA pixels at strengths 0%, 37% and 100%. The test permits at most one 8-bit code value due to rounding; the recorded run had zero differences. The production worker was also exercised through Node’s native worker threads for both preview and export across 174 LUT requests and two Original (no-LUT) requests, with byte-identical results. See [validation results](tests/validation.json).

For real-device validation, open `tests/browser.html` under the hosted site and select **Run tests**. It fetches the 29 LUTs (about 35 MB), checks hashes, exercises both worker paths at the three strengths against independently generated Python fixtures, and checks an opaque sRGB canvas round trip. The browser-specific test is supplied for device validation; it does not establish Snapseed parity. The local test run did not have an executable browser. Run `node --test docs/tests/links.test.mjs` to check share URL routing, privacy, native share and copy fallbacks. The interactive UI smoke test at `tests/ui.html` also checks per-look guidance, deep-link navigation and the mobile bottom sheet and fixed actions, desktop layout, filtering, Original mode, intensity reset, sample switching and verified download state. Regenerate the four thumbnail sprites with `python docs/tests/generate-thumbnails.py`. When adding or replacing LUTs, update the catalogue revision, paths, hashes, thumbnail indices and reference fixtures together.

Regenerate the static share pages and compressed preview JPEGs after changing the catalogue, curated examples, or viewer HTML:

```sh
python docs/tests/generate-share-pages.py
python docs/tests/generate-share-pages.py --check
python docs/tests/verify-share-pages.py
node --test docs/tests/links.test.mjs
```

The share generator uses the existing Pillow authoring environment and DejaVu Sans font. No runtime libraries or server are required. The 29 JPEGs are extracted from the already graded side of the published example comparisons and individually compressed to at most 240 KB. The generated pages use the same viewer code and static metadata; do not edit the generated pages by hand.

## Sample photographs

All images are resized and converted to sRGB where needed. The four thumbnail sprites use the published LUTs at full strength applied to their respective sample photos.

- Desert dunes: [Joseph Argus](https://commons.wikimedia.org/wiki/File:Sloping_Sand_(Unsplash).jpg), [CC0](https://creativecommons.org/publicdomain/zero/1.0/).
- Quebec at dusk: [Wilfredo Rodríguez (Wilfredor)](https://commons.wikimedia.org/wiki/File:Chateau_Frontenac_at_dusk_in_Quebec_City.jpg), [CC0](https://creativecommons.org/publicdomain/zero/1.0/).
- Night street and orange building: Aamir Khan (@iamaamir), used with permission for the project; no separate reuse license is granted.

All visual comparisons use the existing CUBE files. No LUT values were modified.

