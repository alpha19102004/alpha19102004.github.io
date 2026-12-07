from pathlib import Path
import json, html

root = Path(__file__).parent
content = json.loads((root / 'content.json').read_text(encoding='utf-8'))
e = html.escape


def link(url, label, css=''):
    cls = f' class="{css}"' if css else ''
    return f'<a{cls} href="{e(url, quote=True)}">{e(label)}</a>'


news = []
for n in content['news']:
    extra = ' ' + link(n['url'], n['label']) if n.get('url') else ''
    news.append(f'<li><time>{e(n["date"])}</time><div>{e(n["text"])}{extra}</div></li>')

# Longest names first so "Phan Anh Nguyen" is bolded before a shorter variant.
names = sorted(content.get('highlight_names', []), key=len, reverse=True)

pubs = {"journal": [], "conference": [], "preprint": []}
for p in content['publications']:
    authors = e(p['authors'])
    for name in names:
        authors = authors.replace(e(name), f'<strong>{e(name)}</strong>')
    badge = f'<span class="status">{e(p["status"])}</span>' if p.get('status') else ''
    links = ''.join(link(u, k, 'paper-link') for k, u in p['links'].items())
    title = link(next(iter(p['links'].values())), p['title']) if p['links'] else e(p['title'])
    if p.get('image'):
        thumb = (f'<div class="pub-thumb"><img src="{e(p["image"], quote=True)}" width="480" height="360" '
                 f'alt="{e(p.get("image_alt", p["venue"]), quote=True)}" loading="lazy"></div>')
    else:
        thumb = f'<div class="pub-thumb pub-thumb--empty" aria-hidden="true"><span>{e(p.get("status") or p["venue"])}</span></div>'
    venue_full = f'<p class="venue-full">{e(p["venue_full"])}</p>' if p.get('venue_full') else ''
    abstract = (f'<details class="abstract"><summary class="paper-link">Abstract</summary>'
                f'<p>{e(p["abstract"])}</p></details>') if p.get('abstract') else ''
    actions = f'<div class="paper-links">{links}{abstract}</div>' if links or abstract else ''
    pubs[p['type']].append(
        f'<article class="publication"><div class="pub-year">{p["year"]}</div>{thumb}<div class="pub-body">'
        f'<div class="venue">{e(p["venue"])}{badge}</div><h3>{title}</h3>'
        f'<p class="authors">{authors}</p>{venue_full}{actions}</div></article>')

# One tab per publication type that has entries; empty types are left out.
labels = {"journal": ("Journal", "Journal papers"),
          "conference": ("Conference", "Conference papers"),
          "preprint": ("Preprint", "Preprints")}
tabs, panels = [], []
for kind, items in pubs.items():
    if not items:
        continue
    first = not tabs
    tab, heading = labels[kind]
    tabs.append(
        f'<button type="button" id="{kind}-tab" role="tab" aria-selected="{str(first).lower()}" '
        f'aria-controls="{kind}-panel" tabindex="{0 if first else -1}">{tab} '
        f'<span class="tab-count">{len(items)}</span></button>')
    panels.append(
        f'<div id="{kind}-panel" class="publications" role="tabpanel" aria-labelledby="{kind}-tab" tabindex="0">'
        f'<h3 class="fallback-heading">{heading}</h3>' + '\n'.join(items) + '</div>')

values = {
    'NEWS': '\n'.join(news),
    'PUB_TABS': '\n'.join(tabs),
    'PUB_PANELS': '\n'.join(panels),
    'UPDATED': e(content['updated']),
}
template = (root / 'template.html').read_text(encoding='utf-8')
for key, value in values.items():
    template = template.replace('{{' + key + '}}', value)
(root / 'docs' / 'index.html').write_text(template, encoding='utf-8')
print(f'Built docs/index.html: {len(news)} news items, {sum(map(len, pubs.values()))} publications')
