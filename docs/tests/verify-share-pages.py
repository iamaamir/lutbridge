"""Verify static link previews without running JavaScript."""
from html.parser import HTMLParser
import json
from pathlib import Path
from urllib.parse import urljoin

from PIL import Image

DOCS = Path(__file__).resolve().parents[1]
SITE = 'https://iamaamir.github.io/lutbridge/'


class Metadata(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.head = False
        self.tags = {}
        self.canonical = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'head':
            self.head = True
        if self.head and tag == 'meta' and attrs.get('property', '').startswith('og:'):
            assert attrs['property'] not in self.tags, attrs
            self.tags[attrs['property']] = attrs['content']
        if self.head and tag == 'link' and attrs.get('rel') == 'canonical':
            self.canonical = attrs['href']

    def handle_endtag(self, tag):
        if tag == 'head':
            self.head = False


catalog = json.loads((DOCS / 'catalog.json').read_text())['luts']
routes = [('share/lut/' + item['id'] + '/', item['id']) for item in catalog]
routes += [('share/category/' + key + '/', None) for key in ('all', 'mobile', 'film', 'print', 'mono')]
routes += [('', None)]
titles, images, urls = set(), set(), set()
for route, lut in routes:
    parser = Metadata()
    parser.feed((DOCS / route / 'index.html').read_text())
    tags = parser.tags
    url = SITE + route
    assert tags['og:url'] == parser.canonical == url
    assert url not in urls
    urls.add(url)
    assert tags['og:title'] and tags['og:title'] not in titles
    titles.add(tags['og:title'])
    assert tags['og:description'] and tags['og:site_name'] == 'LUTBridge'
    image = tags['og:image']
    assert image.startswith(SITE + 'assets/share/') and tags['og:image:type'] == 'image/jpeg'
    if lut:
        assert image == SITE + 'assets/share/' + lut + '.jpg'
        assert image not in images
        images.add(image)
    file = DOCS / image.removeprefix(SITE)
    assert file.stat().st_size <= 240_000
    with Image.open(file) as picture:
        picture.load()
        assert picture.format == 'JPEG'
        assert picture.size == (int(tags['og:image:width']), int(tags['og:image:height']))
        assert min(picture.size) >= 300
    assert 'Photo:' in tags['og:image:alt']
    html = (DOCS / route / 'index.html').read_text()
    prefix = '../../../' if route else './'
    assert urljoin(url, prefix + 'app.mjs?v=8') == SITE + 'app.mjs?v=8'
    assert 'src="' + prefix + 'app.mjs?v=8"' in html
    assert 'Share preview:' in html and 'same photo license' in html
assert len(images) == len(catalog) == 29
assert len(titles) == len(urls) == 35
print('PASS: 34 static share pages and root metadata, 29 unique credited JPEGs.')
