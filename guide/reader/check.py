"""Verify the static editions, including translated pages opened from disk."""
from collections import Counter
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[2]
PAGES = [Path('index.html'), *sorted(Path('guide').glob('*.html'))]


def load(path):
    return BeautifulSoup(path.read_text(encoding='utf-8'), 'html.parser')


def verify():
    pages = {(ROOT / lang / name): load(ROOT / lang / name)
             for name in PAGES for lang in ('', 'en')}
    ids = {p: [e['id'] for e in doc.select('[id]')] for p, doc in pages.items()}
    local = external = 0
    for name in PAGES:
        ru, en = ROOT / name, ROOT / 'en' / name
        assert ids[ru] == ids[en], f'Different anchors: {name}'
        assert len(set(ids[ru])) == len(ids[ru]), f'Duplicate anchor: {name}'
        for selector in ('figure', 'table', 'tr', 'details.evidence'):
            assert len(pages[ru].select(selector)) == len(pages[en].select(selector)), (name, selector)
        assert not re.search('[а-яё]', pages[en].get_text(), re.I), f'Untranslated text: {name}'
        references = []
        for path, other, lang in [(ru, en, 'ru'), (en, ru, 'en')]:
            doc = pages[path]
            assert doc.html['lang'] == lang, path
            switch = doc.select_one('.languages a')
            assert (path.parent / switch['href']).resolve() == other, path
            assert switch['hreflang'] == pages[other].html['lang'], path
            assert {a['hreflang'] for a in doc.select('link[rel=alternate]')} == {'ru', 'en'}, path
            refs = []
            for node in doc.select('[href],[src],[srcset]'):
                url = node.get('href') or node.get('src') or node.get('srcset')
                parts = urlsplit(url)
                if parts.scheme:
                    if node.name == 'a':
                        refs.append(url)
                        external += 1
                    continue
                target = (path.parent / unquote(parts.path)).resolve() if parts.path else path
                assert target.is_file() and target.is_relative_to(ROOT), (path, url)
                if parts.fragment:
                    assert parts.fragment in ids[target], (path, url)
                if target in pages and node is not switch:
                    assert pages[target].html['lang'] == lang, (path, url)
                local += 1
            references.append(Counter(refs))
        assert references[0] == references[1], f'Different source links: {name}'
    print(f'{len(pages)} pages, {local} local links, {external // 2} matching external references per edition')


if __name__ == '__main__':
    verify()
