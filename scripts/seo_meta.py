"""Idempotent SEO/AEO post-process. Run after every build, before seo_schema.py.

  1. meta descriptions trimmed to <= 160 chars (og/twitter kept in sync)
  2. " | Unotag" suffix dropped from over-long <title>s; homepage title set
  3. width/height (+ lazy/async) on <img> tags that lack them
  4. FAQ sections (seo_faq_data.FAQS) and sub-industry channel guides
     (seo_sub_data*.SUBS) injected between markers
  5. FAQPage JSON-LD for visible FAQ sections that have no schema
  6. cross-links to the two compare/ pages

Build order: build_solutions -> build_blogs -> build_industries -> build_products
-> build_videos -> link_hub -> seo_meta -> seo_schema.
"""
import glob, html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
from seo_faq_data import FAQS            # noqa: E402
from seo_sub_data import SUBS            # noqa: E402

SITE = 'https://unotags.com/'
DESC_MAX = 160
FALLBACK = []   # descriptions cut mid-phrase: give these a DESC_OVERRIDE
TITLE_MAX = 62
HOME_TITLE = 'Unotag: Channel Loyalty Platform for Retailers & Dealers, India'
DESC_OVERRIDE = {   # hand-written where no clean cut exists; used only if the page's own text is too long
    'industries/animal-feed-veterinary.html': "Cattle feed, mineral mixtures and veterinary supplies reach farmers through rural dealers. Unotag runs dealer schemes and rewards farmers for repeat purchase.",
    'blog/channel-loyalty-for-pipes-wires-fittings-brands.html': "A combined channel loyalty playbook for pipe, wire, cable and fittings brands in India: plumber, electrician, retailer and sub-dealer schemes on one platform.",
    'blog/gst-on-loyalty-rewards-and-trade-schemes-india.html': "How GST treats gifts and free goods, cash incentives, post-sale discounts by credit note and dealer services, with the sections and circulars that apply.",
    'blog/how-long-to-launch-channel-loyalty-program.html': "A realistic timeline from decision to first payout: two to six weeks for an invoice-based program, six to twelve weeks when QR codes must be printed.",
    'blog/dealer-scheme-engine.html': "A dealer scheme engine holds trade schemes as configuration, reads invoices from the ERP, calculates each dealer's earning and passes it to finance.",
    'blog/sales-officer-dealer-focus-list.html': "How a sales officer should decide which dealers to push this week: rank by the volume each can add and by distance to the next scheme threshold.",
}
SKIP = ('scripts/',)
DANGLING = {'and', 'or', 'the', 'a', 'an', 'to', 'of', 'for', 'with', 'in', 'on', 'at', 'by',
            'vs', 'plus', 'from', 'that', 'your', 'our', 'their', 'as', 'into', 'across',
            'than', 'every', 'each', 'per', 'via', 'its', '&', '+'}


def pages():
    for f in sorted(glob.glob('**/*.html', recursive=True)):
        if not f.startswith(SKIP):
            yield f


def text(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()


# ---------------------------------------------------------------- descriptions
def trim_desc(d):
    """<= DESC_MAX chars, ending on a complete sentence, a whole list or a whole clause."""
    d = re.sub(r'\s+', ' ', d).strip()
    if len(d) <= DESC_MAX:
        return d
    best = -1
    for m in re.finditer(r'[.?!](?=\s+[A-Z0-9₹“"\'(])', d[:DESC_MAX + 1]):
        end = m.end()
        prev = d[:end - 1].split(' ')[-1]
        if 70 <= end <= DESC_MAX and len(prev) > 2 and not prev[-1].isdigit() \
                and prev.lower() not in ('e.g', 'i.e', 'vs', 'etc', 'inc', 'no', 'ind'):
            best = end
    if best > 0:
        return d[:best]
    # a list of short items: keep whole items and close with "and more"
    for m in reversed(list(re.finditer(r', ', d[:DESC_MAX - 10]))):
        i = m.start()
        if i < 95:
            break
        before = re.split(r', | — | – |: ', d[:i])[-1]
        after = re.split(r', | and | or |\. ', d[i + 2:])[0]
        if len(before.split()) <= 4 and len(after.split()) <= 4 and ' and ' not in ' %s ' % before:
            return d[:i] + ' and more.'
    for sep, lo in ((' — ', 95), (' – ', 95), ('; ', 95), (': ', 105)):
        i = d.rfind(sep, 0, DESC_MAX - 1)
        if i >= lo:
            return clean_tail(d[:i]) + '.'
    i = d.rfind(', ', 0, DESC_MAX - 1)
    if i >= 100:
        return clean_tail(d[:i]) + '.'
    # drop a trailing prepositional phrase rather than stop mid-phrase
    cands = [d.rfind(w, 0, DESC_MAX - 1) for w in (' across ', ' for ', ' with ', ' in ', ' on ',
                                                   ' that ', ' which ', ' so ', ' from ')]
    i = max(cands)
    if i >= 100:
        return clean_tail(d[:i]) + '.'
    cut = d[:DESC_MAX - 1]
    FALLBACK.append(d)
    return clean_tail(cut[:cut.rfind(' ')]) + '.'


def clean_tail(s):
    s = s.rstrip(' ,;:—–-(&/+')
    while True:
        w = s.split(' ')
        if len(w) > 4 and w[-1].lower().strip(',;:') in DANGLING:
            s = ' '.join(w[:-1]).rstrip(' ,;:—–-(&/+')
        else:
            break
    return s.rstrip('.')


META_DESC = re.compile(r'(<meta (?:name|property)="(?:description|og:description|twitter:description)" content=")([^"]*)(")')


def fix_meta(f, h):
    m = re.search(r'<meta name="description" content="([^"]*)"', h)
    if m:
        old = html.unescape(m.group(1))
        new = DESC_OVERRIDE[f] if f in DESC_OVERRIDE and len(old) > DESC_MAX else trim_desc(old)
        if new != html.unescape(m.group(1)):
            esc = html.escape(new, quote=True)
            h = META_DESC.sub(lambda x: x.group(1) + esc + x.group(3), h)
    t = re.search(r'<title>(.*?)</title>', h, re.S)
    if t:
        raw = html.unescape(t.group(1)).strip()
        new = raw
        if f == 'index.html':
            new = HOME_TITLE
        elif raw.endswith(' | Unotag') and len(raw) > TITLE_MAX:
            new = raw[:-len(' | Unotag')].rstrip()
        if new != raw:
            h = h.replace(t.group(0), '<title>%s</title>' % html.escape(new, quote=False), 1)
            if f == 'index.html':
                h = re.sub(r'(<meta property="og:title" content=")[^"]*(")',
                           lambda x: x.group(1) + html.escape(new, quote=True) + x.group(2), h, count=1)
    return h


# ---------------------------------------------------------------------- images
def img_dims(f, h):
    try:
        from PIL import Image
    except ImportError:
        return h
    base = os.path.dirname(f)
    seen = [0]

    def rep(m):
        tag = m.group(0)
        seen[0] += 1
        first = seen[0] == 1
        if 'loading=' not in tag and 'fetchpriority' not in tag and not first:
            tag = tag.replace('<img', '<img loading="lazy" decoding="async"', 1)
        if 'width=' in tag:
            return tag
        s = re.search(r'\bsrc="([^"]+)"', tag)
        if not s or s.group(1).startswith(('http', '//', 'data:')):
            return tag
        st = re.search(r'\bstyle="([^"]*)"', tag)
        # only touch images whose rendered box we can keep fluid
        if not st or 'width:100%' not in st.group(1).replace(' ', ''):
            return tag
        p = os.path.normpath(os.path.join(base, s.group(1).split('?')[0]))
        if not os.path.exists(p):
            return tag
        try:
            w, hh = Image.open(p).size
        except Exception:
            return tag
        style = st.group(1)
        if not re.search(r'(^|;)\s*height\s*:', style):
            tag = tag.replace(st.group(0), 'style="%s"' % (style.rstrip('; ') + ';height:auto'), 1)
        end = '/>' if tag.endswith('/>') else '>'
        return tag[:-len(end)].rstrip() + ' width="%d" height="%d"%s' % (w, hh, end)
    return re.sub(r'<img\b[^>]*>', rep, h)


# ------------------------------------------------------------- injected blocks
FAQ_M = ('<!--SEOFAQ-->', '<!--/SEOFAQ-->')
SUB_M = ('<!--SEOSUB-->', '<!--/SEOSUB-->')
CMP_M = ('<!--SEOCOMPARE-->', '<!--/SEOCOMPARE-->')
LD_M = ('<!--SEOFAQLD-->', '<!--/SEOFAQLD-->')


def strip_block(h, m):
    return re.sub(re.escape(m[0]) + r'.*?' + re.escape(m[1]) + r'\n?', '', h, flags=re.S)


def faq_cards(faqs):
    return '\n'.join(
        '<div class="feat-card reveal" style="margin-top:14px"><h3 style="font-size:18px">%s</h3>'
        '<p style="font-size:15px;margin-top:10px;color:var(--text-3);line-height:1.65">%s</p></div>'
        % (html.escape(q, quote=False), html.escape(a, quote=False)) for q, a in faqs)


def faq_section(faqs):
    return ('%s<section class="section" style="background:var(--bg-2);border-top:1px solid var(--line)">\n'
            '  <div class="container" style="max-width:880px">\n'
            '    <div class="reveal"><span class="eyebrow">FAQ</span><h2 class="mt-16">Frequently asked questions</h2></div>\n'
            '    <div class="mt-32">%s</div>\n  </div>\n</section>%s\n' % (FAQ_M[0], faq_cards(faqs), FAQ_M[1]))


def sub_section(d):
    e = lambda s: html.escape(s, quote=False)
    schemes = ''.join('<li style="margin-top:8px"><strong>%s.</strong> %s</li>' % (e(n), e(t_)) for n, t_ in d['schemes'])
    p = 'style="font-size:16px;margin-top:12px;line-height:1.7;color:var(--text-2)"'
    return ('%s<section class="section" style="border-top:1px solid var(--line)">\n'
            '  <div class="container" style="max-width:880px">\n'
            '    <div class="reveal"><span class="eyebrow">Channel guide</span><h2 class="mt-16">%s</h2></div>\n'
            '    <h3 class="mt-32" style="font-size:20px">Who the channel partners are</h3><p %s>%s</p>\n'
            '    <h3 class="mt-32" style="font-size:20px">Schemes that are typical</h3><ul style="margin-top:8px;padding-left:20px;line-height:1.7;color:var(--text-2);font-size:16px">%s</ul>\n'
            '    <h3 class="mt-32" style="font-size:20px">What Unotag does here</h3><p %s>%s</p>\n'
            '    <div class="reveal mt-48"><span class="eyebrow">FAQ</span><h2 class="mt-16" style="font-size:26px">Frequently asked questions</h2></div>\n'
            '    <div class="mt-24">%s</div>\n  </div>\n</section>%s\n'
            % (SUB_M[0], e(d['title']), p, e(d['partners']), schemes, p, e(d['unotag']),
               faq_cards(d['faqs']), SUB_M[1]))


def insert_before_cta(h, block):
    """Place the block before the closing call-to-action section, else before the footer."""
    foot = h.find('<footer')
    if foot < 0:
        return h
    anchors = [h.rfind(k, 0, foot) for k in ('<!--FURTHERREADING-->',)]
    sec = h.rfind('<section', 0, foot)
    if sec >= 0 and ('cta-banner' in h[sec:foot] or 'Talk to Sales' in h[sec:foot]) and \
            h[sec:foot].count('<section') == 1 and 'FURTHERREADING' not in h[sec:foot]:
        anchors.append(sec)
    pos = [a for a in anchors if a >= 0]
    at = min(pos) if pos else foot
    # when FURTHERREADING follows a CTA section, sit before that CTA
    if pos and at == anchors[0]:
        sec = h.rfind('<section', 0, at)
        if sec >= 0 and 'Talk to Sales' in h[sec:at] and h[sec:at].count('<section') == 1:
            at = sec
    return h[:at] + block + h[at:]


def inject(f, h):
    h = strip_block(strip_block(h, FAQ_M), SUB_M)
    if f in FAQS:
        h = insert_before_cta(h, faq_section(FAQS[f]))
    if f in SUBS:
        h = insert_before_cta(h, sub_section(SUBS[f]))
    return h


# ------------------------------------------------------------ compare inlinks
COMPARE = {
    'blog/unotag-vs-almonds-ai.html': [('../compare/almonds-ai-alternative.html', 'Almonds AI alternative: side-by-side summary')],
    'blog/unotag-vs-genefied.html': [('../compare/genefied-alternative.html', 'Genefied alternative: side-by-side summary')],
    'blog/best-channel-loyalty-platforms-india.html': [
        ('../compare/almonds-ai-alternative.html', 'Unotag as an Almonds AI alternative'),
        ('../compare/genefied-alternative.html', 'Unotag as a Genefied alternative')],
    'pricing.html': [
        ('compare/almonds-ai-alternative.html', 'Compare Unotag with Almonds AI'),
        ('compare/genefied-alternative.html', 'Compare Unotag with Genefied')],
    'solutions/loyalty-program-software.html': [
        ('../compare/almonds-ai-alternative.html', 'Compare Unotag with Almonds AI'),
        ('../compare/genefied-alternative.html', 'Compare Unotag with Genefied')],
}


def compare_links(f, h):
    h = strip_block(h, CMP_M)
    if f not in COMPARE:
        return h
    links = [(u, t_) for u, t_ in COMPARE[f] if os.path.exists(os.path.normpath(os.path.join(os.path.dirname(f), u)))]
    if not links:
        return h
    block = ('%s<section class="section-sm" style="padding-top:0"><div class="container" style="max-width:880px">'
             '<p style="font-size:15px;color:var(--text-2)"><strong>Comparing platforms?</strong> %s</p></div></section>%s\n'
             % (CMP_M[0], ' &nbsp;·&nbsp; '.join('<a href="%s" style="color:var(--accent-2);text-decoration:underline">%s</a>' % (u, html.escape(t_)) for u, t_ in links), CMP_M[1]))
    foot = h.find('<footer')
    return h[:foot] + block + h[foot:] if foot >= 0 else h


# ----------------------------------------------------------------- FAQ schema
CARD = re.compile(r'<div class="feat-card[^>]*>\s*<h3[^>]*>(.*?)</h3>\s*<p[^>]*>(.*?)</p>\s*</div>', re.S)
FAQ_Q = re.compile(r'class="faq-q">(.*?)</div>\s*<div class="faq-a">(.*?)</div>', re.S)


def visible_faqs(h):
    out = []
    for m in re.finditer(r'Frequently asked questions</h2>', h):
        end = h.find('</section>', m.end())
        out += [(text(q), text(a)) for q, a in CARD.findall(h[m.end():end])]
    if not out:
        out = [(re.sub(r'\s*\+$', '', text(q)), text(a)) for q, a in FAQ_Q.findall(h)]
    return [(q, a) for q, a in out if q and a]


def faq_ld(f, h):
    orig = h
    h = strip_block(h, LD_M)
    if 'noindex' in h[:6000].lower() or '"FAQPage"' in h:
        return h
    # seo_schema.py adds FAQPage itself for its own pages that use faq-q + <span> markup
    if '<!--SEOSCHEMA-->' in h and re.search(r'class="faq-q">(.*?)<span.*?class="faq-a">', h, re.S):
        return h
    fq = visible_faqs(h)
    if not fq:
        return h
    ld = {'@context': 'https://schema.org', '@type': 'FAQPage', '@id': SITE + f + '#faq',
          'mainEntity': [{'@type': 'Question', 'name': q,
                          'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in fq]}
    block = '%s<script type="application/ld+json">%s</script>%s\n' % (LD_M[0], json.dumps(ld, ensure_ascii=False), LD_M[1])
    if block in orig:      # already in place: keep position so re-runs are byte-stable
        return orig
    return h.replace('</head>', block + '</head>', 1)


def main():
    n = 0
    for f in pages():
        h0 = open(f, errors='ignore').read()
        h = h0
        noindex = 'noindex' in h[:6000].lower()
        if not noindex:
            h = fix_meta(f, h)
            h = inject(f, h)
            h = compare_links(f, h)
            h = faq_ld(f, h)
        h = img_dims(f, h)
        if h != h0:
            open(f, 'w').write(h)
            n += 1
    missing = [f for f in list(FAQS) + list(SUBS) if not os.path.exists(f)]
    print('seo_meta: %d files updated' % n, ('MISSING: %s' % missing) if missing else '')


if __name__ == '__main__':
    main()
