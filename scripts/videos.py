# -*- coding: utf-8 -*-
"""Unotag product videos (YouTube @unotag1777): one list used by the homepage
section, /videos.html, solution pages, blog posts and their VideoObject schema.
The chat widget in assets/site.js keeps its own copy of ids and titles."""
import html
import json

VIDEOS = [
    {"id": "aXyK01HGw0c", "title": "Make Your Business a Super Business", "secs": 95,
     "date": "2026-10-14T09:10:36-07:00",
     "desc": "Two brands, one market: the brand that puts its dealers, distributors, retailers, influencers and sales team on one app sees ledgers, orders, schemes, AI invoice checks, QR scan rewards and live demand by location, and wins the counter, the shelf and the market."},
    {"id": "5oFN2lsXkwo", "title": "One Platform For Your Channel", "secs": 94,
     "date": "2026-10-13T12:48:07-07:00",
     "desc": "An overview of Unotag: one platform for a brand's whole channel, covering orders, ledgers, dealer schemes, retailer incentives and payouts for dealers, retailers and channel partners."},
    {"id": "37_KJvACot0", "title": "Orders, Ledger, Incentives", "secs": 87,
     "date": "2026-10-13T12:46:06-07:00",
     "desc": "Unotag manages orders, ledgers and incentives for a brand's dealers and retailers, all on a single app."},
    {"id": "AVrXhiBzRFU", "title": "Every Dealer Always Knows", "secs": 95,
     "date": "2026-10-13T12:44:55-07:00",
     "desc": "How every dealer sees their scheme progress, what they have earned and the next target, so more dealers complete the schemes they are in."},
    {"id": "CQeowZplGLM", "title": "The Scheme Calculator", "secs": 86,
     "date": "2026-10-13T12:47:00-07:00",
     "desc": "The Unotag scheme calculator: how dealer and retailer scheme payouts are calculated from invoices, and how a dealer checks what more purchase would earn."},
]
BY_ID = {v["id"]: v for v in VIDEOS}


def thumb(vid, size="hqdefault"):
    return "https://i.ytimg.com/vi/%s/%s.jpg" % (vid, size)


def tile(vid, big=False):
    """Click-to-play YouTube embed; assets/site.js swaps it for the iframe."""
    v = BY_ID[vid]
    t = html.escape("Unotag - " + v["title"])
    return ('<figure class="yt-card%s" data-yt="%s" data-time="%d:%02d"><button class="yt-lite" type="button" data-yt="%s" aria-label="Play video: %s">'
            '<img src="%s" alt="%s" width="480" height="360" loading="lazy" decoding="async"/>'
            '<span class="yt-play">Play</span><span class="yt-time">%d:%02d</span></button>'
            '<figcaption><strong>%s</strong><span>%s</span></figcaption></figure>') % (
        " big" if big else "", vid, v["secs"] // 60, v["secs"] % 60, vid, t, thumb(vid, "maxresdefault" if big else "hqdefault"), t,
        v["secs"] // 60, v["secs"] % 60, html.escape(v["title"]), html.escape(v["desc"]))


def object_schema(vid, page_url=None):
    v = BY_ID[vid]
    d = {"@type": "VideoObject", "name": "Unotag - " + v["title"], "description": v["desc"],
         "thumbnailUrl": [thumb(vid, "maxresdefault"), thumb(vid)],
         "uploadDate": v["date"], "duration": "PT%dM%dS" % (v["secs"] // 60, v["secs"] % 60),
         "embedUrl": "https://www.youtube.com/embed/" + vid,
         "contentUrl": "https://www.youtube.com/watch?v=" + vid,
         "publisher": {"@id": "https://unotags.com/#organization"}}
    if page_url:
        d["url"] = page_url
    return d


def schema_script(ids, page_url=None):
    g = [object_schema(i, page_url) for i in ids]
    return '<script type="application/ld+json">%s</script>' % json.dumps(
        {"@context": "https://schema.org", "@graph": g}, ensure_ascii=False)


def blog_block(vid, intro):
    """An ("html", ...) block for blogkit posts."""
    return ("html", '<div class="yt-inline"><p>%s</p>%s</div>%s' % (intro, tile(vid), schema_script([vid])))
