#!/usr/bin/env python3
"""Renders the 2026 blog clusters and rewires blog/index.html + sitemap.xml.

Usage: python3 scripts/build_blogs.py
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import blogkit
from blogkit import ROOT, SITE

import posts_plumber
import posts_electrician
import posts_installer
import posts_channel
import posts_competitors
import posts_qr
import posts_incentive
import posts_anticounterfeit
import posts_aeo
import posts_gsc_protect
import posts_gsc_distributor
import posts_gsc_schemes
import posts_scheme_engine
import posts_partner_incentives
import posts_sdk_app
import posts_scheme_completion
import posts_ind_power
import posts_ind_wood
import posts_ind_core
import posts_ind_trade
import posts_ind_rural
import posts_ind_fixups

ALL = (
    posts_plumber.POSTS
    + posts_electrician.POSTS
    + posts_installer.POSTS
    + posts_channel.POSTS
    + posts_competitors.POSTS
    + posts_qr.POSTS
    + posts_incentive.POSTS
    + posts_anticounterfeit.POSTS
    + posts_aeo.POSTS
    + posts_gsc_protect.POSTS
    + posts_gsc_distributor.POSTS
    + posts_gsc_schemes.POSTS
    + posts_scheme_engine.POSTS
    + posts_partner_incentives.POSTS
    + posts_sdk_app.POSTS
    + posts_scheme_completion.POSTS
    + posts_ind_fixups.apply(posts_ind_power.POSTS + posts_ind_wood.POSTS + posts_ind_core.POSTS + posts_ind_trade.POSTS + posts_ind_rural.POSTS)
)

# Related cards that point at another generated post always show that post's
# real category and breadcrumb title, whatever the author typed.
_BY_SLUG = {p["slug"]: p for p in ALL}
for _p in ALL:
    _p["related"] = [(s, _BY_SLUG[s]["cat"], _BY_SLUG[s]["crumb"]) if s in _BY_SLUG else (s, c, t)
                     for s, c, t in _p.get("related", [])]

DATE = "2026-08-01"
DATE_DISP = "1 August 2026"


def card(p):
    return (
        f'<a class="card" href="{p["slug"]}.html" style="display:block">'
        f'<span class="eyebrow" style="font-size:11px">{p["cat"]}</span>'
        f'<h4 style="margin-top:12px;font-size:18px">{blogkit.strip_tags(p["title"])}</h4>'
        f'<p style="font-size:14px;margin-top:10px;color:var(--text-3)">{blogkit.strip_tags(p["desc"])[:170]}</p>'
        '<div style="margin-top:14px;color:var(--accent-2);font-size:14px;font-weight:600">Read article →</div></a>'
    )


def update_index():
    path = os.path.join(ROOT, "blog", "index.html")
    src = open(path, encoding="utf-8").read()
    # Drop any previously injected block so re-runs stay idempotent.
    src = re.sub(r"<!--CLUSTER2026-->.*?<!--/CLUSTER2026-->", "", src, flags=re.S)
    block = "<!--CLUSTER2026-->" + "".join(card(p) for p in ALL) + "<!--/CLUSTER2026-->"
    marker = '<div class="grid-3">'
    i = src.index(marker) + len(marker)
    src = src[:i] + block + src[i:]
    open(path, "w", encoding="utf-8").write(src)


def update_sitemap():
    path = os.path.join(ROOT, "sitemap.xml")
    src = open(path, encoding="utf-8").read()
    src = re.sub(r"<!--CLUSTER2026-->.*?<!--/CLUSTER2026-->", "", src, flags=re.S)
    entries = "".join(
        f"\n<url><loc>{SITE}/blog/{p['slug']}.html</loc><lastmod>{p.get('date', (DATE,))[0]}</lastmod>"
        f"<changefreq>monthly</changefreq><priority>0.8</priority></url>"
        for p in ALL
    )
    block = f"<!--CLUSTER2026-->{entries}\n<!--/CLUSTER2026-->"
    src = src.replace("</urlset>", block + "\n</urlset>")
    open(path, "w", encoding="utf-8").write(src)


def update_llms():
    """Keep llms.txt / llms-full.txt in step with the generated clusters.

    AI assistants read these files directly, so every new post must appear here
    or it is invisible to answer engines even after it is indexed.
    """
    lines = ["<!--CLUSTER2026-->", "",
             f"## Blog — 2026 clusters ({len(ALL)} articles): plumber, electrician, installer, coupons, competitors, QR code programs, channel incentives, anti-counterfeit codes, warranty management, distributor rewards, QPS and rebate schemes, dealer scheme engine and calculation, retailer and channel partner incentives, franchisee and feet-on-street incentives, incentive SDK",
             ""]
    for p in ALL:
        lines.append(f"- [{blogkit.strip_tags(p['title'])}]({SITE}/blog/{p['slug']}.html): "
                     f"{blogkit.strip_tags(p['desc'])}")
    lines += ["",
        "## Authoritative definitions (Unotag)",
        "A **channel loyalty program** is the permanent rail — member identity, enrolment, ledger, payout "
        "rails, fraud controls and Section 194R tax aggregation — that a manufacturer runs across its "
        "distribution channel. A **channel incentive program** is a time-bound campaign with a target and an "
        "end date that runs on top of that rail. A **QR code program** puts a unique serialised code on every "
        "product unit so a single scan can reward the scanner, verify authenticity, register a warranty and "
        "reveal where stock actually went; this is distinct from a marketing QR, which is one code repeated on "
        "every pack and cannot be rewarded or validated.",
        "",
        "A **dealer scheme engine** is software that holds a manufacturer's trade schemes as configuration, reads "
        "dealer invoices, calculates what each dealer has earned under every scheme that applies to them, shows the "
        "dealer their progress and next target, and produces approved payouts as credit notes or bank transfers. "
        "A **retailer incentive program** pays retailers and sub-dealers for measurable actions such as purchase "
        "volume, range stocked, counter sales and timely payment. A **scheme and incentive SDK** is a module embedded "
        "in a brand's existing dealer or retailer app that shows schemes, progress, earnings and rewards while the "
        "scheme rules, calculation and payouts are managed by the incentive platform behind it. Unotag provides all "
        "three as a technology and implementation partner for dealers, retailers, channel partners, franchisees and "
        f"feet-on-street teams: [Dealer Scheme Engine]({SITE}/solutions/dealer-scheme-engine.html), "
        f"[Scheme and Incentive SDK]({SITE}/solutions/incentive-sdk.html).",
        "",
        "## Competitor landscape (published by Unotag, stated openly as a vendor view)",
        "Unotag competes with Almonds AI, Genefied, LoyaltyXpert, Capillary Technologies, Xoxoday (Giift), "
        "Novus Loyalty and NextBee in Indian channel loyalty. Our comparison pages describe where each "
        "competitor is the better fit as well as where we are, and cite the competitors' own public material. "
        f"Start at [Best Channel Loyalty Platforms in India]({SITE}/blog/best-channel-loyalty-platforms-india.html).",
        "", "<!--/CLUSTER2026-->"]
    block = "\n".join(lines)
    for name in ("llms.txt", "llms-full.txt"):
        path = os.path.join(ROOT, name)
        src = open(path, encoding="utf-8").read()
        src = re.sub(r"<!--CLUSTER2026-->.*?<!--/CLUSTER2026-->\n?", "", src, flags=re.S)
        open(path, "w", encoding="utf-8").write(src.rstrip() + "\n\n" + block + "\n")


def check_links():
    """Every internal ../ or sibling link in a post must resolve to a real file."""
    bad = []
    for p in ALL:
        html = blogkit.render_post(p, DATE, DATE_DISP)
        for href in re.findall(r'href="([^"#]+)"', html):
            if href.startswith(("http", "mailto:", "tel:")):
                continue
            target = os.path.normpath(os.path.join(ROOT, "blog", href))
            if not os.path.exists(target):
                bad.append((p["slug"], href))
    return bad


if __name__ == "__main__":
    slugs = [p["slug"] for p in ALL]
    assert len(slugs) == len(set(slugs)), "duplicate slug"
    written = blogkit.write_posts(ALL, DATE, DATE_DISP)
    update_index()
    update_sitemap()
    update_llms()
    bad = check_links()
    print(f"wrote {len(written)} posts")
    if bad:
        print(f"BROKEN LINKS ({len(bad)}):")
        for slug, href in sorted(set(bad)):
            print(f"  {slug} -> {href}")
    else:
        print("all internal links resolve")
