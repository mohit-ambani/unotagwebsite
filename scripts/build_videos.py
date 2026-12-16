"""Builds /videos.html and the homepage video section from videos.py. Idempotent."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import videos as V

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
SITE = "https://unotags.com/"
MAIN = V.VIDEOS[0]["id"]
REST = [v["id"] for v in V.VIDEOS[1:]]


def home():
    h = open("index.html", encoding="utf-8").read()
    h = re.sub(r"<!--HOMEVIDEO-->.*?<!--/HOMEVIDEO-->\n?", "", h, flags=re.S)
    side = "".join(V.tile(i) for i in REST[:3])
    sec = f"""<!--HOMEVIDEO--><section class="section" id="videos" style="padding:88px 0">
  <div class="container">
    <div class="reveal" style="max-width:760px"><span class="eyebrow"><span class="eyebrow-dot"></span> Watch</span><h2 class="mt-16">Make your business <span class="gtext">a Super Business.</span></h2><p class="lead mt-16">Two brands, one market. The brand that puts its dealers, distributors, retailers, influencers and sales team on one app sees every ledger, order, scheme and scan, live, and wins the counter, the shelf and the market.</p></div>
    <div class="yt-feature mt-48">{V.tile(MAIN, big=True)}<div class="yt-side">{side}</div></div>
    <p class="mt-24"><a href="videos.html" style="color:var(--accent);font-weight:700">All product videos</a></p>
  </div>
</section>
{V.schema_script([MAIN] + REST[:3], SITE)}<!--/HOMEVIDEO-->
"""
    anchor = '<!--HOMEPRODUCTS-->' if '<!--HOMEPRODUCTS-->' in h else '<section class="section wash-warm" id="ai-native"'
    assert anchor in h
    h = h.replace(anchor, sec + anchor, 1)
    open("index.html", "w", encoding="utf-8").write(h)


def page():
    src = open("about.html", encoding="utf-8").read()
    head_end = src.index("</nav>") + len("</nav>")
    head = src[:head_end]
    footer = src[src.index("<footer"):]
    footer = re.sub(r"<!--FURTHERREADING-->.*?<!--/FURTHERREADING-->", "", footer, flags=re.S)
    title = "Unotag Product Videos: Dealer Schemes, Incentive Calculation, Orders and Ledgers"
    desc = "Short Unotag product videos: one platform for your channel, orders, ledgers and incentives on a single app, how every dealer sees scheme progress, and the scheme calculator."
    url = SITE + "videos.html"
    head = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", head, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*"', f'<meta name="description" content="{desc}"', head)
    head = re.sub(r'<link rel="canonical" href="[^"]*"', f'<link rel="canonical" href="{url}"', head)
    head = re.sub(r'<meta property="og:title" content="[^"]*"', f'<meta property="og:title" content="{title}"', head)
    head = re.sub(r'<meta property="og:description" content="[^"]*"', f'<meta property="og:description" content="{desc}"', head)
    head = re.sub(r'<meta property="og:url" content="[^"]*"', f'<meta property="og:url" content="{url}"', head)
    head = re.sub(r'<meta property="og:image" content="[^"]*"', f'<meta property="og:image" content="{V.thumb(MAIN, "maxresdefault")}"', head)
    head = re.sub(r'data-screen-label="[^"]*"', 'data-screen-label="Videos"', head)
    head = re.sub(r"<!--SEOSCHEMA-->.*?<!--SEOSCHEMA-->\n?", "", head, flags=re.S)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', "", head, flags=re.S)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": url + "#webpage", "url": url, "name": title, "description": desc,
         "inLanguage": "en-IN", "isPartOf": {"@id": SITE + "#website"}, "publisher": {"@id": SITE + "#organization"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
            {"@type": "ListItem", "position": 2, "name": "Videos", "item": url}]}]
        + [V.object_schema(v["id"], url) for v in V.VIDEOS]}
    head = head.replace("</head>", f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n</head>', 1)
    grid = "".join(V.tile(i) for i in REST)
    body = f"""
<section class="section" style="padding-top:120px">
  <div class="container">
    <div style="max-width:780px"><span class="eyebrow">Videos</span><h1 class="mt-16">See Unotag <span class="gtext">in action.</span></h1>
    <p class="lead mt-16">Short product videos on how Unotag runs orders, ledgers, dealer schemes and incentives for a brand's dealers, retailers, channel partners and sales team, on one platform connected to your ERP.</p></div>
    <div class="mt-48" style="max-width:980px">{V.tile(MAIN, big=True)}</div>
  </div>
</section>
<section class="section" style="background:var(--bg-2)">
  <div class="container">
    <h2>More videos</h2>
    <div class="yt-grid mt-32">{grid}</div>
  </div>
</section>
<section class="section">
  <div class="container" style="max-width:880px">
    <h2>Read more</h2>
    <ul class="mt-16" style="line-height:2">
      <li><a style="color:var(--accent);font-weight:600" href="solutions/dealer-scheme-engine.html">Dealer scheme engine</a></li>
      <li><a style="color:var(--accent);font-weight:600" href="blog/retailer-dealer-incentive-calculation-made-easy.html">Retailer and dealer incentive calculation made easy</a></li>
      <li><a style="color:var(--accent);font-weight:600" href="blog/how-to-increase-dealer-scheme-completion.html">How to increase dealer scheme completion</a></li>
      <li><a style="color:var(--accent);font-weight:600" href="blog/sales-incentive-calculation-software.html">Sales incentive calculation software</a></li>
    </ul>
  </div>
</section>
"""
    open("videos.html", "w", encoding="utf-8").write(head + body + footer)


def sitemap_llms():
    s = open("sitemap.xml").read()
    if "unotags.com/videos.html" not in s:
        s = s.replace("</urlset>", "  <url><loc>https://unotags.com/videos.html</loc><changefreq>monthly</changefreq><priority>0.7</priority></url>\n</urlset>")
        open("sitemap.xml", "w").write(s)
    for f in ("llms.txt", "llms-full.txt"):
        t = open(f).read()
        t = re.sub(r"## Videos\n.*?\n\n", "", t, flags=re.S)
        block = "## Videos\n" + "".join(
            f"- [Unotag - {v['title']}](https://www.youtube.com/watch?v={v['id']}): {v['desc']}\n" for v in V.VIDEOS) + \
            "- [All product videos](https://unotags.com/videos.html)\n\n"
        i = t.index("## Press")
        t = t[:i] + block + t[i:]
        open(f, "w").write(t)


if __name__ == "__main__":
    home()
    page()
    sitemap_llms()
    print("videos built")
