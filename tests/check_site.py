"""Check local links and fragment IDs after the Jekyll build."""
from html.parser import HTMLParser
from pathlib import Path
import sys
from urllib.parse import unquote, urljoin, urlsplit


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path
        self.ids = set()
        self.links = set()
        self.feed(path.read_text())

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            if attrs['id'] in self.ids:
                errors.add(f'{self.path}: duplicate #{attrs["id"]}')
            self.ids.add(attrs['id'])
        for key in ('href', 'src'):
            if attrs.get(key):
                self.links.add(attrs[key])


root = Path(sys.argv[1])
base = sys.argv[2].rstrip('/')
errors = set()
pages = {}
for path in root.rglob('*.html'):
    pages[path] = Page(path)
for path, page in pages.items():
    for link in page.links:
        url = urlsplit(urljoin(f'{base}/{path.relative_to(root)}', link))
        if url.scheme or url.netloc:
            continue
        if base and not url.path.startswith(base + '/'):
            errors.add(f'{path.relative_to(root)}: missing base path in {link}')
            continue
        target = root / unquote(url.path).removeprefix(base).lstrip('/')
        if target.is_dir():
            target /= 'index.html'
        if not target.exists() or (url.fragment and target in pages and unquote(url.fragment) not in pages[target].ids):
            errors.add(f'{path.relative_to(root)}: {link}')
print(f'Checked {len(pages)} pages, {len(errors)} errors')
if errors:
    sys.exit('\n'.join(sorted(errors)))
