"""Generate static share pages and credited JPEGs from published LUT comparisons.

Run from the repository root: python docs/tests/generate-share-pages.py
Uses the existing Pillow authoring environment; the viewer has no dependencies.
"""
import argparse
from html import escape
from io import BytesIO
import json
from pathlib import Path
import re

from PIL import Image, ImageDraw, ImageFont

DOCS = Path(__file__).resolve().parents[1]
SITE = 'https://iamaamir.github.io/lutbridge/'
CATALOGUE = json.loads((DOCS / 'catalog.json').read_text())['luts']
CATEGORIES = {
    'all': ('All LUTs', 'Explore LUTBridge color and monochrome looks.', 'teal-orange-enhanced'),
    'mobile': ('Mobile LUTs', '11 original Core and Enhanced looks for mobile photography.', 'cinematic-night-enhanced'),
    'film': ('Film LUTs', '12 film-inspired color palettes for creative grading.', 'film-04'),
    'print': ('Photographic Print & Toning', 'Cyanotype, Platinum and Split Tone: three original toned monochrome looks.', 'cyanotype'),
    'mono': ('Monochrome LUTs', 'Silver Gelatin, optical filters and toned monochrome looks.', 'optical-red'),
}
OG_START = '<!-- Generated share metadata -->'
OG_END = '<!-- End generated share metadata -->'
CREDIT_START = '<!-- Generated share photo credit -->'
CREDIT_END = '<!-- End generated share photo credit -->'


def credit_for(sources, relative):
    matches = [block for block in sources.split('\n## ') if f']({relative})' in block]
    if len(matches) != 1:
        raise ValueError(f'Missing or ambiguous credit: {relative}')
    block = matches[0]
    author = re.search(r'^- Creator: (.+)$', block, re.M)[1]
    source = re.search(r'^- Source: \[.*\]\((https://.+)\)$', block, re.M)[1]
    license_name, license_url = re.search(r'^- License: \[(.+)\]\((https://.+)\)$', block, re.M).groups()
    return author, source, license_name, license_url


def photo_card(item, examples, sources):
    # Both published comparison templates contain equal-sized left/right photos.
    # Extract the already graded right-hand image, not a new creative grade.
    relative = item['id'] + '/example-1.jpg'
    author, source, license_name, license_url = credit_for(sources, relative)
    with Image.open(examples / relative) as comparison:
        margin, top, bottom = (12, 39, 33) if item['group'] == 'Enhanced' else (18, 42, 54)
        width, remainder = divmod(comparison.width - 3 * margin, 2)
        height = comparison.height - top - bottom
        if remainder or width < 300 or height < 300:
            raise ValueError(f'Unexpected comparison geometry: {relative}')
        photo = comparison.crop((width + 2 * margin, top, comparison.width - margin,
                                 top + height)).convert('RGB')
        profile = comparison.info.get('icc_profile')
    photo.thumbnail((880, 880), Image.Resampling.LANCZOS)
    # Keep the photo's proportions; a compact credit is baked into the image
    # because chat services can omit the description or image alt text.
    font = ImageFont.truetype('DejaVuSans.ttf', 15)
    caption = f'{author} · {license_name} · LUT applied'
    lines = ['']
    for word in caption.split():
        candidate = (lines[-1] + ' ' + word).strip()
        if font.getlength(candidate) > photo.width - 20 and lines[-1]:
            lines.append(word)
        else:
            lines[-1] = candidate
    card = Image.new('RGB', (photo.width, photo.height + 12 + 21 * len(lines)), '#f6f5f0')
    card.paste(photo)
    draw = ImageDraw.Draw(card)
    for index, line in enumerate(lines):
        draw.text((10, photo.height + 5 + index * 21), line, font=font, fill='#252525')
    target = DOCS / 'assets/share' / (item['id'] + '.jpg')
    target.parent.mkdir(parents=True, exist_ok=True)
    for quality in (85, 80, 75, 70, 65, 60):
        output = BytesIO()
        options = {'icc_profile': profile} if profile else {}
        card.save(output, format='JPEG', quality=quality, optimize=True, **options)
        data = output.getvalue()
        if len(data) <= 240_000:
            break
    else:
        raise ValueError(f'Preview exceeds the JPEG size budget: {relative}')
    return target, data, card.size, (author, source, license_name, license_url)


def strip_generated(html, start, end):
    return re.sub(r'(?m)^ *' + re.escape(start) + r'.*?' + re.escape(end) + r'\n',
                  '', html, flags=re.S)


def label(item):
    if item['group'] == 'Core':
        return item['name'] + ' · Core'
    if item['group'] == 'Enhanced':
        return item['name'].removesuffix(' Enhanced') + ' · Enhanced'
    return item['name']


def render(template, path, title, description, representative, card, item=None):
    _, _, (width, height), (author, source, license_name, license_url) = card
    image_url = SITE + 'assets/share/' + representative['id'] + '.jpg'
    canonical = SITE + path
    alt = f'{label(representative)} applied to a curated photograph. Photo: {author}, {license_name}.'
    metadata = {
        'og:type': 'website', 'og:site_name': 'LUTBridge',
        'og:title': title, 'og:description': description,
        'og:url': canonical, 'og:image': image_url, 'og:image:type': 'image/jpeg',
        'og:image:width': str(width), 'og:image:height': str(height), 'og:image:alt': alt,
    }
    tags = [OG_START, f'<link rel="canonical" href="{escape(canonical)}">']
    tags.extend(f'<meta property="{key}" content="{escape(value)}">' for key, value in metadata.items())
    tags.extend(['<meta name="twitter:card" content="summary_large_image">', OG_END])
    html = template.replace('</head>', '  ' + '\n  '.join(tags) + '\n</head>')
    html = re.sub(r'<title>.*?</title>', lambda _: '<title>' + escape(title) + '</title>', html)
    html = re.sub(r'<meta name="description" content="[^"]*">', lambda _:
                  f'<meta name="description" content="{escape(description)}">', html)
    photo_credit = (
        f'  {CREDIT_START}\n'
        f'      <p>Share preview: {escape(label(representative))} at 100% · '
        f'<a href="{escape(source)}">{escape(author)}</a> · '
        f'<a href="{escape(license_url)}">{escape(license_name)}</a>. '
        'Resized, LUT applied, and extracted from the published comparison; same photo license.</p>\n'
        f'      {CREDIT_END}\n'
    )
    html = html.replace('      <a href="https://github.com/iamaamir/lutbridge"', photo_credit +
                        '      <a href="https://github.com/iamaamir/lutbridge"', 1)
    if path:
        # Use the same viewer, rather than redirects or runtime-generated tags.
        html = html.replace('href="./', 'href="../../../').replace('src="./', 'src="../../../')
        if item:
            name = item['name'].removesuffix(' Enhanced')
            group = {'Film': 'Film-inspired', 'Optical': 'Optical filter', 'Print': 'Print & Toning'}.get(item['group'], item['group'])
            html = html.replace('id="look-name">Cinematic Night', f'id="look-name">{escape(name)}')
            html = html.replace('id="look-family">Enhanced', f'id="look-family">{escape(group)}')
            html = html.replace('Steel-blue twilight, richer amber lights · night streets.',
                                escape(item['description']))
    return html.encode('utf-8')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true', help='Check generated files without rewriting them.')
    args = parser.parse_args()
    examples = DOCS.parent / 'examples'
    sources = (examples / 'SOURCES.md').read_text()
    template = (DOCS / 'index.html').read_text()
    template = strip_generated(template, OG_START, OG_END)
    template = strip_generated(template, CREDIT_START, CREDIT_END)
    # Reset the root title and description when rebuilding from generated HTML.
    cards = {item['id']: photo_card(item, examples, sources) for item in CATALOGUE}
    files = {card[0]: card[1] for card in cards.values()}
    by_id = {item['id']: item for item in CATALOGUE}
    for item in CATALOGUE:
        path = 'share/lut/' + item['id'] + '/'
        files[DOCS / path / 'index.html'] = render(
            template, path, label(item) + ' | LUTBridge',
            item['description'] + ' Preview and download the free CUBE LUT.',
            item, cards[item['id']], item)
    for category, (name, description, rep) in CATEGORIES.items():
        path = 'share/category/' + category + '/'
        files[DOCS / path / 'index.html'] = render(template, path, name + ' | LUTBridge',
                                                  description, by_id[rep], cards[rep])
    rep = CATEGORIES['all'][2]
    files[DOCS / 'index.html'] = render(
        template, '', 'LUTBridge — Photo grading studio',
        'Preview LUTBridge color grades on your photos. Free, open source, private and entirely in your browser.',
        by_id[rep], cards[rep])
    for path, data in files.items():
        if args.check:
            if not path.is_file() or path.read_bytes() != data:
                raise SystemExit(f'Stale or missing: {path.relative_to(DOCS)}')
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
    print(f'{len(cards)} JPEGs, {len(CATALOGUE) + len(CATEGORIES)} share pages and root metadata ' +
          ('verified.' if args.check else 'generated.'))


if __name__ == '__main__':
    main()
