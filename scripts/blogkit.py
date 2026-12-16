"""Shared renderer for unotags.com blog posts.

The site is plain static HTML with no build step; this module exists so that
newly written article clusters share one canonical template (nav, footer,
schema, FAQ markup) instead of being hand-copied. Content lives in
posts_*.py modules; run build_blogs.py to write the HTML.
"""
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://unotags.com"

AUTHORS = {
    "mohit": ("Mohit Ambani", "Director &amp; Co-founder", "Mohit Ambani", "Director & Co-founder"),
    "mehul": ("Mehul Jain", "Co-founder &amp; COO", "Mehul Jain", "Co-founder & COO"),
    "abhay": ("Abhay Singh", "CTO", "Abhay Singh", "CTO"),
}

NAV = """<nav class="nav">
  <div class="nav-inner">
    <a class="nav-logo" href="../index.html"><span class="nav-logo-mark"></span><span>unotag</span></a>
    <div class="nav-links">
      <div class="nav-dropdown">
        <span class="nav-dropdown-trigger">Industries <svg width="10" height="10" viewBox="0 0 12 12" fill="none"><path d="M3 4.5L6 7.5L9 4.5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg></span>
        <div class="nav-dropdown-menu">
          <div class="nav-dd-group"><a class="nav-dd-item" href="../industries/building-materials.html"><div class="nav-dd-icon"></div><div><div class="nav-dd-title">Building Materials</div><div class="nav-dd-sub">Paints, cement, tiles, plywood</div></div></a><div class="nav-dd-subs"><a href="../industries/building-materials/electricals.html">Electrical</a><a href="../industries/building-materials/pipes-fittings.html">Plumbing</a><a href="../industries/building-materials/plywood.html">Plywood</a><a href="../industries/building-materials/tiles.html">Tiles</a><a href="../industries/building-materials/cement.html">Cement</a><a href="../industries/building-materials/tmt-steel.html">TMT Steel</a><a href="../industries/building-materials/adhesives.html">Adhesives</a><a href="../industries/building-materials/hardware-fittings.html">Hardware Fittings</a></div></div>
          <a class="nav-dd-item" href="../industries/fmcg.html"><div class="nav-dd-icon"></div><div><div class="nav-dd-title">FMCG</div><div class="nav-dd-sub">Food, personal care, household</div></div></a>
          <a class="nav-dd-item" href="../industries/electronics.html"><div class="nav-dd-icon"></div><div><div class="nav-dd-title">Electronics</div><div class="nav-dd-sub">Appliances, devices, components</div></div></a>
          <a class="nav-dd-item" href="../industries/automotive.html"><div class="nav-dd-icon"></div><div><div class="nav-dd-title">Automotive Parts</div><div class="nav-dd-sub">Lubricants, batteries, tyres, spares</div></div></a>
          <a class="nav-dd-item" href="../industries/pharmaceuticals.html"><div class="nav-dd-icon"></div><div><div class="nav-dd-title">Pharmaceuticals</div><div class="nav-dd-sub">Chemists, stockists, OTC</div></div></a>
          <a class="nav-dd-item" href="../industries/cosmetics.html"><div class="nav-dd-icon"></div><div><div class="nav-dd-title">Cosmetics</div><div class="nav-dd-sub">Salons, advisors, counters</div></div></a>
          <a class="nav-dd-item" href="../industries/chemicals-fertilizers.html"><div class="nav-dd-icon"></div><div><div class="nav-dd-title">Chemicals &amp; Fertilizers</div><div class="nav-dd-sub">Agro-dealers, krishi kendras</div></div></a>
          <a class="nav-dd-item" href="../industries/apparel-hosiery.html"><div class="nav-dd-icon"></div><div><div class="nav-dd-title">Apparel &amp; Hosiery</div><div class="nav-dd-sub">MBOs, wholesalers, EBOs</div></div></a><a class="nav-dd-item" href="../industries/solar-power-backup.html"><div class="nav-dd-icon"></div><div><div class="nav-dd-title">Solar &amp; Power Backup</div><div class="nav-dd-sub">Inverters, batteries, solar panels</div></div></a><a class="nav-dd-item" href="../industries/footwear.html"><div class="nav-dd-icon"></div><div><div class="nav-dd-title">Footwear</div><div class="nav-dd-sub">MBOs, wholesalers, brand stores</div></div></a><a class="nav-dd-item" href="../industries/furniture-hardware.html"><div class="nav-dd-icon"></div><div><div class="nav-dd-title">Furniture Fittings &amp; Hardware</div><div class="nav-dd-sub">Hinges, handles, locks, laminates</div></div></a><a class="nav-dd-item" href="../industries/animal-feed-veterinary.html"><div class="nav-dd-icon"></div><div><div class="nav-dd-title">Animal Feed &amp; Veterinary</div><div class="nav-dd-sub">Cattle feed, supplements, vet supplies</div></div></a>
        </div>
      </div>
      <a href="../products/index.html">Products</a>
      <a href="../pricing.html">Pricing</a>
      <a href="../about.html">About</a>
      <a href="../careers.html">Careers</a>
      <a href="../blog/index.html">Blog</a>
      <a href="../case-studies/index.html">Case Studies</a>
      <a class="btn btn-primary" style="padding:10px 18px;font-size:14px" href="../contact.html">Book a Call</a>
    </div>
  </div>
</nav>"""

FOOTER = """<footer class="footer">
  <div class="container">
    <div class="footer-grid">
      <div><div class="nav-logo" style="font-size:22px"><span class="nav-logo-mark"></span><span>unotag</span></div><p style="font-size:14px;margin-top:16px;max-width:280px;color:#94A3B8">Channel loyalty, incentives and AI transformation — built for Indian enterprises.</p></div>
      <div><h5>Industries</h5><ul><li><a href="../industries/building-materials.html">Building Materials</a></li><li><a href="../industries/fmcg.html">FMCG</a></li><li><a href="../industries/electronics.html">Electronics</a></li><li><a href="../industries/automotive.html">Automotive Parts</a></li><li><a href="../industries/pharmaceuticals.html">Pharmaceuticals</a></li><li><a href="../industries/cosmetics.html">Cosmetics</a></li><li><a href="../industries/chemicals-fertilizers.html">Chemicals &amp; Fertilizers</a></li><li><a href="../industries/apparel-hosiery.html">Apparel &amp; Hosiery</a></li><li><a href="../industries/solar-power-backup.html">Solar &amp; Power Backup</a></li><li><a href="../industries/footwear.html">Footwear</a></li><li><a href="../industries/furniture-hardware.html">Furniture Fittings &amp; Hardware</a></li><li><a href="../industries/animal-feed-veterinary.html">Animal Feed &amp; Veterinary</a></li></ul></div>
      <div><h5>Platform</h5><ul><li><a href="../platform.html">Platform Overview</a></li><li><a href="../solutions/dealer-scheme-engine.html">Scheme Engine</a></li><li><a href="../solutions/incentive-sdk.html">Incentive SDK</a></li><li><a href="../features/qr-programs.html">QR Programs</a></li><li><a href="../features/invoice-incentives.html">Invoice Incentives</a></li><li><a href="../features/dealer-incentives.html">Dealer Incentives</a></li><li><a href="../features/dealer-ordering.html">Dealer Ordering</a></li><li><a href="../features/ai-tools.html">AI &amp; Voice</a></li><li><a href="../features/whatsapp-portal.html">WhatsApp Portal</a></li></ul></div>
      <div><h5>Solutions</h5><ul><li><a href="../solutions/retailer-loyalty-program.html">Retailer Loyalty</a></li><li><a href="../solutions/distributor-rewards-platform.html">Distributor Rewards</a></li><li><a href="../solutions/influencer-loyalty-program.html">Influencer Loyalty</a></li><li><a href="../solutions/anti-counterfeit.html">Anti-Counterfeit</a></li><li><a href="../solutions/supply-chain-traceability.html">Traceability</a></li><li><a href="../solutions/digital-warranty-management.html">Digital Warranty</a></li><li><a href="../solutions/sales-incentive-programs.html">Sales Incentives</a></li><li><a href="../solutions/channel-partner-engagement.html">Partner Engagement</a></li></ul></div>
      <div><h5>Company</h5><ul><li><a href="../about.html">About</a></li><li><a href="../pricing.html">Pricing</a></li><li><a href="../careers.html">Careers</a></li><li><a href="../contact.html">Contact</a></li><li><a href="../blog/index.html">Blog</a></li><li><a href="../case-studies/index.html">Case Studies</a></li><li><a href="../tools/index.html">Free Tools</a></li><li><a href="../glossary/index.html">Glossary</a></li><li><a href="../privacy.html">Privacy</a></li><li><a href="../terms.html">Terms</a></li><li><a href="../security.html">Security</a></li></ul></div>
    </div>
    <div class="footer-bottom"><span>© 2026 Unotag Technologies Pvt Ltd</span><span>support@unomok.com</span></div>
  </div>
</footer>"""


def esc(s):
    return html.escape(s, quote=True)


_DIMS = {}


def dims(src):
    """Real pixel size of an asset, so width/height attributes prevent layout shift."""
    if src in _DIMS:
        return _DIMS[src]
    path = os.path.join(ROOT, "assets", "img", src)
    w = h = None
    try:
        import subprocess

        out = subprocess.run(
            ["sips", "-g", "pixelWidth", "-g", "pixelHeight", path],
            capture_output=True, text=True, check=True,
        ).stdout
        w = int(re.search(r"pixelWidth: (\d+)", out).group(1))
        h = int(re.search(r"pixelHeight: (\d+)", out).group(1))
    except Exception:
        w, h = 1536, 1024
    _DIMS[src] = (w, h)
    return w, h


def strip_tags(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s)).strip()


# ---------- content blocks ----------
PROSE = 'style="font-size:16px;line-height:1.75;color:var(--text-2,#334155)"'


def render_blocks(blocks):
    out = []
    buf = []

    def flush():
        if buf:
            out.append(f'<div class="mt-16" {PROSE}>' + "".join(buf) + "</div>")
            buf.clear()

    for kind, val in blocks:
        if kind == "h2":
            flush()
            out.append(f'<h2 class="mt-48" style="font-size:26px">{val}</h2>')
        elif kind == "h3":
            flush()
            out.append(f'<h3 class="mt-32" style="font-size:19px">{val}</h3>')
        elif kind == "p":
            buf.append(f'<p class="mt-16">{val}</p>' if buf else f"<p>{val}</p>")
        elif kind == "ul":
            buf.append('<ul class="mt-16">' + "".join(f"<li>{i}</li>" for i in val) + "</ul>")
        elif kind == "ol":
            buf.append('<ol class="mt-16">' + "".join(f"<li>{i}</li>" for i in val) + "</ol>")
        elif kind == "num":
            flush()
            items = "".join(
                f'<div class="usecase"><div class="usecase-num">{n}</div><div>'
                f'<h4 style="font-size:17px">{h}</h4>'
                f'<p style="font-size:14px;color:var(--text-3);margin-top:6px;line-height:1.65">{b}</p>'
                "</div></div>"
                for n, (h, b) in enumerate(val, 1)
            )
            out.append(f'<div class="usecase-list mt-24">{items}</div>')
        elif kind == "table":
            flush()
            head, rows = val
            th = "".join(f"<th>{c}</th>" for c in head)
            tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
            out.append(
                '<div class="mt-24" style="overflow-x:auto"><table class="data-table" '
                'style="width:100%;border-collapse:collapse;font-size:14.5px">'
                f"<thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>"
            )
        elif kind == "answer":
            flush()
            out.append(
                '<div class="feat-card mt-24" style="border-left:4px solid var(--accent-2,#4F46E5)">'
                f'<p style="font-size:17px;line-height:1.7;color:var(--ink);margin:0"><strong>{val}</strong></p></div>'
            )
        elif kind == "takeaways":
            flush()
            lis = "".join(f"<li>{i}</li>" for i in val)
            out.append(
                '<div class="feat-card mt-32" style="background:var(--surface-2,#F8FAFF)">'
                '<h3 style="font-size:16px">Key takeaways</h3>'
                f'<ul class="mt-16" style="font-size:14.5px;line-height:1.7;color:var(--text-2,#334155)">{lis}</ul></div>'
            )
        elif kind == "img":
            flush()
            src, alt, cap = val
            iw, ih = dims(src)
            out.append(
                f'<figure class="mt-32" style="margin:0"><img src="../assets/img/{src}" alt="{esc(alt)}" '
                f'width="{iw}" height="{ih}" loading="lazy" decoding="async" '
                f'style="width:100%;border-radius:16px;border:1px solid var(--line,#DDE3F5)"/>'
                f'<figcaption style="font-size:13px;color:var(--text-3);margin-top:10px;text-align:center">{cap}</figcaption></figure>'
            )
        elif kind == "html":
            flush()
            out.append(val)
    flush()
    return "\n    ".join(out)


def faq_html(faqs):
    return "\n".join(
        '<div class="feat-card" style="margin-top:14px">'
        f'<h3 style="font-size:17px">{q}</h3>'
        f'<p style="font-size:14px;margin-top:8px;color:var(--text-3);line-height:1.6">{a}</p></div>'
        for q, a in faqs
    )


def render_post(p, date="2026-08-01", date_disp="1 August 2026"):
    slug = p["slug"]
    url = f"{SITE}/blog/{slug}.html"
    title = p["title"]
    desc = p["desc"]
    author_name, author_role, a_plain, a_role_plain = AUTHORS[p.get("author", "mohit")]
    hero = p.get("hero")
    hero_url = f"{SITE}/assets/img/{hero[0]}" if hero else f"{SITE}/assets/unotag-logo.jpg"

    article_ld = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": strip_tags(title),
        "description": strip_tags(desc),
        "datePublished": date,
        "dateModified": date,
        "author": {
            "@type": "Person",
            "name": a_plain,
            "jobTitle": a_role_plain,
            "worksFor": {"@type": "Organization", "name": "Unotag", "url": f"{SITE}/"},
            "url": f"{SITE}/about.html",
        },
        "publisher": {"@type": "Organization", "name": "Unotag", "url": f"{SITE}/"},
        "mainEntityOfPage": url,
    }
    if hero:
        hw, hh = dims(hero[0])
        article_ld["image"] = {
            "@type": "ImageObject",
            "url": hero_url,
            "width": hw,
            "height": hh,
            "caption": strip_tags(hero[1]),
        }

    crumb_ld = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": f"{SITE}/blog/"},
            {"@type": "ListItem", "position": 3, "name": strip_tags(p["crumb"]), "item": url},
        ],
    }
    extra_ld = []
    if p.get("howto"):
        extra_ld.append({
            "@context": "https://schema.org", "@type": "HowTo",
            "name": strip_tags(p["howto"]["name"]),
            "description": strip_tags(desc),
            "step": [
                {"@type": "HowToStep", "position": i + 1,
                 "name": strip_tags(n), "text": strip_tags(t)}
                for i, (n, t) in enumerate(p["howto"]["steps"])
            ],
        })
    if p.get("term"):
        extra_ld.append({
            "@context": "https://schema.org", "@type": "DefinedTerm",
            "name": p["term"]["name"],
            "description": strip_tags(p["term"]["definition"]),
            "inDefinedTermSet": {
                "@type": "DefinedTermSet", "name": "Unotag Channel Loyalty Glossary",
                "url": f"{SITE}/glossary/",
            },
        })

    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": strip_tags(q),
                "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)},
            }
            for q, a in p["faqs"]
        ],
    }

    hero_img_html = ""
    if hero:
        hw, hh = dims(hero[0])
        hero_img_html = (
            f'\n    <figure style="margin:28px 0 0"><img src="../assets/img/{hero[0]}" '
            f'alt="{esc(hero[1])}" width="{hw}" height="{hh}" fetchpriority="high" decoding="async" '
            f'style="width:100%;border-radius:18px;border:1px solid var(--line,#DDE3F5)"/></figure>'
        )

    related = "".join(
        f'<a class="card" href="{s}.html" style="display:block">'
        f'<span class="eyebrow" style="font-size:11px">{c}</span>'
        f'<h4 style="margin-top:10px;font-size:16px">{t}</h4>'
        '<div style="margin-top:12px;color:var(--accent-2);font-size:13px;font-weight:600">Read →</div></a>'
        for s, c, t in p["related"]
    )

    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"/><meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>{esc(strip_tags(title))}</title>
<meta name="description" content="{esc(strip_tags(desc))}"/>
<meta name="keywords" content="{esc(p['keywords'])}"/>
<link rel="canonical" href="{url}"/>
<meta property="og:title" content="{esc(strip_tags(title))}"/>
<meta property="og:description" content="{esc(strip_tags(desc))}"/>
<meta property="og:url" content="{url}"/>
<meta property="og:type" content="article"/>
<meta property="og:site_name" content="Unotag"/>
<meta property="og:image" content="{hero_url}"/>
<meta property="og:image:alt" content="{esc(hero[1]) if hero else 'Unotag channel loyalty platform'}"/>
<meta name="twitter:card" content="summary_large_image"/>
<script type="application/ld+json">{json.dumps(article_ld)}</script>
<script type="application/ld+json">{json.dumps(crumb_ld)}</script>
<script type="application/ld+json">{json.dumps(faq_ld)}</script>
{"".join(f'<script type="application/ld+json">{json.dumps(x)}</script>' for x in extra_ld)}
<link rel="icon" type="image/svg+xml" href="../favicon.svg"/>
<link rel="preconnect" href="https://fonts.googleapis.com"/><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;600&display=swap" rel="stylesheet"/>
<link rel="stylesheet" href="../assets/styles.css"/><link rel="stylesheet" href="../assets/pages.css"/>
<script defer src="/_vercel/insights/script.js"></script>
</head><body data-screen-label="Blog · {esc(strip_tags(p['crumb']))}">
{NAV}
<article>
<section class="industry-hero" style="padding-bottom:40px">
  <div class="hero-bg"><div class="grid-bg"></div></div>
  <div class="container" style="position:relative;z-index:1;max-width:860px">
    <div class="breadcrumb"><a href="../index.html">Home</a><span class="breadcrumb-sep">/</span><a href="index.html">Blog</a><span class="breadcrumb-sep">/</span><span style="color:var(--text)">{p['crumb']}</span></div>
    <span class="eyebrow"><span class="eyebrow-dot"></span> {p['cat']}</span>
    <h1 class="mt-24" style="font-size:clamp(32px,4.4vw,48px)">{p['h1']}</h1>
    <p class="lead mt-24">{p['lead']}</p>
    <div class="post-byline" style="margin-top:18px;font-size:13.5px;color:var(--text-3)">By <a href="../about.html" style="color:var(--accent-2);font-weight:600;text-decoration:none">{author_name}</a>, {author_role}, Unotag &middot; Updated {date_disp}</div>{hero_img_html}
  </div>
</section>
<section class="section" style="padding-top:30px">
  <div class="container" style="max-width:860px">

    {render_blocks(p['blocks'])}

    <h2 class="mt-48" style="font-size:26px">Frequently asked questions</h2>
    <div class="mt-16">{faq_html(p['faqs'])}</div>

    <div class="mt-48 cta-banner" style="padding:44px 40px">
      <h3>{p.get('cta_h', 'Want this running for your brand?')}</h3>
      <p>{p.get('cta_p', 'Unotag mirrors your channel structure in a sandbox within 48 hours — your SKUs, your slabs, your states.')}</p>
      <div class="row mt-24" style="justify-content:center"><a class="btn btn-light" href="../contact.html">Book a Call →</a><a class="btn btn-ghost" href="../tools/index.html">Try the free tools</a></div>
    </div>

    <h2 class="mt-48" style="font-size:22px">Related reading</h2>
    <div class="grid-3 mt-24">{related}</div>
  </div>
</section>
</article>
{FOOTER}
<script src="../assets/site.js"></script>
</body></html>
"""


def write_posts(posts, date="2026-08-01", date_disp="1 August 2026"):
    written = []
    for p in posts:
        path = os.path.join(ROOT, "blog", p["slug"] + ".html")
        with open(path, "w", encoding="utf-8") as f:
            d, dd = p.get("date", (date, date_disp))
            f.write(render_post(p, d, dd))
        written.append(path)
    return written
