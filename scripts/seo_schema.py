"""Idempotent SEO/AEO pass: structured data for pages without JSON-LD,
Organization contact details, sitemap lastmod, image lazy-loading."""
import glob, html, json, os, re, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
SITE = 'https://unotags.com/'
PHONE = '+91-9535353738'
ORG_ID = SITE + '#organization'
MARK = '<!--SEOSCHEMA-->'

SECTION = {
    'features': ('Platform', 'features/qr-programs.html'),
    'solutions': ('Solutions', None),
    'industries': ('Industries', None),
}
PAGE_TYPE = {'about.html': 'AboutPage', 'contact.html': 'ContactPage'}


def text(s):
    return html.unescape(re.sub(r'<[^>]+>', '', s)).strip()


def head_meta(h, name, attr='name'):
    m = re.search(r'<meta %s="%s" content="([^"]*)"' % (attr, name), h)
    return html.unescape(m.group(1)) if m else ''


def crumb_name(path):
    h = open(path, errors='ignore').read()
    m = re.search(r'<h1[^>]*>(.*?)</h1>', h, re.S)
    t = re.search(r'<title>(.*?)</title>', h, re.S)
    name = text(t.group(1)).split('|')[0].split(' — ')[0].strip() if t else text(m.group(1))
    return name


def breadcrumbs(f, title):
    parts = f.split('/')
    items = [('Home', SITE)]
    if len(parts) >= 2 and parts[0] in SECTION:
        label = SECTION[parts[0]][0]
        hub = parts[0] + '.html' if os.path.exists(parts[0] + '.html') else None
        items.append((label, SITE + (hub or f)))
        if len(parts) == 3:  # industries/fmcg/dairy.html -> parent industry
            parent = parts[0] + '/' + parts[1] + '.html'
            if os.path.exists(parent):
                items.append((crumb_name(parent), SITE + parent))
    items.append((title, SITE + f))
    # drop a section crumb that has no real hub page (would duplicate the leaf URL)
    items = [it for i, it in enumerate(items) if i == len(items) - 1 or it[1] != SITE + f]
    return {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': u} for i, (n, u) in enumerate(items)]}


def faqs(h):
    out = []
    for q, a in re.findall(r'class="faq-q">(.*?)<span.*?class="faq-a">(.*?)</div>', h, re.S):
        out.append({'@type': 'Question', 'name': text(q),
                    'acceptedAnswer': {'@type': 'Answer', 'text': text(a)}})
    return out


def schema_for(f, h):
    t = re.search(r'<title>(.*?)</title>', h, re.S)
    title = text(t.group(1)) if t else ''
    short = title.split('|')[0].strip()
    desc = head_meta(h, 'description')
    url = SITE + f
    graph = []
    page = {'@type': PAGE_TYPE.get(f, 'WebPage'), '@id': url + '#webpage', 'url': url,
            'name': title, 'description': desc, 'inLanguage': 'en-IN',
            'isPartOf': {'@id': SITE + '#website'}, 'publisher': {'@id': ORG_ID},
            'breadcrumb': {'@id': url + '#breadcrumb'}}
    if f.startswith(('features/', 'solutions/')):
        svc = {'@type': 'Service', '@id': url + '#service', 'name': short.split(' — ')[0],
               'description': desc, 'provider': {'@id': ORG_ID},
               'areaServed': {'@type': 'Country', 'name': 'India'}, 'url': url}
        graph.append(svc)
        page['mainEntity'] = {'@id': url + '#service'}
    if f == 'contact.html':
        page['mainEntity'] = {'@id': ORG_ID}
        graph.append({'@type': 'Organization', '@id': ORG_ID, 'name': 'Unotag', 'url': SITE,
                      'email': 'support@unomok.com', 'telephone': PHONE,
                      'contactPoint': [{'@type': 'ContactPoint', 'telephone': PHONE,
                                        'email': 'support@unomok.com',
                                        'contactType': t_, 'areaServed': 'IN',
                                        'availableLanguage': ['English', 'Hindi']}
                                       for t_ in ('sales', 'customer support')]})
    graph.insert(0, page)
    bc = breadcrumbs(f, short)
    bc['@id'] = url + '#breadcrumb'
    graph.append(bc)
    fq = faqs(h)
    if fq:
        graph.append({'@type': 'FAQPage', '@id': url + '#faq', 'mainEntity': fq})
    return {'@context': 'https://schema.org', '@graph': graph}


def add_schema():
    n = 0
    for f in sorted(glob.glob('**/*.html', recursive=True)):
        if f.startswith('scripts/') or f == 'index.html':
            continue
        h = open(f, errors='ignore').read()
        if 'noindex' in h[:6000].lower():
            continue
        if 'application/ld+json' in h and MARK not in h:
            continue
        h = re.sub(re.escape(MARK) + r'.*?' + re.escape(MARK) + r'\n?', '', h, flags=re.S)
        block = '%s<script type="application/ld+json">%s</script>%s\n' % (
            MARK, json.dumps(schema_for(f, h), ensure_ascii=False), MARK)
        h = h.replace('</head>', block + '</head>', 1)
        open(f, 'w').write(h)
        n += 1
    print('schema blocks:', n)


def fix_home_org():
    f = 'index.html'
    h = open(f).read()
    blocks = re.findall(r'(<script type="application/ld\+json">)(.*?)(</script>)', h, re.S)
    for o, body, c in blocks:
        d = json.loads(body)
        if d.get('@type') == 'Organization':
            d.update({'@id': ORG_ID, 'logo': SITE + 'assets/unotag-logo.jpg',
                      'telephone': PHONE,
                      'contactPoint': [{'@type': 'ContactPoint', 'telephone': PHONE,
                                        'email': 'support@unomok.com', 'contactType': t_,
                                        'areaServed': 'IN',
                                        'availableLanguage': ['English', 'Hindi']}
                                       for t_ in ('sales', 'customer support')]})
        elif d.get('@type') == 'WebSite':
            d.update({'@id': SITE + '#website', 'alternateName': 'Unotags',
                      'inLanguage': 'en-IN', 'publisher': {'@id': ORG_ID}})
        else:
            continue
        h = h.replace(o + body + c, o + json.dumps(d, ensure_ascii=False) + c, 1)
    open(f, 'w').write(h)


def lastmod(path):
    m = re.search(r'"dateModified": ?"(\d{4}-\d{2}-\d{2})', open(path, errors='ignore').read())
    if m:
        return m.group(1)
    r = subprocess.run(['git', 'log', '-1', '--format=%cs', '--', path], capture_output=True, text=True)
    if r.stdout.strip() and not subprocess.run(['git', 'diff', '--quiet', 'HEAD', '--', path]).returncode:
        return r.stdout.strip()
    import datetime
    return datetime.date.fromtimestamp(os.path.getmtime(path)).isoformat()


def sitemap_lastmod():
    s = open('sitemap.xml').read()

    def rep(m):
        loc = m.group(1)
        rel = loc[len(SITE):] or 'index.html'
        if rel.endswith('/'):
            rel += 'index.html'
        body = re.sub(r'<lastmod>[^<]*</lastmod>', '', m.group(2))
        if os.path.exists(rel):
            body = '<lastmod>%s</lastmod>' % lastmod(rel) + body
        return '<url><loc>%s</loc>%s</url>' % (loc, body)
    s = re.sub(r'<url><loc>([^<]*)</loc>(.*?)</url>', rep, s)
    open('sitemap.xml', 'w').write(s)


def lazy_images():
    n = 0
    for f in glob.glob('**/*.html', recursive=True):
        if f.startswith('scripts/'):
            continue
        h = open(f, errors='ignore').read()
        imgs = list(re.finditer(r'<img\b[^>]*>', h))
        out, last, changed = [], 0, False
        for i, m in enumerate(imgs):
            tag = m.group(0)
            if i > 0 and 'loading=' not in tag and 'fetchpriority' not in tag:
                tag = tag.replace('<img', '<img loading="lazy" decoding="async"', 1)
                changed = True
                n += 1
            out.append(h[last:m.start()] + tag)
            last = m.end()
        if changed:
            open(f, 'w').write(''.join(out) + h[last:])
    print('lazy imgs:', n)


if __name__ == '__main__':
    fix_home_org()
    add_schema()
    lazy_images()
    sitemap_lastmod()
