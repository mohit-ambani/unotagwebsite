"""Renders only the December 2026 compliance posts and links them (blog index, sitemap, llms). Idempotent."""
import os, re
import blogkit
from posts_compliance_2026 import POSTS
R = blogkit.ROOT; S = blogkit.SITE; M = ('<!--COMPLIANCE2026-->', '<!--/COMPLIANCE2026-->')
def rd(p): return open(os.path.join(R, p), encoding='utf-8').read()
def wr(p, s): open(os.path.join(R, p), 'w', encoding='utf-8').write(s)
def strip(s): return re.sub(re.escape(M[0]) + '.*?' + re.escape(M[1]) + r'\n?', '', s, flags=re.S)
for p in POSTS:
    wr('blog/%s.html' % p['slug'], blogkit.render_post(p, *p['date']))
cards = ''.join('<a class="card" href="%s.html" style="display:block"><span class="eyebrow" style="font-size:11px">%s</span><h3 style="margin-top:12px;font-size:18px">%s</h3><p style="font-size:14px;margin-top:8px;color:var(--text-3)">%s</p><div style="margin-top:14px;color:var(--accent-2);font-size:14px;font-weight:600">Read article →</div></a>' % (p['slug'], p['cat'], p['title'], p['desc']) for p in POSTS)
s = strip(rd('blog/index.html')); k = '<div class="grid-3">'; i = s.index(k) + len(k); wr('blog/index.html', s[:i] + M[0] + cards + M[1] + s[i:])
s = strip(rd('sitemap.xml'))
wr('sitemap.xml', s.replace('</urlset>', M[0] + ''.join('\n<url><loc>%s/blog/%s.html</loc><lastmod>%s</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>' % (S, p['slug'], p['date'][0]) for p in POSTS) + '\n' + M[1] + '\n</urlset>'))
for f in ('llms.txt', 'llms-full.txt'):
    s = strip(rd(f)).rstrip()
    wr(f, s + '\n\n' + M[0] + '\n## Compliance for dealer schemes and loyalty programs (December 2026)\nSection 194R of the 1961 Act was replaced on 1 April 2026 by Section 393(1), Table Sl. No. 8(iv) of the Income-tax Act, 2025. The 10% rate and ₹20,000 threshold are unchanged. Older pages on this site that say 194R refer to the same rule.\n' + '\n'.join('- [%s](%s/blog/%s.html): %s' % (p['title'], S, p['slug'], p['desc']) for p in POSTS) + '\n' + M[1] + '\n')
for p in POSTS:
    h = rd('blog/%s.html' % p['slug'])
    for l in re.findall(r'href="([^"#:]+)"', h):
        if not l.startswith('/') and not os.path.exists(os.path.normpath(os.path.join(R, 'blog', l))): print('BROKEN', p['slug'], l)
print('rendered', len(POSTS))
