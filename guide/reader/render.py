"""Build static reading pages from the editorial text and the detailed guide."""
from collections import Counter
from html import escape
from pathlib import Path
import re

from bs4 import BeautifulSoup
import markdown

ROOT = Path(__file__).resolve().parents[1]
EN = ROOT.parent / 'en' / 'guide'
BASE = 'https://evilfreelancer.github.io/uplink/'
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
        elif url.startswith(('archive/run/', '../../guide/archive/run/')) and '#' in url:
            a['href'] = re.sub(r'^(?:\.\./\.\./guide/)?archive/run/(\w+)\.tsv(#L\d+).*', r'\1.html\2', url)
        if re.search(r'\.\w+:\d+', a.get_text()):
            a['class'] = 'ref'
    for table in doc.select('table'):
        labels = [th.get_text() for th in table.select('th')]
        for row in table.select('tbody tr'):
            for label, cell in zip(labels, row.select('td')):
                cell['data-label'] = label
        table.wrap(doc.new_tag('div', attrs={'class': 'sc'}))


def pictures(doc, english):
    result = {}
    for img in doc.select('img'):
        key = Path(img.parent.get('href', img['src'])).stem
        if key == 'market':
            caption = ('Share prices in credits, 24 March to 24 July. The dotted line marks the day the story ran.'
                       if english else 'Цена за акцию в кредитах, 24 марта - 24 июля. Пунктир отмечает день выхода статьи.')
            result[key] = ('<figure class="quotes"><picture><source media="(max-width:640px)" '
                           f'srcset="market-small.svg">{img}</picture><figcaption>{caption}</figcaption></figure>')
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


def evidence(html, section, english):
    if not html.strip():
        return ''
    label = 'Code and sources' if english else 'Код и источники'
    return (f'<details class="evidence" id="code-{section}"><summary><span aria-hidden="true">&lt;/&gt;</span> '
            f'{label}</summary>\n<div class="notes">{html}</div>\n</details>')


def languages(filename, english):
    label = 'Language' if english else 'Язык'
    current = 'en' if english else 'ru'
    result = [f'<div class="languages" role="group" aria-label="{label}">']
    for code, name, path in [('ru', 'Русский', '../../guide/'), ('en', 'English', '../en/guide/')]:
        attrs = f'lang="{code}" aria-label="{name}"'
        if code == current:
            result.append(f'<span {attrs} aria-current="true">{code.upper()}</span>')
        else:
            result.append(f'<a {attrs} hreflang="{code}" href="{path}{filename}">{code.upper()}</a>')
    return ''.join(result) + '</div>'


def header(filename, english):
    assets = '../../assets' if english else '../assets'
    nav = 'Site navigation' if english else 'Разделы сайта'
    menu = 'Menu' if english else 'Меню'
    code = 'Code' if english else 'Код'
    links = [('index', 'Энциклопедия', 'Encyclopedia'), ('02-story', 'Сюжет', 'Story'),
             ('09-observation', '120 суток', '120 days'), ('12-playthrough', 'Дневник', 'Diary'),
             ('screenshots', 'Снимки', 'Screenshots')]
    items = ''.join(f'<a href="{page}.html">{en if english else ru}</a>' for page, ru, en in links)
    return f'''<header class="reader-bar"><div class="reader-wrap">
<a class="logo" href="../index.html"><img src="{assets}/mark.svg" alt="" width="37" height="36"><img src="{assets}/title.svg" width="107" height="20" alt="Uplink"></a>
<nav aria-label="{nav}">{items}</nav>
<a class="source-link" href="../index.html#code">&lt;/&gt; {code}</a>
{languages(filename, english)}
<button type="button" class="menu-button" aria-expanded="false" aria-label="{menu}" hidden>☰</button>
</div></header>'''


def head(title, desc, filename, english):
    title, desc = escape(title), escape(desc)
    lang = 'en' if english else 'ru'
    shared = '../../guide/' if english else ''
    assets = '../../assets/' if english else '../assets/'
    ru_url = f'{BASE}guide/{filename}'
    en_url = f'{BASE}en/guide/{filename}'
    url = en_url if english else ru_url
    cover = 'cover-en.jpg' if english else 'cover.jpg'
    return f'''<!doctype html>
<html lang="{lang}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Uplink</title>
<meta name="description" content="{desc}"><meta property="og:description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:type" content="article">
<meta property="og:image" content="{BASE}assets/{cover}">
<meta property="og:url" content="{url}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="ru" href="{ru_url}"><link rel="alternate" hreflang="en" href="{en_url}">
<meta name="twitter:card" content="summary_large_image"><link rel="icon" href="{assets}mark.svg">
<link rel="stylesheet" href="{shared}style.css"><link rel="stylesheet" href="{shared}screens.css">
<link rel="stylesheet" href="{assets}language.css"><script defer src="{assets}language.js"></script>
<script defer src="{shared}reader.js"></script><script defer src="{shared}screens.js"></script>
</head><body>{header(filename, english)}'''


def render(path, index):
    english = path.parent == EN
    number = path.name[:2]
    reader = parse(path.parent / 'reader' / f'{number}.md')
    for a in reader.select('a[href^="../"]'):
        target = a['href'][3:]
        if target.split('#')[0] not in {p.with_suffix('.html').name for p in CHAPTERS}:
            raise ValueError(f'Unknown chapter link in {number}: {target}')
        a['href'] = target
    original = parse(path)
    prepare(original)
    items = pictures(original, english)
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
    spoiler = ' · Spoilers' if english else ' · Спойлеры'
    book = 'Encyclopedia' if english else 'Энциклопедия'
    chapter = 'Chapter' if english else 'Глава'
    of = 'of' if english else 'из'
    contents = 'On this page' if english else 'На этой странице'
    neutral = 'No contract' if english else 'Без контракта'
    chapters = 'All chapters' if english else 'Все главы'
    full = 'Detailed notes in Markdown' if english else 'Подробный разбор в Markdown'
    warning = spoiler if number in ('02', '06', '07', '08', '09', '10', '12') else ''
    html = [head(title, reader.p.get_text()[:250], path.with_suffix('.html').name, english),
            f'<main><div class="chapter"><a href="index.html">{book}</a> / {chapter} {number} {of} 12{warning}</div>',
            f'<h1>{escape(title)}</h1>', main[0],
            f'<details class="toc"><summary>{contents}</summary>{links}</details>']
    if number == '02':
        html.append('<div class="routes"><a href="#s4">Arunmor</a><a href="#s5">ARC</a>'
                    f'<a href="09-observation.html#s2">{neutral}</a></div>')
    if notes[0]:
        html.append(evidence(notes[0], 'intro', english))
    for i, heading in enumerate(headings):
        html.extend([f'<h2 id="s{i}">{heading}</h2>', main[i+1], evidence(notes[i+1], i, english)])
    html.append(f'</main><footer><a href="index.html">{chapters}</a>')
    if index:
        html.append(f'<a href="{CHAPTERS[index-1].stem}.html">← {chapter} {index:02}</a>')
    if index + 1 < len(CHAPTERS):
        html.append(f'<a href="{CHAPTERS[index+1].stem}.html">{chapter} {index+2:02} →</a>')
    html.append(f'<a href="{path.name}">{full}</a></footer></body></html>')
    output = '\n'.join(html) + '\n'
    assert Counter(re.findall(r'<p>\{\{([\w-]+)\}\}</p>', output)) == Counter(items.keys()), number
    for key, item in items.items():
        output = output.replace('<p>{{' + key + '}}</p>', item)
    path.with_suffix('.html').write_text(output, encoding='utf-8')


def english_extra(filename):
    """Build the English contents, gallery and line-numbered observation logs."""
    if filename in ('market', 'events', 'days'):
        tsv = f'archive/run/{filename}.tsv'
        lines = (ROOT / tsv).read_text(encoding='utf-8').splitlines()
        title = f'{filename}.tsv'
        body = [f'<p><a href="../../guide/{tsv}">Download TSV</a> · {len(lines)} lines</p>']
        for i, line in enumerate(lines, start=1):
            body.append(f'<div class="line" id="L{i}"><a href="#L{i}">{i}</a><span>{escape(line)}</span></div>')
        desc = 'Logs from 120 days in the world of Uplink.'
        footer = ''
    else:
        gallery = filename == 'screenshots'
        md = 'screenshots.md' if gallery else 'README.md'
        doc = parse(EN / md)
        title = doc.h1.get_text()
        desc = doc.find_all('p')[1 if gallery else 0].get_text()[:250]
        doc.h1.decompose()
        prepare(doc)
        for i, heading in enumerate(doc.select('h2')):
            heading['id'] = f's{i}'
        for img in doc.select('img'):
            img['loading'] = 'lazy'
            para = img.parent.parent
            caption = para.find_next_sibling()
            assert caption.em
            para.name = 'figure'
            caption.name = 'figcaption'
            para.append(caption.extract())
        if gallery:
            intro = doc.find_all('p')[1]
            text = intro.contents[-1]
            before, after = str(text).rsplit('Select an image', 1)
            text.replace_with(before)
            help_text = doc.new_tag('span', id='gallery-help')
            help_text.string = 'Select an image' + after
            intro.append(help_text)
            links = ''.join(f'<a href="#{h["id"]}">{h.get_text()}</a>' for h in doc.select('h2'))
            doc.insert(0, BeautifulSoup(f'<details class="toc"><summary>On this page</summary>{links}</details>', 'html.parser'))
            sketch = doc.select_one('a[href*="github.com"]').parent
            caption = sketch.find_next_sibling()
            detail = evidence(str(sketch) + str(caption), 'sketch', True)
            caption.decompose()
            sketch.replace_with(BeautifulSoup(detail, 'html.parser'))
            footer = '<a href="12-playthrough.html">Back</a>'
        else:
            first = doc.select_one('a[href*="github.com"]').parent
            rest = first.find_next_siblings()
            detail = evidence(str(first) + ''.join(map(str, rest)), 'archive', True)
            for tag in rest:
                tag.decompose()
            first.replace_with(BeautifulSoup(detail, 'html.parser'))
            footer = '<a href="01-play.html">Next</a>'
        body = [str(doc)]
        footer += f'<a href="{md}">Markdown</a>'
    output = head(title, desc, filename + '.html', True) + f'<main><h1>{title}</h1>' + '\n'.join(body)
    output += f'</main><footer><a href="index.html">All chapters</a>{footer}</footer></body></html>\n'
    (EN / f'{filename}.html').write_text(output, encoding='utf-8')


def companion_pages():
    for filename in ('index', 'screenshots', 'market', 'events', 'days'):
        # Preserve the hand-edited Russian pages and refresh their shared navigation.
        page = ROOT / f'{filename}.html'
        source = page.read_text(encoding='utf-8')
        doc = BeautifulSoup(source, 'html.parser')
        title = doc.main.h1.get_text()
        desc = doc.select_one('meta[name="description"]')['content']
        page.write_text(head(title, desc, page.name, False) + source[source.index('<main>'):], encoding='utf-8')
        english_extra(filename)


if __name__ == '__main__':
    for index, path in enumerate(CHAPTERS):
        render(path, index)
        render(EN / path.name, index)
    companion_pages()
