#!/usr/bin/env python3
"""Renders /products/ (hub) and /products/<slug>.html from products_data.py.
Nav, stylesheets and footer are lifted from an existing solution page so the
chrome never drifts. Idempotent; also registers pages in sitemap and llms.

Usage: python3 scripts/build_products.py
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import videos
from products_data import PRODUCTS, ALSO

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
SITE = "https://unotags.com/"
SHELL = "solutions/distributor-rewards-platform.html"
ORG = {"@id": SITE + "#organization"}
IMG = "../assets/img/products/"


def shell():
    src = open(SHELL, encoding="utf-8").read()
    head_tail = src[src.index('<link rel="icon"'):src.index("</nav>") + len("</nav>")]
    footer = src[src.index("<footer"):]
    footer = re.sub(r"<!--FURTHERREADING-->.*?<!--/FURTHERREADING-->", "", footer, flags=re.S)
    return head_tail, footer


def strip(s):
    return re.sub(r"<[^>]+>", "", s)


def esc(s):
    return s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")


def head(title, desc, url, image, label, ld):
    head_tail, _ = shell()
    head_tail = re.sub(r'data-screen-label="[^"]*"', f'data-screen-label="{label}"', head_tail)
    return "\n".join([
        '<!doctype html>\n<html lang="en"><head><meta charset="utf-8"/><meta name="viewport" content="width=device-width,initial-scale=1"/>',
        f"<title>{esc(title)}</title>",
        f'<meta name="description" content="{esc(desc)}"/>',
        f'<link rel="canonical" href="{url}"/>',
        f'<meta property="og:title" content="{esc(title)}"/>',
        f'<meta property="og:description" content="{esc(desc)}"/>',
        f'<meta property="og:url" content="{url}"/>',
        '<meta property="og:type" content="website"/>',
        '<meta property="og:site_name" content="Unotag"/>',
        f'<meta property="og:image" content="{image}"/>',
        '<meta name="twitter:card" content="summary_large_image"/>',
        f'<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": ld}, ensure_ascii=False)}</script>',
        head_tail,
    ])


def cta(h, p):
    return f"""<section class="section" style="padding:80px 0">
  <div class="container">
    <div class="reveal cta-banner">
      <h2>{h}</h2>
      <p style="font-size:17px;margin:16px auto 0;max-width:600px">{p}</p>
      <div class="row mt-32" style="justify-content:center"><a class="btn" style="background:var(--accent,#4338CA);color:#fff" href="../contact.html">Book a Call</a><a class="btn" style="border:1px solid var(--line,#DDE3F5);color:var(--ink)" href="../videos.html">Watch videos</a></div>
    </div>
  </div>
</section>"""


def product_page(p, idx):
    url = f"{SITE}products/{p['slug']}.html"
    title = f"{p['name']}: {p['tagline'].rstrip('.')} | Unotag"
    desc = p["lead"][:300]
    img_abs = f"{SITE}assets/img/products/{p['img']}.webp"
    ld = [
        {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": title, "description": desc,
         "inLanguage": "en-IN", "isPartOf": {"@id": SITE + "#website"}, "publisher": ORG,
         "primaryImageOfPage": img_abs, "mainEntity": {"@id": url + "#product"}},
        {"@type": "SoftwareApplication", "@id": url + "#product", "name": "Unotag " + p["name"],
         "applicationCategory": "BusinessApplication", "operatingSystem": "Android, iOS, Web, WhatsApp",
         "description": p["lead"], "image": img_abs, "url": url, "publisher": ORG, "provider": ORG,
         "audience": {"@type": "BusinessAudience", "audienceType": p["for"]},
         "featureList": [f"{a}: {strip(b)}" for a, b in p["features"]],
         "offers": {"@type": "Offer", "priceCurrency": "INR", "price": "30000",
                    "description": "Platform pricing from ₹30,000 to ₹3,00,000 per month by monthly active users",
                    "url": SITE + "pricing.html"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
            {"@type": "ListItem", "position": 2, "name": "Products", "item": SITE + "products/"},
            {"@type": "ListItem", "position": 3, "name": p["name"], "item": url}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faqs"]]},
    ]
    if p.get("video"):
        ld.append(videos.object_schema(p["video"], url))
    _, footer = shell()
    feats = "".join(f'<div class="feat-card"><h4 style="font-size:16px">{a}</h4><p style="font-size:14px;margin-top:8px;color:var(--text-3);line-height:1.6">{b}</p></div>' for a, b in p["features"])
    pts = "".join(f"<li>{x}</li>" for x in p["points"])
    faqs = "".join(f'<div class="feat-card" style="margin-top:14px"><h3 style="font-size:18px">{q}</h3><p style="font-size:15px;margin-top:10px;color:var(--text-3);line-height:1.65">{a}</p></div>' for q, a in p["faqs"])
    links = "".join(f'<a class="card" href="{h}" style="display:block"><h4 style="font-size:16px">{t}</h4><div style="margin-top:10px;color:var(--accent-2);font-size:13px;font-weight:600">Read more</div></a>' for h, t in p["links"])
    others = [q for q in PRODUCTS if q["slug"] != p["slug"]]
    nxt = others[idx % len(others)], others[(idx + 1) % len(others)], others[(idx + 2) % len(others)]
    more = "".join(f'<a class="prod-mini" href="{q["slug"]}.html"><img src="{IMG}{q["img"]}.webp" alt="Unotag {esc(q["name"])}" width="96" height="96" loading="lazy" decoding="async"/><span><strong>{q["name"]}</strong><em>{q["tagline"]}</em></span></a>' for q in nxt)
    video = ""
    if p.get("video"):
        video = f"""<section class="section">
  <div class="container" style="max-width:900px">
    <span class="eyebrow">Watch</span><h2 class="mt-16">{videos.BY_ID[p['video']]['title']}</h2>
    <div class="mt-32">{videos.tile(p['video'], big=True)}</div>
  </div>
</section>"""
    body = f"""
<section class="section prod-hero">
  <div class="container">
    <div class="prod-hero-grid">
      <div>
        <div style="font-size:13px;color:var(--text-3)"><a href="../index.html" style="color:inherit">Home</a> / <a href="index.html" style="color:inherit">Products</a> / {p['name']}</div>
        <span class="eyebrow mt-16">{p['group']} &middot; {p['for']}</span>
        <h1 class="mt-16">{p['name']}</h1>
        <p class="lead mt-16 prod-tagline">{p['tagline']}</p>
        <p class="mt-16" style="font-size:16.5px;line-height:1.7;color:var(--text-2)">{p['lead']}</p>
        <ul class="prod-points mt-24">{pts}</ul>
        <div class="row mt-32"><a class="btn btn-primary" href="../contact.html">Book a demo</a><a class="btn" style="border:1px solid var(--line);color:var(--ink)" href="index.html">All products</a></div>
      </div>
      <figure class="prod-3d"><img src="{IMG}{p['img']}.webp" alt="{esc(p['for'])}: Unotag {esc(p['name'])}" width="720" height="720" fetchpriority="high"/></figure>
    </div>
  </div>
</section>
<section class="section" style="background:var(--bg-2)">
  <div class="container">
    <div style="max-width:760px"><span class="eyebrow">How it works</span><h2 class="mt-16">The {p['name'].lower()}, step by step</h2></div>
    {p['ig']()}
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="prod-split">
      <figure class="prod-photo"><img src="{IMG}photo-{p['photo']}.webp" alt="{esc(p['for'])} using Unotag" loading="lazy" decoding="async" width="960" height="640"/></figure>
      <div><span class="eyebrow">What's inside</span><h2 class="mt-16">Built for {p['for'].lower()}</h2><div class="grid-2 mt-32 prod-feats">{feats}</div></div>
    </div>
  </div>
</section>
{video}
<section class="section" style="background:var(--bg-2)">
  <div class="container" style="max-width:880px">
    <span class="eyebrow">FAQ</span><h2 class="mt-16">{p['name']}: common questions</h2>
    <div class="mt-32">{faqs}</div>
  </div>
</section>
<section class="section">
  <div class="container">
    <h2 style="font-size:22px">Read more</h2>
    <div class="grid-3 mt-24">{links}</div>
    <h2 style="font-size:22px;margin-top:56px">More Unotag products</h2>
    <div class="prod-minis mt-24">{more}</div>
  </div>
</section>
{cta('Every incentive, calculated and shown.', 'Dealers, retailers, channel partners and your sales team see the same numbers, every day. Send us one scheme or one sales plan and we will show it running on your data.')}
"""
    return head(title, desc, url, img_abs, "Product · " + p["name"], ld) + body + footer


HC_LABELS = [  # (label, detail, left %, top %) over the happy-channel diorama
    ("Brand", "Schemes set once, cost known before launch", 12, 19),
    ("Distributor", "DMS, secondary sales, rewards", 37, 35),
    ("Dealer", "Schemes, orders, ledger, next target", 55, 31),
    ("Retailer", "Slabs proved by bill photo or scan", 72, 42),
    ("Influencers", "Scan, earn UPI in seconds", 89, 37),
    ("Sales team", "Commissions, focus list, levels", 66, 86),
    ("One app", "App, WhatsApp or your app via SDK", 66, 9),
]


def hub():
    url = SITE + "products/"
    title = "Unotag Products: Channel Loyalty, Scheme Calculation, Sales Incentives, DMS and Dealer Management"
    desc = "Unotag products for a happy channel: influencer and channel partner loyalty, retailer and channel incentive programs, scheme calculation, sales commission calculator, gamified sales team, scheme completion, orders and ledgers, distributor and dealer management systems."
    img_abs = SITE + "assets/img/products/happy-channel.webp"
    ld = [
        {"@type": "CollectionPage", "@id": url + "#webpage", "url": url, "name": title, "description": desc,
         "inLanguage": "en-IN", "isPartOf": {"@id": SITE + "#website"}, "publisher": ORG, "primaryImageOfPage": img_abs},
        {"@type": "ItemList", "name": "Unotag products", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": p["name"], "url": f"{SITE}products/{p['slug']}.html"} for i, p in enumerate(PRODUCTS)]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
            {"@type": "ListItem", "position": 2, "name": "Products", "item": url}]},
        videos.object_schema("aXyK01HGw0c", url),
    ]
    _, footer = shell()
    chips = "".join(f'<div class="hc-chip" style="left:{x}%;top:{y}%"><strong>{l}</strong><span>{d}</span></div>' for l, d, x, y in HC_LABELS)
    chiplist = "".join(f"<li><strong>{l}</strong> {d}</li>" for l, d, _, _ in HC_LABELS)
    rows = []
    for i, p in enumerate(PRODUCTS):
        pts = "".join(f"<li>{x}</li>" for x in p["points"])
        rows.append(f"""<section class="section prod-row{' alt' if i % 2 else ''}" id="{p['slug']}">
  <div class="container">
    <div class="prod-row-grid">
      <a class="prod-3d small" href="{p['slug']}.html"><img src="{IMG}{p['img']}.webp" alt="Unotag {esc(p['name'])} for {esc(p['for'].lower())}" width="720" height="720" loading="lazy" decoding="async"/></a>
      <div>
        <span class="eyebrow"><span class="prod-num">{i + 1:02d}</span> {p['group']}</span>
        <h2 class="mt-16"><a href="{p['slug']}.html" style="color:inherit">{p['name']}</a></h2>
        <p class="lead mt-16 prod-tagline">{p['tagline']}</p>
        <p class="mt-16" style="font-size:15.5px;line-height:1.7;color:var(--text-2)">{p['lead']}</p>
        <ul class="prod-points mt-16">{pts}</ul>
        <p class="mt-24"><a href="{p['slug']}.html" style="color:var(--accent);font-weight:700">Explore {p['name']}</a></p>
      </div>
    </div>
  </div>
</section>""")
    index = "".join(f'<a href="#{p["slug"]}" class="prod-pill"><span>{i + 1:02d}</span>{p["name"]}</a>' for i, p in enumerate(PRODUCTS))
    also = "".join(f'<a class="prod-pill" href="{h}">{t}</a>' for h, t in ALSO)
    body = f"""
<section class="section prod-hero" style="padding-bottom:40px">
  <div class="container">
    <div style="max-width:820px"><span class="eyebrow">Products</span>
      <h1 class="mt-16">Everything your channel needs to be <span class="gtext">a happy channel.</span></h1>
      <p class="lead mt-16">Unotag calculates every single incentive and scheme, and shows it in a simple format to your dealers, channel partners, retailers and sales team. Loyalty, incentives, commissions, orders, ledgers, DMS and dealer management, on one platform connected to your ERP.</p>
    </div>
    <figure class="hc-diorama mt-48"><img src="{IMG}happy-channel.webp" alt="3D model of a happy channel: brand factory, distributor, dealer, retailer and tradesmen connected by Unotag, with rewards flowing along the path and a salesperson on a scooter" width="1440" height="960" fetchpriority="high"/>{chips}</figure>
    <ul class="hc-list">{chiplist}</ul>
    <div class="prod-index mt-32">{index}</div>
  </div>
</section>
<section class="section" style="background:var(--bg-2)">
  <div class="container">
    <div style="max-width:760px"><span class="eyebrow">The loop</span><h2 class="mt-16">How Unotag keeps every link in the channel happy</h2></div>
    <div class="ig ig-flow-wrap"><div class="ig-title">One loop, every partner</div><ol class="ig-flow">
      <li class="ig-step"><span class="ig-n">1</span><strong>Set it once</strong><span>Schemes, loyalty rules and sales plans configured without code</span></li>
      <li class="ig-step"><span class="ig-n">2</span><strong>Read your data</strong><span>SAP, Oracle, Microsoft Dynamics, Tally, Zoho, ERPNext, LOGIC, eZee, any CRM</span></li>
      <li class="ig-step"><span class="ig-n">3</span><strong>Calculate daily</strong><span>Every incentive for every partner and salesperson</span></li>
      <li class="ig-step"><span class="ig-n">4</span><strong>Show it simply</strong><span>Progress and next target on app, WhatsApp or your app</span></li>
      <li class="ig-step"><span class="ig-n">5</span><strong>Nudge to complete</strong><span>Near-miss alerts and sales focus lists</span></li>
      <li class="ig-step"><span class="ig-n">6</span><strong>Pay and recognise</strong><span>Credit note, UPI, rewards, levels and tiers</span></li>
    </ol></div>
    <div class="ig"><div class="ig-title">Who gets what</div><div class="ig-tiles">
      <div class="ig-tile indigo"><strong>Dealers</strong><span>Schemes, next target, orders, ledger</span></div>
      <div class="ig-tile teal"><strong>Retailers</strong><span>Slabs, bill-photo proof, UPI rewards</span></div>
      <div class="ig-tile amber"><strong>Influencers</strong><span>Scan, earn, tier up</span></div>
      <div class="ig-tile rose"><strong>Sales team</strong><span>Commissions, levels, focus list</span></div>
      <div class="ig-tile indigo"><strong>Distributors</strong><span>DMS, secondary schemes, rewards</span></div>
      <div class="ig-tile teal"><strong>Finance</strong><span>Approvals, credit notes, liability</span></div>
    </div></div>
  </div>
</section>
{motion_section()}
{''.join(rows)}
<section class="section" style="background:var(--bg-2)">
  <div class="container">
    <div style="max-width:760px"><span class="eyebrow">Watch</span><h2 class="mt-16">One platform for your channel, in 90 seconds</h2></div>
    <div class="yt-feature mt-32">{videos.tile('aXyK01HGw0c', big=True)}<div class="yt-side">{''.join(videos.tile(v) for v in ['5oFN2lsXkwo', '37_KJvACot0', 'AVrXhiBzRFU'])}</div></div>
  </div>
</section>
<section class="section">
  <div class="container">
    <span class="eyebrow">Also on the platform</span><h2 class="mt-16">Every other feature your channel and sales team need</h2>
    <div class="prod-index mt-32">{also}</div>
  </div>
</section>
{cta('Make your channel a happy channel.', 'Tell us which partners you want to motivate. We will show every product running on a sample of your own data.')}
"""
    return head(title, desc, url, img_abs, "Products", ld) + body + footer


def register():
    s = open("sitemap.xml").read()
    s = re.sub(r"\s*<!--PRODUCTS-->.*?<!--/PRODUCTS-->", "", s, flags=re.S)
    urls = [SITE + "products/"] + [f"{SITE}products/{p['slug']}.html" for p in PRODUCTS]
    block = "\n  <!--PRODUCTS-->" + "".join(f"\n  <url><loc>{u}</loc><changefreq>monthly</changefreq><priority>0.9</priority></url>" for u in urls) + "\n  <!--/PRODUCTS-->"
    s = s.replace("</urlset>", block + "\n</urlset>")
    open("sitemap.xml", "w").write(s)
    for f in ("llms.txt", "llms-full.txt"):
        t = open(f).read()
        t = re.sub(r"## Products\n.*?\n\n", "", t, flags=re.S)
        block = ("## Products\n- [All Unotag products](https://unotags.com/products/): Unotag calculates every incentive and scheme and shows it simply to dealers, channel partners, retailers and sales teams.\n"
                 + "".join(f"- [{p['name']}](https://unotags.com/products/{p['slug']}.html): {p['tagline']} {p['lead']}\n" for p in PRODUCTS) + "\n")
        i = t.index("## Contact")
        t = t[:i] + block + t[i:]
        open(f, "w").write(t)


def motion_html():
    """Looping motion explainer: invoice -> engine -> dealer's phone -> payout (CSS in styles.css .mo-*)."""
    return """<div class="mo" aria-label="How Unotag works: invoices from your ERP are calculated by the Unotag engine, shown on the dealer's phone with the next target, and settled by credit note or UPI">
  <div class="mo-col"><div class="mo-h"><span>1</span>Your ERP</div>
    <div class="mo-inv i1"><strong>Invoice 1041</strong><em>400 bags</em></div>
    <div class="mo-inv i2"><strong>Invoice 1058</strong><em>350 bags</em></div>
    <div class="mo-inv i3"><strong>Invoice 1066</strong><em>200 bags</em></div>
    <p class="mo-cap">SAP, Oracle, Dynamics, Tally, Zoho, ERPNext and more</p></div>
  <div class="mo-link"><i></i><i></i><i></i></div>
  <div class="mo-col"><div class="mo-h"><span>2</span>Unotag engine</div>
    <div class="mo-engine"><div class="mo-ring"></div><div class="mo-core"><strong>950</strong><em>bags counted</em></div></div>
    <div class="mo-rules"><b>Slab</b><b>Growth</b><b>Cash discount</b></div>
    <p class="mo-cap">Every scheme, every partner, every day</p></div>
  <div class="mo-link"><i></i><i></i><i></i></div>
  <div class="mo-col"><div class="mo-h"><span>3</span>Dealer's phone</div>
    <div class="mo-phone"><div class="mo-notch"></div>
      <div class="mo-row"><span>Quantity slab</span><em>950 / 1,200</em></div><div class="mo-bar"><i class="b1"></i></div>
      <div class="mo-row"><span>Growth</span><em>95%</em></div><div class="mo-bar"><i class="b2"></i></div>
      <div class="mo-next"><span>Next target</span><strong>250 bags</strong><em>unlocks ₹7,200</em></div>
      <div class="mo-toast">Only 250 bags to the next slab</div>
    </div>
    <p class="mo-cap">Same view for your sales officer</p></div>
  <div class="mo-link"><i></i><i></i><i></i></div>
  <div class="mo-col"><div class="mo-h"><span>4</span>Settlement</div>
    <div class="mo-pay p1"><strong>Credit note</strong><em>₹7,200 approved</em></div>
    <div class="mo-pay p2"><strong>UPI payout</strong><em>₹1,800 sent</em></div>
    <div class="mo-pay p3"><strong>Dealer happy</strong><em>Scheme completed</em></div>
    <p class="mo-cap">Approved with the invoices behind every rupee</p></div>
</div>"""


def motion_section(bg=""):
    return f"""<section class="section" id="how-unotag-works"{bg} style="padding:88px 0">
  <div class="container">
    <div class="reveal" style="max-width:780px"><span class="eyebrow"><span class="eyebrow-dot"></span> How it works</span><h2 class="mt-16">From invoice to a happy dealer, <span class="gtext">automatically.</span></h2><p class="lead mt-16">Invoices flow in from your ERP, every scheme is calculated, each dealer sees exactly how far he is from the next reward, and payouts settle with the working attached.</p></div>
    <div class="mt-48">{motion_html()}</div>
  </div>
</section>"""

CARD_VALUE = {  # animated overlay on homepage product photos: (label, value, bar %)
    "influencer-loyalty-program": ("Scan to UPI", "₹120 in seconds", 100),
    "retailer-incentive-program": ("Slab progress", "₹82,000 of ₹1L", 82),
    "channel-partner-loyalty": ("Tier", "Gold unlocked", 100),
    "channel-partner-incentive-program": ("Target", "104% achieved", 100),
    "scheme-calculation": ("Schemes", "Calculated daily", 100),
    "sales-commission-calculator": ("Payout so far", "₹23,500", 78),
    "gamified-sales-team": ("Level up", "Champion", 86),
    "scheme-completion": ("Next slab", "60 bags to go", 95),
    "orders-and-ledgers": ("Order placed", "Ledger updated", 100),
    "distributor-management-system": ("Secondary sales", "Captured today", 70),
    "dealer-management-system": ("New dealer", "KYC verified", 100),
}


def home_section():
    h = open("index.html", encoding="utf-8").read()
    h = re.sub(r"<!--HOMEPRODUCTS-->.*?<!--/HOMEPRODUCTS-->\n?", "", h, flags=re.S)
    cards = "".join(
        f'<a class="hp-card" href="products/{p["slug"]}.html" style="--d:{i * 0.45:.2f}s"><span class="hp-media"><img src="assets/img/products/{p["img"]}.webp" alt="Unotag {esc(p["name"])}" width="720" height="720" loading="lazy" decoding="async"/>'
        f'<span class="vo"><span class="vo-l">{CARD_VALUE[p["slug"]][0]}</span><strong>{CARD_VALUE[p["slug"]][1]}</strong><span class="vo-bar"><i style="--w:{CARD_VALUE[p["slug"]][2]}%"></i></span></span></span>'
        f'<span class="hp-group">{p["group"]}</span><strong>{p["name"]}</strong><em>{p["tagline"]}</em></a>' for i, p in enumerate(PRODUCTS))
    sec = f"""<!--HOMEPRODUCTS-->{motion_section()}
<section class="section" id="products" style="background:var(--bg-2);padding:88px 0">
  <div class="container">
    <div class="reveal" style="max-width:820px"><span class="eyebrow"><span class="eyebrow-dot"></span> Products</span><h2 class="mt-16">Every incentive and scheme, calculated and shown <span class="gtext">in a simple format.</span></h2><p class="lead mt-16">For your dealers, channel partners, retailers and sales team, on one platform connected to your ERP.</p></div>
    <div class="hp-grid mt-48">{cards}<a class="hp-card hp-all" href="products/index.html"><strong>See all products</strong><em>How Unotag keeps every link in your channel happy</em></a></div>
  </div>
</section><!--/HOMEPRODUCTS-->
"""
    anchor = '<section class="section wash-warm" id="ai-native"'
    h = h.replace(anchor, sec + anchor, 1)
    open("index.html", "w", encoding="utf-8").write(h)


if __name__ == "__main__":
    os.makedirs("products", exist_ok=True)
    open("products/index.html", "w", encoding="utf-8").write(hub())
    for i, p in enumerate(PRODUCTS):
        open(f"products/{p['slug']}.html", "w", encoding="utf-8").write(product_page(p, i))
    register()
    home_section()
    print("products:", len(PRODUCTS) + 1, "pages")
