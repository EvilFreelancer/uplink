"""Build static reading pages from the editorial text and the detailed guide."""
from collections import Counter
from html import escape
from pathlib import Path
import re

from bs4 import BeautifulSoup
import markdown

ROOT = Path(__file__).resolve().parents[1]
CHAPTERS = sorted(ROOT.glob('[0-9][0-9]-*.md'))
EXTRAS = {'days': ('09', 1), 'outcomes': ('12', 0)}


def parse(path):
    source = path.read_text(encoding='utf-8')
    html = markdown.markdown(source, extensions=['tables', 'fenced_code'])
    return BeautifulSoup(html, 'html.parser')


def sections(doc):
    parts = [[]]
    for node in doc.find_all(recursive=False):
        if node.name == 'h2':
            parts.append([])
        elif node.name != 'h1':
            parts[-1].append(str(node))
    return ['\n'.join(part) for part in parts]


def prepare(doc):
    for a in doc.select('a[href]'):
        url = a['href']
        if re.fullmatch(r'\d\d-[\w-]+\.md', url):
            a['href'] = url[:-3] + '.html'
        elif url == 'README.md':
            a['href'] = 'index.html'
        elif url.startswith('archive/run/') and '#' in url:
            a['href'] = re.sub(r'archive/run/(\w+)\.tsv(#L\d+).*', r'\1.html\2', url)
        if re.search(r'\.\w+:\d+', a.get_text()):
            a['class'] = 'ref'
    for table in doc.select('table'):
        labels = [th.get_text() for th in table.select('th')]
        for row in table.select('tbody tr'):
            for label, cell in zip(labels, row.select('td')):
                cell['data-label'] = label
        table.wrap(doc.new_tag('div', attrs={'class': 'sc'}))


def pictures(doc):
    result = {}
    for img in doc.select('img'):
        key = Path(img.parent.get('href', img['src'])).stem
        if key == 'market':
            result[key] = ('<figure class="quotes"><picture><source media="(max-width:640px)" '
                           f'srcset="market-small.svg">{img}</picture><figcaption>Цена за акцию в кредитах, '
                           '24 марта - 24 июля. Пунктир отмечает день выхода статьи.</figcaption></figure>')
            img.parent.decompose()
            continue
        para = img.parent.parent
        caption = para.find_next_sibling()
        assert caption.name == 'p' and caption.em, key
        img['loading'] = 'lazy'
        result[key] = f'<figure>{img.parent}<figcaption>{caption.decode_contents()}</figcaption></figure>'
        caption.decompose()
        para.decompose()
    return result


def evidence(html, section):
    if not html.strip():
        return ''
    return (f'<details class="evidence" id="code-{section}"><summary><span aria-hidden="true">&lt;/&gt;</span> '
            f'Код и источники</summary>\n<div class="notes">{html}</div>\n</details>')


def header():
    return '''<header class="reader-bar"><div class="reader-wrap">
<a class="logo" href="../index.html"><img src="../assets/mark.svg" alt="" width="37" height="36"><img src="../assets/title.svg" width="107" height="20" alt="Uplink"></a>
<nav aria-label="Разделы сайта"><a href="index.html">Энциклопедия</a><a href="02-story.html">Сюжет</a><a href="09-observation.html">120 суток</a><a href="12-playthrough.html">Дневник</a><a href="screenshots.html">Снимки</a></nav>
<a class="source-link" href="../index.html#code">&lt;/&gt; Код</a>
<button type="button" class="menu-button" aria-expanded="false" aria-label="Меню" hidden>☰</button>
</div></header>'''


def head(title, desc, filename):
    title, desc = escape(title), escape(desc)
    return f'''<!doctype html>
<html lang="ru"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Uplink</title>
<meta name="description" content="{desc}"><meta property="og:description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:type" content="article">
<meta property="og:image" content="https://evilfreelancer.github.io/uplink/assets/cover.jpg">
<meta property="og:url" content="https://evilfreelancer.github.io/uplink/guide/{filename}">
<meta name="twitter:card" content="summary_large_image"><link rel="icon" href="../assets/mark.svg">
<link rel="stylesheet" href="style.css"><link rel="stylesheet" href="screens.css">
<script defer src="reader.js"></script><script defer src="screens.js"></script>
</head><body>{header()}'''


def render(path, index):
    number = path.name[:2]
    reader = parse(ROOT / 'reader' / f'{number}.md')
    for a in reader.select('a[href^="../"]'):
        target = a['href'][3:]
        if not (ROOT / target.split('#')[0]).is_file():
            raise ValueError(f'Unknown chapter link in {number}: {target}')
        a['href'] = target
    original = parse(path)
    prepare(original)
    items = pictures(original)
    for key, (chapter, position) in EXTRAS.items():
        if number == chapter:
            table = BeautifulSoup(str(original.select('table')[position]), 'html.parser')
            for link in table.select('a'):
                link.unwrap()
            items[key] = f'<div class="sc">{table}</div>'
    main, notes = sections(reader), sections(original)
    assert len(main) == len(notes), number
    title = reader.h1.get_text()
    headings = [escape(h.get_text()) for h in reader.select('h2')]
    links = ''.join(f'<a href="#s{i}">{h}</a>' for i, h in enumerate(headings))
    warning = ' · Спойлеры' if number in ('02', '06', '07', '08', '09', '10', '12') else ''
    html = [head(title, reader.p.get_text()[:250], path.with_suffix('.html').name),
            f'<main><div class="chapter"><a href="index.html">Энциклопедия</a> / Глава {number} из 12{warning}</div>',
            f'<h1>{escape(title)}</h1>', main[0],
            f'<details class="toc"><summary>На этой странице</summary>{links}</details>']
    if number == '02':
        html.append('<div class="routes"><a href="#s4">Arunmor</a><a href="#s5">ARC</a>'
                    '<a href="09-observation.html#s2">Без контракта</a></div>')
    if notes[0]:
        html.append(evidence(notes[0], 'intro'))
    for i, heading in enumerate(headings):
        html.extend([f'<h2 id="s{i}">{heading}</h2>', main[i+1], evidence(notes[i+1], i)])
    html.append('</main><footer><a href="index.html">Все главы</a>')
    if index:
        html.append(f'<a href="{CHAPTERS[index-1].stem}.html">← Глава {index:02}</a>')
    if index + 1 < len(CHAPTERS):
        html.append(f'<a href="{CHAPTERS[index+1].stem}.html">Глава {index+2:02} →</a>')
    html.append(f'<a href="{path.name}">Подробный разбор в Markdown</a></footer></body></html>')
    output = '\n'.join(html) + '\n'
    assert Counter(re.findall(r'<p>\{\{([\w-]+)\}\}</p>', output)) == Counter(items.keys()), number
    for key, item in items.items():
        output = output.replace('<p>{{' + key + '}}</p>', item)
    path.with_suffix('.html').write_text(output, encoding='utf-8')


if __name__ == '__main__':
    for index, path in enumerate(CHAPTERS):
        render(path, index)
