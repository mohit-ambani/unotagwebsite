#!/usr/bin/env python3
"""Industry value layer. For every industry in industries_data.py:
  * a "problems we solve" motion graphic with real photos (before / with Unotag)
  * channel-by-channel cards: problem statement, three insights, how Unotag solves it
Existing industry pages get both sections injected after the hero
(<!--INDVALUE--> markers). New industries get a full generated page.
Also registers new industries in the nav dropdown, footer, sitemap and llms.
Idempotent. CSS: .iv*, .ivc* in assets/pages.css.

Usage: python3 scripts/build_industries.py
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from industries_data import INDUSTRIES, SUBS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
SITE = "https://unotags.com/"
SHELL = "industries/cosmetics.html"
IMG = "../assets/img/industries/"


def esc(s):
    return s.replace("&", "&amp;").replace('"', "&quot;")


def value_sections(d, img=IMG, key=None):
    key = key or d["slug"]
    n = esc(d["name"])
    rows = "".join(
        f'<li class="iv-row" style="--i:{i}"><div class="iv-p"><span>Problem</span><p>{p}</p></div>'
        f'<div class="iv-arrow" aria-hidden="true"><i></i></div>'
        f'<div class="iv-s"><span>With Unotag</span><strong>{s}</strong><em>{v}</em></div></li>'
        for i, (p, s, v) in enumerate(d["problems"]))
    media = (f'<div class="iv-media"><figure class="iv-img before"><img src="{img}{key}-problem.webp" alt="A {n} channel partner working out incentives by hand with paper circulars and registers" width="960" height="640" loading="lazy" decoding="async"/><figcaption>Before: calculated by hand</figcaption></figure>'
             f'<figure class="iv-img after"><img src="{img}{key}-solved.webp" alt="A happy {n} channel partner seeing incentive progress on his phone with Unotag" width="960" height="640" loading="lazy" decoding="async"/><figcaption>With Unotag: progress on the phone, every day</figcaption></figure>'
             f'<div class="iv-pulse"><span></span>Live: progress, next target, payout</div></div>')
    cards = []
    for ch, prob, ins, solve in d["channels"]:
        lis = "".join(f"<li>{x}</li>" for x in ins)
        cards.append(f'<article class="ivc reveal"><h3>{ch}</h3><p class="ivc-prob"><span>Problem</span>{prob}</p>'
                     f'<div class="ivc-ins"><span>Channel insights</span><ul>{lis}</ul></div>'
                     f'<div class="ivc-fix"><span>How Unotag solves it</span>{solve}</div></article>')
    note = f'<p class="iv-note">{d["note"]}</p>' if d.get("note") else ""
    return f"""<!--INDVALUE--><section class="section iv-sec">
  <div class="container">
    <div class="reveal" style="max-width:780px"><span class="eyebrow"><span class="eyebrow-dot"></span> What we solve</span><h2 class="mt-16">The problems Unotag solves for <span class="gtext">{n}</span> brands</h2><p class="lead mt-16">Each problem below is something {n.lower()} brands tell us they handle by hand today, and what changes when the channel runs on Unotag.</p></div>
    <div class="iv mt-48">{media}<ol class="iv-list">{rows}</ol></div>
  </div>
</section>
<section class="section" style="background:var(--bg-2)">
  <div class="container">
    <div class="reveal" style="max-width:780px"><span class="eyebrow">Channel by channel</span><h2 class="mt-16">Insights and problems we solve across the {n.lower()} channel</h2></div>
    <div class="ivc-grid mt-48">{''.join(cards)}</div>{note}
  </div>
</section><!--/INDVALUE-->
"""


def inject(d, f=None, img=IMG, key=None):
    f = f or f"industries/{d['slug']}.html"
    h = open(f, encoding="utf-8").read()
    h = re.sub(r"<!--INDVALUE-->.*?<!--/INDVALUE-->\n?", "", h, flags=re.S)
    m = re.search(r'<section class="(?:industry|page)-hero">', h)
    i = m.start()
    j = h.index("</section>", i) + len("</section>\n")
    h = h[:j] + value_sections(d, img, key) + h[j:]
    open(f, "w", encoding="utf-8").write(h)


def new_page(d, rel=None, pre="../", shell=SHELL, parents=(), key=None):
    rel = rel or f"industries/{d['slug']}.html"
    key = key or d["slug"]
    src = open(shell, encoding="utf-8").read()
    head = src[:src.index("</nav>") + len("</nav>")]
    footer = src[src.index("<footer"):]
    url = SITE + rel
    n = d["name"]
    title = f"{n} Channel Loyalty and Incentive Programs | Unotag"
    desc = d["lead"][:300]
    head = re.sub(r"<title>.*?</title>", f"<title>{esc(title)}</title>", head, flags=re.S)
    for prop, val in (("og:title", title), ("og:description", desc), ("og:url", url),
                      ("og:image", f"{SITE}assets/img/industries/{key}-solved.webp")):
        head = re.sub(rf'<meta property="{prop}" content="[^"]*"', f'<meta property="{prop}" content="{esc(val)}"', head)
    head = re.sub(r'<meta name="description" content="[^"]*"', f'<meta name="description" content="{esc(desc)}"', head)
    head = re.sub(r'<meta name="keywords" content="[^"]*"', f'<meta name="keywords" content="{esc(n.lower())} loyalty program, {esc(n.lower())} dealer incentives, {esc(n.lower())} retailer schemes, {esc(n.lower())} channel partner program"', head)
    head = re.sub(r'<link rel="canonical" href="[^"]*"', f'<link rel="canonical" href="{url}"', head)
    head = re.sub(r'data-screen-label="[^"]*"', f'data-screen-label="Industry · {esc(n)}"', head)
    head = re.sub(r"<!--SEOSCHEMA-->.*?<!--SEOSCHEMA-->\n?", "", head, flags=re.S)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', "", head, flags=re.S)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": title, "description": desc, "inLanguage": "en-IN",
         "isPartOf": {"@id": SITE + "#website"}, "publisher": {"@id": SITE + "#organization"},
         "primaryImageOfPage": f"{SITE}assets/img/industries/{key}-solved.webp"},
        {"@type": "Service", "name": f"Channel loyalty and incentive programs for {n}", "provider": {"@id": SITE + "#organization"},
         "areaServed": {"@type": "Country", "name": "India"}, "audience": {"@type": "BusinessAudience", "audienceType": ", ".join(c[0] for c in d["channels"])}, "url": url},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
            *[{"@type": "ListItem", "position": i + 2, "name": pn, "item": SITE + pr} for i, (pn, pr) in enumerate(parents)],
            {"@type": "ListItem", "position": len(parents) + 2, "name": n, "item": url}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d["faqs"]]},
    ]}
    head = head.replace("</head>", f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n</head>', 1)
    faqs = "".join(f'<div class="faq-item reveal"><div class="faq-q">{q}</div><div class="faq-a">{a}</div></div>' for q, a in d["faqs"])
    prods = [("influencer-loyalty-program", "Influencer Loyalty Program", "pro-influencer"), ("retailer-incentive-program", "Retailer Incentive Program", "pro-retailer"),
             ("scheme-calculation", "Scheme Calculation Engine", "pro-scheme-calc"), ("scheme-completion", "Scheme Completion Booster", "pro-completion"),
             ("orders-and-ledgers", "Orders and Ledgers", "pro-orders-ledger"), ("sales-commission-calculator", "Sales Team Commission Calculator", "pro-commission")]
    pcards = "".join(f'<a class="card ind-prod" href="{pre}products/{s}.html"><img src="{pre}assets/img/products/{img}.webp" alt="Unotag {t}" width="720" height="720" loading="lazy" decoding="async"/><h4>{t}</h4><div style="margin-top:8px;color:var(--accent-2);font-size:14px;font-weight:600">Explore</div></a>' for s, t, img in prods)
    crumbs = "".join(f'<span class="breadcrumb-sep">/</span><a href="{pre}{pr}">{esc(pn)}</a>' for pn, pr in parents)
    body = f"""
<section class="industry-hero">
  <div class="hero-bg"><div class="grid-bg"></div></div>
  <div class="container" style="position:relative;z-index:1">
    <div class="breadcrumb"><a href="{pre}index.html">Home</a><span class="breadcrumb-sep">/</span><span>Industries</span>{crumbs}<span class="breadcrumb-sep">/</span><span style="color:var(--text)">{esc(n)}</span></div>
    <div class="reveal" style="max-width:820px">
      <span class="eyebrow"><span class="eyebrow-dot"></span> {esc(n)}</span>
      <h1 class="mt-24">Channel programs for <span class="gtext">{esc(n.lower())}.</span></h1>
      <p class="lead mt-24">{d['lead']}</p>
      <div class="row mt-32"><a class="btn btn-primary" href="{pre}contact.html">Book a Call</a><a class="btn btn-ghost" href="{pre}products/index.html">See products</a></div>
    </div>
  </div>
</section>
{value_sections(d, pre + "assets/img/industries/", key)}
<section class="section">
  <div class="container">
    <div class="reveal" style="max-width:760px"><span class="eyebrow">Products</span><h2 class="mt-16">What {esc(n.lower())} brands run on Unotag</h2></div>
    <div class="grid-3 mt-48">{pcards}</div>
  </div>
</section>
<section class="section" style="background:var(--bg-2);border-top:1px solid var(--line)">
  <div class="container" style="max-width:880px">
    <div class="reveal"><span class="eyebrow">FAQ</span><h2 class="mt-16">Frequently asked questions</h2></div>
    <div class="faq mt-32">{faqs}</div>
  </div>
</section>
<section class="section" style="padding:80px 0">
  <div class="container">
    <div class="reveal cta-banner">
      <h2>Make your {esc(n.lower())} channel a happy channel.</h2>
      <p style="font-size:17px;margin:16px auto 0;max-width:560px">Tell us how your channel is structured. We will show schemes, loyalty and incentives running on a sample of your own data.</p>
      <div class="row mt-32" style="justify-content:center"><a class="btn" style="background:var(--accent,#4338CA);color:#fff" href="{pre}contact.html">Book a Call</a><a class="btn" style="border:1px solid var(--line,#DDE3F5);color:var(--ink)" href="{pre}videos.html">Watch videos</a></div>
    </div>
  </div>
</section>
"""
    open(rel, "w", encoding="utf-8").write(head + body + footer)


def register_new():
    new = [d for d in INDUSTRIES if d.get("new")]
    files = [f for f in __import__("glob").glob("**/*.html", recursive=True) if not f.startswith(("scripts/", "overview/"))]
    files.append("scripts/blogkit.py")
    for f in files:
        h = open(f, encoding="utf-8", errors="ignore").read()
        o = h
        m = re.search(r'<a class="nav-dd-item" href="([^"]*)industries/apparel-hosiery\.html">.*?</a>', h, re.S)
        if m:
            pre = m.group(1)
            add = "".join(f'<a class="nav-dd-item" href="{pre}industries/{d["slug"]}.html"><div class="nav-dd-icon"></div><div><div class="nav-dd-title">{esc(d["name"])}</div><div class="nav-dd-sub">{esc(d["sub"])}</div></div></a>'
                          for d in new if f'industries/{d["slug"]}.html"><div class="nav-dd-icon">' not in h)
            h = h[:m.end()] + add + h[m.end():]
        m = re.search(r'<li><a href="([^"]*)industries/apparel-hosiery\.html">Apparel &amp; Hosiery</a></li>', h)
        if m:
            pre = m.group(1)
            add = "".join(f'<li><a href="{pre}industries/{d["slug"]}.html">{esc(d["name"])}</a></li>' for d in new if f'industries/{d["slug"]}.html">{esc(d["name"])}</a></li>' not in h)
            h = h[:m.end()] + add + h[m.end():]
        if h != o:
            open(f, "w", encoding="utf-8").write(h)
    s = open("sitemap.xml").read()
    s = re.sub(r"\s*<!--NEWIND-->.*?<!--/NEWIND-->", "", s, flags=re.S)
    block = "\n  <!--NEWIND-->" + "".join(f"\n  <url><loc>{SITE}industries/{d['slug']}.html</loc><changefreq>monthly</changefreq><priority>0.8</priority></url>" for d in new) + "\n  <!--/NEWIND-->"
    open("sitemap.xml", "w").write(s.replace("</urlset>", block + "\n</urlset>"))
    for f in ("llms.txt", "llms-full.txt"):
        t = open(f).read()
        t = re.sub(r"## Industries served\n.*?\n\n", "", t, flags=re.S)
        block = "## Industries served\n" + "".join(
            f"- [{d['name']}](https://unotags.com/industries/{d['slug']}.html): channels served: {', '.join(c[0] for c in d['channels'])}. Problems solved: {'; '.join(p[0] for p in d['problems'])}.\n" for d in INDUSTRIES) + "\n"
        i = t.index("## Contact")
        open(f, "w").write(t[:i] + block + t[i:])


def register_subs():
    """Building Materials sub-options in the Industries menu, a segments grid on
    the Building Materials page, sitemap and llms entries."""
    import glob
    order = ["electricals", "pipes-fittings", "plywood", "tiles", "cement", "tmt-steel", "adhesives", "hardware-fittings"]
    by = {d["slug"]: d for d in SUBS}
    files = [f for f in glob.glob("**/*.html", recursive=True) if not f.startswith(("scripts/", "overview/"))] + ["scripts/blogkit.py"]
    for f in files:
        h = open(f, encoding="utf-8", errors="ignore").read()
        o = h
        h = re.sub(r'<div class="nav-dd-group">(<a class="nav-dd-item"[^>]*building-materials\.html">.*?</a>)<div class="nav-dd-subs">.*?</div></div>', r"\1", h, flags=re.S)
        m = re.search(r'<a class="nav-dd-item" href="([^"]*)industries/building-materials\.html">.*?</a>', h, re.S)
        if m:
            pre = m.group(1)
            chips = "".join(f'<a href="{pre}industries/building-materials/{k}.html">{esc(by[k]["name"])}</a>' for k in order)
            h = h[:m.start()] + f'<div class="nav-dd-group">{m.group(0)}<div class="nav-dd-subs">{chips}</div></div>' + h[m.end():]
        if h != o:
            open(f, "w", encoding="utf-8").write(h)
    # segments grid on the Building Materials page
    f = "industries/building-materials.html"
    h = open(f, encoding="utf-8").read()
    h = re.sub(r"<!--BMSUBS-->.*?<!--/BMSUBS-->\n?", "", h, flags=re.S)
    cards = "".join(
        f'<a class="card bm-card" href="building-materials/{k}.html"><span class="bm-img"><img src="../assets/img/industries/{by[k]["img"]}-solved.webp" alt="A happy {esc(by[k]["name"].lower())} channel partner using Unotag" width="960" height="640" loading="lazy" decoding="async"/></span>'
        f'<h4>{esc(by[k]["name"])}</h4><p>{esc(by[k]["sub"])}</p><span class="bm-go">{esc(by[k]["problems"][0][1])}</span></a>' for k in order)
    block = f"""<!--BMSUBS--><section class="section">
  <div class="container">
    <div class="reveal" style="max-width:780px"><span class="eyebrow">Segments</span><h2 class="mt-16">Building materials, <span class="gtext">segment by segment</span></h2><p class="lead mt-16">Each segment has its own channel, its own influencers and its own problems. Choose yours.</p></div>
    <div class="bm-grid mt-48">{cards}</div>
  </div>
</section><!--/BMSUBS-->
"""
    j = h.index("<!--/INDVALUE-->") + len("<!--/INDVALUE-->\n")
    open(f, "w", encoding="utf-8").write(h[:j] + block + h[j:])
    sm = open("sitemap.xml").read()
    sm = re.sub(r"\s*<!--BMNEW-->.*?<!--/BMNEW-->", "", sm, flags=re.S)
    add = "".join(f"\n  <url><loc>{SITE}industries/building-materials/{d['slug']}.html</loc><changefreq>monthly</changefreq><priority>0.7</priority></url>"
                  for d in SUBS if f"industries/building-materials/{d['slug']}.html<" not in sm)
    open("sitemap.xml", "w").write(sm.replace("</urlset>", "\n  <!--BMNEW-->" + add + "\n  <!--/BMNEW-->\n</urlset>"))
    for f in ("llms.txt", "llms-full.txt"):
        t = open(f).read()
        t = re.sub(r"## Building materials segments\n.*?\n\n", "", t, flags=re.S)
        block = "## Building materials segments\n" + "".join(
            f"- [{by[k]['name']}](https://unotags.com/industries/building-materials/{k}.html): channels: {', '.join(c[0] for c in by[k]['channels'])}. Problems solved: {'; '.join(p[0] for p in by[k]['problems'])}.\n" for k in order) + "\n"
        i = t.index("## Contact")
        open(f, "w").write(t[:i] + block + t[i:])


# Industry guide posts (blog cluster, scripts/posts_ind_*.py): page -> segment word, 4th slug
GUIDES = {
    "industries/building-materials/electricals.html": ("electrical", "how-to-onboard-electricians-to-your-app"),
    "industries/building-materials/pipes-fittings.html": ("plumbing", "how-to-onboard-plumbers-to-your-app"),
    "industries/electronics.html": ("consumer-electronics", "how-to-onboard-technicians-and-installers-to-your-app"),
    "industries/solar-power-backup.html": ("solar-inverter", "how-to-onboard-solar-installers-to-your-app"),
    "industries/building-materials/plywood.html": ("plywood", "how-to-onboard-carpenters-to-your-app"),
    "industries/building-materials/hardware-fittings.html": ("hardware-fittings", "how-to-onboard-fabricators-to-your-app"),
    "industries/furniture-hardware.html": ("furniture-fittings", "furniture-fittings-retailer-strategy"),
    "industries/building-materials/adhesives.html": ("adhesives", "how-to-onboard-applicators-to-your-app"),
    "industries/building-materials/cement.html": ("cement", "how-to-onboard-masons-to-your-app"),
    "industries/building-materials/tmt-steel.html": ("tmt-steel", "how-to-onboard-contractors-and-bar-benders-to-your-app"),
    "industries/building-materials/tiles.html": ("tiles", "how-to-onboard-tile-masons-to-your-app"),
    "industries/automotive.html": ("auto-parts", "how-to-onboard-mechanics-to-your-app"),
    "industries/fmcg.html": ("fmcg", "how-to-onboard-kirana-retailers-to-your-app"),
    "industries/pharmaceuticals.html": ("pharma-trade", "how-to-onboard-chemists-to-your-app"),
    "industries/cosmetics.html": ("cosmetics", "how-to-onboard-beauty-advisors-and-salons-to-your-app"),
    "industries/chemicals-fertilizers.html": ("agrochemical-fertilizer", "how-to-onboard-agro-dealers-to-your-app"),
    "industries/animal-feed-veterinary.html": ("animal-feed", "how-to-onboard-feed-dealers-and-farmers-to-your-app"),
    "industries/apparel-hosiery.html": ("apparel", "apparel-retailer-strategy"),
    "industries/footwear.html": ("footwear", "footwear-retailer-strategy"),
}
SPECIAL_SLUGS = {"fmcg": ("how-to-create-fmcg-retailer-incentive-program", "fmcg-distributor-strategy"),
                 "pharma-trade": (None, "pharma-stockist-strategy"), "cosmetics": (None, "cosmetics-distributor-strategy")}


def add_guides():
    """Link each industry page to its four guide posts (only posts that exist)."""
    import glob, html as _h
    for page, (seg, fourth) in GUIDES.items():
        if not os.path.exists(page):
            continue
        create, dealer = SPECIAL_SLUGS.get(seg, (None, None))
        slugs = [create or f"how-to-create-{seg}-incentive-program", f"how-to-make-{seg}-incentive-program-successful",
                 dealer or f"{seg}-dealer-strategy", fourth]
        depth = page.count("/")
        pre = "../" * depth
        cards = []
        for sl in slugs:
            fp = f"blog/{sl}.html"
            if not os.path.exists(fp):
                continue
            src = open(fp, encoding="utf-8").read()
            t = re.search(r"<h1[^>]*>(.*?)</h1>", src, re.S)
            title = re.sub(r"<[^>]+>", "", t.group(1)).strip() if t else sl
            d = re.search(r'<meta name="description" content="([^"]*)"', src)
            desc = _h.unescape(d.group(1))[:150].rsplit(" ", 1)[0] + "..." if d else ""
            cards.append(f'<a class="card" href="{pre}blog/{sl}.html" style="display:block"><h4 style="font-size:16px">{title}</h4><p style="font-size:13.5px;margin-top:8px;color:var(--text-3)">{_h.escape(desc)}</p><div style="margin-top:10px;color:var(--accent-2);font-size:13px;font-weight:600">Read the guide</div></a>')
        h = open(page, encoding="utf-8").read()
        h = re.sub(r"<!--INDGUIDES-->.*?<!--/INDGUIDES-->\n?", "", h, flags=re.S)
        if cards:
            block = f"""<!--INDGUIDES--><section class="section">
  <div class="container">
    <div class="reveal" style="max-width:760px"><span class="eyebrow">Guides</span><h2 class="mt-16">Playbooks for this industry</h2></div>
    <div class="grid-2 mt-32">{''.join(cards)}</div>
  </div>
</section><!--/INDGUIDES-->
"""
            j = h.index("<!--/INDVALUE-->") + len("<!--/INDVALUE-->\n")
            h = h[:j] + block + h[j:]
        open(page, "w", encoding="utf-8").write(h)


if __name__ == "__main__":
    for d in INDUSTRIES:
        if d.get("new"):
            new_page(d)
        else:
            inject(d)
    BM = "industries/building-materials/"
    for d in SUBS:
        if d.get("new"):
            new_page(d, rel=f"{BM}{d['slug']}.html", pre="../../", shell=BM + "electricals.html",
                     parents=[("Building Materials", "industries/building-materials.html")], key=d["img"])
        else:
            inject(d, f=f"{BM}{d['slug']}.html", img="../../assets/img/industries/", key=d["img"])
    register_new()
    register_subs()
    add_guides()
    print("industries:", len(INDUSTRIES), "subs:", len(SUBS))
