#!/usr/bin/env python3
"""Renders the scheme-engine solution pages from data.

The nav, stylesheet links and footer are lifted from an existing solution
page so these pages can never drift from the sitewide chrome.

Usage: python3 scripts/build_solutions.py
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://unotags.com"
SHELL = os.path.join(ROOT, "solutions", "distributor-rewards-platform.html")

LINK = 'style="color:var(--accent);font-weight:600"'


import videos
import infographics as ig


def shell():
    src = open(SHELL, encoding="utf-8").read()
    head_tail = src[src.index('<link rel="icon"'):src.index("</nav>") + len("</nav>")]
    head_tail = re.sub(r'data-screen-label="[^"]*"', 'data-screen-label="Solution"', head_tail)
    footer = src[src.index("<footer"):]
    footer = re.sub(r"<!--FURTHERREADING-->.*?<!--/FURTHERREADING-->", "", footer, flags=re.S)
    return head_tail, footer


def strip(s):
    return re.sub(r"<[^>]+>", "", s)


def render(p):
    head_tail, footer = shell()
    url = f"{SITE}/solutions/{p['slug']}.html"
    title = f"{p['title']} | Unotag"
    ld = [
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Solutions", "item": SITE + "/solutions/retailer-loyalty-program.html"},
            {"@type": "ListItem", "position": 3, "name": p["name"], "item": url}]},
        {"@context": "https://schema.org", "@type": "Service", "name": p["name"], "description": p["desc"],
         "provider": {"@type": "Organization", "name": "Unotag", "url": SITE + "/"},
         "areaServed": "IN", "url": url, "serviceType": p["service_type"]},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}}
            for q, a in p["faqs"]]},
    ]
    if p.get("term"):
        ld.append({"@context": "https://schema.org", "@type": "DefinedTerm", "name": p["term"][0],
                   "description": p["term"][1], "url": url})
    out = ['<!doctype html>\n<html lang="en"><head><meta charset="utf-8"/><meta name="viewport" content="width=device-width,initial-scale=1"/>',
           f"<title>{title}</title>",
           f'<meta name="description" content="{p["desc"]}"/>',
           f'<meta name="keywords" content="{p["keywords"]}"/>',
           f'<link rel="canonical" href="{url}"/>',
           f'<meta property="og:title" content="{title}"/>',
           f'<meta property="og:description" content="{p["desc"]}"/>',
           f'<meta property="og:url" content="{url}"/>',
           '<meta property="og:type" content="website"/>',
           '<meta property="og:site_name" content="Unotag"/>',
           f'<meta property="og:image" content="{SITE}/assets/img/{p["img"][0]}"/>',
           '<meta name="twitter:card" content="summary_large_image"/>']
    out += [f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld]
    out.append(head_tail.lstrip("\n"))

    kpis = "".join(f'<div class="kpi"><div class="stat-num">{n}</div><div class="stat-label">{l}</div></div>' for n, l in p["kpis"])
    out.append(f"""<section class="industry-hero">
  <div class="hero-bg"><div class="grid-bg"></div></div>
  <div class="container" style="position:relative;z-index:1">
    <div class="breadcrumb"><a href="../index.html">Home</a><span class="breadcrumb-sep">/</span><span>Solutions</span><span class="breadcrumb-sep">/</span><span style="color:var(--text)">{p['name']}</span></div>
    <div class="reveal" style="max-width:820px">
      <span class="eyebrow"><span class="eyebrow-dot"></span> {p['name']}</span>
      <h1 class="mt-24">{p['h1']}</h1>
      <p class="lead mt-24">{p['lead']}</p>
      <div class="row mt-32"><a class="btn btn-primary" href="../contact.html">Book a Call →</a><a class="btn btn-ghost" href="../pricing.html">See pricing</a></div>
    </div>
    <div class="kpi-row">{kpis}</div>
  </div>
</section>""")

    eyebrow, h2, intro, points = p["why"]
    pts = "".join(
        f'<h4 style="font-size:16px{";margin-top:18px" if i else ""}">{t}</h4>'
        f'<p style="font-size:14.5px;color:var(--text-3);margin-top:6px;line-height:1.65">{d}</p>'
        for i, (t, d) in enumerate(points))
    out.append(f"""<section class="section">
  <div class="container">
    <div class="grid-2" style="gap:60px;align-items:center">
      <div class="reveal">
        <span class="eyebrow">{eyebrow}</span>
        <h2 class="mt-16">{h2}</h2>
        <p class="mt-16" style="font-size:16px;color:var(--text-2);line-height:1.7">{intro}</p>
        <div class="mt-24">{pts}</div>
      </div>
      <figure class="card" style="padding:0;overflow:hidden;margin:0"><img src="../assets/img/{p['img'][0]}" alt="{p['img'][1]}" loading="lazy" style="width:100%;height:auto;display:block"/></figure>
    </div>
  </div>
</section>""")

    for i, sec in enumerate(p["sections"]):
        bg = ' style="background:var(--bg-2)"' if i % 2 == 0 else ""
        head = (f'<div class="reveal" style="max-width:760px"><span class="eyebrow">{sec["eyebrow"]}</span>'
                f'<h2 class="mt-16">{sec["h2"]}</h2>'
                f'<p class="mt-16" style="font-size:16px;color:var(--text-2);line-height:1.7">{sec["intro"]}</p></div>')
        if "videos" in sec:
            body = f'<div class="yt-grid mt-48">' + "".join(videos.tile(v) for v in sec["videos"]) + "</div>" + videos.schema_script(sec["videos"])
        elif "cards" in sec:
            body = f'<div class="grid-{sec.get("cols", 4)} mt-48">' + "".join(
                f'<div class="feat-card" style="padding:24px"><h4 style="font-size:16px">{t}</h4>'
                f'<p style="font-size:14px;margin-top:8px;color:var(--text-3);line-height:1.6">{d}</p></div>'
                for t, d in sec["cards"]) + "</div>"
        else:
            cols, rows = sec["table"]
            body = ('<div class="mt-32" style="overflow-x:auto"><table class="data-table" style="width:100%;border-collapse:collapse;font-size:14.5px"><thead><tr>'
                    + "".join(f"<th>{c}</th>" for c in cols) + "</tr></thead><tbody>"
                    + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
                    + "</tbody></table></div>")
            if sec.get("note"):
                body += f'<p style="font-size:13px;color:var(--text-3);margin-top:12px">{sec["note"]}</p>'
        if sec.get("ig"):
            body = f'<div class="mt-32">{sec["ig"]}</div>' + body
        out.append(f'<section class="section"{bg}>\n  <div class="container">\n    {head}\n    {body}\n  </div>\n</section>')

    faqs = "".join(
        f'<div class="feat-card reveal" style="margin-top:14px"><h3 style="font-size:18px">{q}</h3>'
        f'<p style="font-size:15px;margin-top:10px;color:var(--text-3);line-height:1.65">{a}</p></div>'
        for q, a in p["faqs"])
    out.append(f"""<section class="section" style="background:var(--bg-2)">
  <div class="container" style="max-width:880px">
    <div class="reveal"><span class="eyebrow">FAQ</span><h2 class="mt-16">{p['faq_h']}</h2></div>
    <div class="mt-32">{faqs}</div>
  </div>
</section>""")

    reading = "".join(
        f'<a class="card" href="../blog/{slug}.html" style="display:block"><h4 style="font-size:16px">{t}</h4>'
        f'<p style="font-size:14px;margin-top:8px;color:var(--text-3)">{d}</p>'
        '<div style="margin-top:12px;color:var(--accent-2);font-size:13px;font-weight:600">Read →</div></a>'
        for slug, t, d in p["reading"])
    out.append(f"""<section class="section">
  <div class="container" style="max-width:1040px">
    <h2 style="font-size:22px">Further reading</h2>
    <div class="grid-3 mt-24">{reading}</div>
  </div>
</section>
<section class="section" style="padding:80px 0;padding-top:0">
  <div class="container">
    <div class="reveal cta-banner">
      <h2>{p['cta_h']}</h2>
      <p style="font-size:17px;margin:16px auto 0;max-width:560px">{p['cta_p']}</p>
      <div class="row mt-32" style="justify-content:center"><a class="btn" style="background:var(--accent,#4338CA);color:#fff" href="../contact.html">Book a Call →</a><a class="btn" style="border:1px solid var(--line,#DDE3F5);color:var(--ink)" href="../pricing.html">Pricing</a></div>
    </div>
  </div>
</section>""")
    out.append(footer)
    return "\n".join(out)


PAGES = [
{
 "slug": "dealer-scheme-engine",
 "name": "Dealer Scheme Engine",
 "service_type": "Dealer scheme calculation and management software",
 "title": "Dealer Scheme Engine: Scheme Calculation and Management Software for Channel Partners",
 "desc": "A dealer scheme engine that turns scheme circulars into live, calculated schemes: 16 configurable scheme kinds, eligibility by region and partner type, invoice feed from SAP, Oracle, Microsoft Dynamics, Tally, Zoho, ERPNext or any ERP, cost projection before launch, next-target view for every dealer, approvals and credit-note or UPI payout.",
 "keywords": "dealer scheme engine, dealer scheme calculation software, scheme management software, channel partner scheme management, dealer incentive calculation, trade scheme automation, scheme digitisation, retailer incentive program software",
 "img": ("tech-command-center.jpg", "A program team reviewing scheme performance and payouts on live dashboards"),
 "term": ("Dealer scheme engine", "Software that holds a manufacturer's trade schemes as configuration, reads dealer invoices, calculates what each dealer has earned under every scheme that applies to them, shows the dealer their progress and next target, and produces approved payouts as credit notes or bank transfers."),
 "h1": "A dealer scheme engine that calculates <span class=\"gtext\">every scheme, for every partner, every day.</span>",
 "lead": "A dealer scheme engine holds your trade schemes as configuration, reads invoices from your ERP, and works out what each dealer, retailer or channel partner has earned under every scheme that applies to them. Unotag adds the parts spreadsheets cannot: cost projection before launch, a next-target view in the partner's hand, an approval chain, and settlement by credit note or UPI.",
 "kpis": [("16", "Scheme kinds, configured not coded"), ("Minutes", "From circular to live scheme"), ("8", "Indian languages for scheme explanation"), ("48 hrs", "Sandbox with your schemes")],
 "why": ("Why an engine", "Schemes are written in a circular and <span class=\"gtext\">calculated in Excel.</span>",
   "Most Indian manufacturers run nine or ten dealer schemes at once. Each is announced as a PDF, tracked by sales officers in their own sheets, and settled by finance weeks after the period. Three things go wrong, and all three are calculation problems.",
   [("The dealer cannot see where they stand",
     "With several schemes running together, no dealer knows which purchase figure pays best. The scheme changes nothing if the dealer learns the result after the month has closed."),
    ("Finance cannot reconcile the payout",
     "Retroactive slabs, growth over last year, clubbed dealer codes and backdated schemes do not survive a shared spreadsheet. Disputes are settled by whoever kept the better sheet."),
    ("Nobody knows what a scheme will cost",
     "Schemes are launched on a guess and audited after the money is gone. An engine runs the draft scheme on real purchase history first. See <a href=\"scheme-audit.html\" " + LINK + ">scheme audit</a> and <a href=\"scheme-implementation.html\" " + LINK + ">scheme implementation</a> for the service side.")]),
 "sections": [
  {"eyebrow": "Capabilities", "h2": "What the scheme engine does",
   "intro": "Eight capabilities, in the order a scheme travels: from the circular, through calculation, to the dealer's phone and the finance ledger.",
   "cards": [
    ("Scheme circular to configuration", "Paste the circular. AI structures it into a scheme kind and a configuration with a live preview, which your team reviews and corrects before anything is saved."),
    ("16 scheme kinds, no code", "Quantity slabs, growth over last year, milestone blocks, collection, cash discount, short-window, new dealer, star rating, share of wallet, in-kind and more. New schemes are configuration."),
    ("Eligibility down to the dealer code", "Apply a scheme by state, district, region, sales office, partner type or price cluster, or upload a list of dealer codes. Old and new codes of the same dealer are clubbed."),
    ("Cost projection before launch", "Run the draft scheme on real purchase history to see what it would have cost and who would have earned, then adjust slabs before the circular goes out."),
    ("Invoice feed and trace", "Invoices arrive from SAP (all versions, including ECC, S/4HANA and Business One), Oracle, Microsoft Dynamics, Tally, Zoho, ERPNext, LOGIC ERP, eZee or any other ERP, or an Excel upload. Every result carries the list of invoices counted for that scheme, so a dispute is answered with documents."),
    ("Next target for every dealer", "Each dealer sees schemes earning now, schemes not yet qualified, and the next purchase figure at which something opens across all schemes together."),
    ("Approvals, holds and caps", "An approval chain, hold on defaulters, caps and manual overrides, with a payout ledger that records who changed what and why."),
    ("Credit note or UPI settlement", "Approved payouts leave as a credit-note file for your ERP or as UPI and bank transfers, with Section 194R values aggregated per partner."),
   ]},
  {"eyebrow": "Scheme kinds", "h2": "The scheme kinds the engine calculates",
   "intro": "These cover the schemes we see in building materials, electricals, paints, FMCG, lubricants and appliances. A circular usually maps to one kind; the unusual ones combine two.",
   "table": (["Scheme kind", "What it pays on", "Typical period"], [
     ["Quantity or value slab (QPS, TOD)", "Units or value bought, in rising slabs, retroactive or incremental", "Month or quarter"],
     ["Growth over last year", "Increase over the same period last year, in tiers", "Month, quarter"],
     ["Milestone blocks", "Lifting inside defined blocks of the month, to spread buying", "Blocks within a month"],
     ["Target achievement", "Percentage of an assigned target reached", "Month or quarter"],
     ["Collection and payment discipline", "Payments received against billing within terms", "Month"],
     ["Cash discount", "Days from billing to full payment, with first-in-first-out knock-off", "Per invoice"],
     ["Short-window or spurt scheme", "Purchases inside a few announced days", "2 to 7 days"],
     ["New dealer and revival", "First months of a new or reactivated dealer", "90 to 180 days"],
     ["Star rating or annual status", "Yearly standing built from volume, growth and discipline", "Year"],
     ["Share of wallet and product mix", "Share of premium or focus products in total purchase", "Month or quarter"],
     ["In-kind, gift and tour", "Gifts or trips at volume thresholds, with a cash alternative", "Quarter or season"],
     ["Retailer and counter-sales", "Sales made to or by retailers under the dealer", "Month"],
   ]),
   "note": "The <a href=\"../blog/types-of-dealer-schemes-india.html\" " + LINK + ">types of dealer schemes</a> guide explains each kind with mechanics and when to use it."},
  {"eyebrow": "Calculation made easy", "h2": "Incentive calculation stops being a month-end project",
   "intro": "Rules, invoice data and approvals usually live in separate spreadsheets. The engine puts them in one place, so dealer and retailer incentives are calculated every day and month end becomes an approval step.",
   "ig": ig.flow("How a scheme travels through the engine", [
    ("Circular", "Pasted as text; AI structures it, a person checks the preview"),
    ("Configuration", "One of 16 scheme kinds, eligibility by rule, codes clubbed"),
    ("One invoice feed", "SAP, Oracle, Dynamics, Tally, Zoho, ERPNext, LOGIC, eZee or Excel"),
    ("Daily calculation", "Every dealer, every live scheme, returns netted off"),
    ("Dealer sees it", "Progress, earnings and next target"),
    ("Approval", "Holds, caps and overrides in a payout ledger"),
    ("Settlement", "Credit note to the ERP or UPI payout"),
   ]),
   "cols": 3,
   "cards": [
    ("One feed for every scheme", "Invoices, returns and credit notes arrive once and every live scheme reads the same lines, so two schemes never count a dealer's purchases differently."),
    ("Recalculated daily", "Every dealer on every scheme is recalculated as invoices land. Returns and backdated schemes correct themselves before approval."),
    ("Circular examples as tests", "The worked examples printed in each circular are run as automated tests before go-live, so the configuration means what the commercial team meant."),
    ("Invoices behind every rupee", "Each result lists the invoices counted and excluded, with the reason. Disputes are answered with documents, not a rebuilt spreadsheet."),
    ("Retailers on the same rules", "Retailer schemes proved by distributor invoice, bill photo or product scan use the same configuration and approval ledger as dealer schemes."),
    ("Sales team incentives too", "The same invoices drive field sales incentives: invoices attributed to the salesperson on the invoice date, gates on target, premium mix and beat adherence, slabs, and manager roll-ups. See <a href=\"../blog/sales-incentive-calculation-software.html\" " + LINK + ">sales incentive calculation</a>."),
   ]},
  {"eyebrow": "Scheme completion", "h2": "More dealers complete the schemes they are in",
   "intro": "Most dealers who miss a slab miss it narrowly and never knew how close they were. The engine shows every dealer their position while there is still time to act, and points your field team at the dealers closest to a slab.",
   "ig": ig.progress("What a dealer sees on the 20th (illustrative)", [
    ("Quantity slab", 79, 100, "950 of 1,200 bags", "250 bags more: ₹6 a bag on all 1,200", "indigo"),
    ("Growth over last year", 95, 100, "₹9.4L vs ₹9.9L needed", "₹0.5L more earns 1% of value", "teal"),
    ("Cash discount", 70, 100, "2 of 3 invoices paid early", "Pay ₹1.8L by day 15 for ₹1,800", "amber"),
   ], "One combined next target: 250 more bags clears the slab and the growth gap together."),
   "cols": 4,
   "cards": [
    ("Daily progress", "Schemes earning now, schemes not yet qualified, and the invoices counted, in the dealer's app, on WhatsApp or inside your own app."),
    ("One combined next target", "The single purchase figure that opens the most value across all of a dealer's schemes, shown in rupees."),
    ("Near-miss nudges", "Dealers within reach of a slab near the end of a period get a short message with the gap, the reward and the deadline."),
    ("Sales officer focus list", "Dealers ranked by the volume they can realistically add to cross a slab, so visits go where a small push completes a scheme."),
    ("Reachable slabs", "Draft schemes are run on real purchase history before launch, so slabs are set where a meaningful share of dealers can reach them."),
    ("Milestone blocks", "Lifting rewarded across the month, not only at month end, keeps dealers working the scheme through the period."),
    ("Their own language", "Scheme positions explained in eight Indian languages, by text or voice, with a WhatsApp bot for scheme questions."),
    ("Fast, explained settlement", "Credit note or UPI soon after approval, with the working attached. Trust in the last payout makes the next scheme credible."),
   ]},
  {"eyebrow": "Integrations", "h2": "Works with the ERP and CRM you already use",
   "intro": "The engine reads invoices, returns, credit notes and customer masters from your systems and returns a credit-note file. Excel upload covers anything not yet integrated.",
   "cols": 3,
   "cards": [
    ("SAP, all versions", "ECC, S/4HANA and Business One."),
    ("Oracle and Microsoft Dynamics", "Oracle ERP and Microsoft Dynamics, including Business Central."),
    ("Tally, Zoho, ERPNext, LOGIC, eZee", "The ERPs most Indian distributors and mid-size brands run on."),
    ("Any CRM", "Salesforce, Zoho CRM, Microsoft Dynamics CRM and others, for customers, prospects and field activity."),
    ("SFA and DMS", "Beat visits, secondary sales and distributor stock where a scheme or sales plan needs them."),
    ("Excel upload", "A daily or weekly file of invoices and returns while an integration is being set up."),
   ]},
  {"eyebrow": "Watch", "h2": "See the scheme engine in action",
   "intro": "Short product videos: how the scheme calculator works, how every dealer sees their position, and how orders, ledgers and incentives sit on one app.",
   "videos": ["CQeowZplGLM", "AVrXhiBzRFU", "37_KJvACot0"]},
  {"eyebrow": "Who it serves", "h2": "One engine across the channel ecosystem",
   "intro": "The same engine calculates for every partner type. What changes is the proof of the transaction and the surface the partner sees.",
   "cols": 3,
   "cards": [
    ("Dealers and distributors", "Volume, growth, collection and cash-discount schemes on primary invoices from your ERP, settled by credit note."),
    ("Retailers and sub-dealers", "Purchase slabs and counter-sales schemes proved by distributor invoice, invoice photo or product scan, paid by UPI or rewards."),
    ("Channel partners and influencers", "Contractors, electricians, plumbers, painters and mechanics rewarded on verified product use, in their own language."),
    ("Franchisees", "Same-store growth, range and standards-linked incentives for franchise outlets and their counter staff."),
    ("Feet on street", "Field sales staff and promoters paid on verified visits, orders booked and outlets activated, daily or weekly."),
    ("Your own app, through the SDK", "Already have a dealer app? The <a href=\"incentive-sdk.html\" " + LINK + ">incentive SDK</a> puts schemes and incentives inside it while your app does everything else."),
   ]},
 ],
 "faq_h": "Dealer scheme engine: common questions",
 "faqs": [
  ("What is a dealer scheme engine?", "A dealer scheme engine is software that holds a manufacturer's trade schemes as configuration, reads dealer invoices, calculates what each dealer has earned under every scheme that applies to them, shows the dealer their progress and next target, and produces approved payouts as credit notes or bank transfers."),
  ("How is this different from scheme calculation in our ERP?", "An ERP prices the invoice. It does not usually hold period-based schemes with slabs, growth over last year or milestone blocks without custom development for each scheme, and it has no dealer-facing view. The engine takes invoices from the ERP, does the scheme calculation, and returns a credit-note file."),
  ("Can it calculate the schemes we already run?", "In most cases, yes. The engine has 16 configurable scheme kinds covering slab, growth, milestone, target, collection, cash discount, short-window, new dealer, star rating, share of wallet and in-kind schemes. Before go-live, every worked example in your circulars is reproduced by the engine as an automated test."),
  ("How quickly can a new scheme go live?", "Once the invoice feed and dealer master are connected, a new scheme is configuration. A circular can be structured, checked against cost projection and published to dealers in minutes rather than waiting for a development cycle."),
  ("How do dealers see their schemes?", "Through the Unotag app, WhatsApp, a web portal, or an SDK inside your existing dealer app. Dealers see schemes earning now, schemes not yet qualified, the next target, a calculator and the invoices counted. Earnings can be kept behind a tap, and every function can be switched on or off per sales office."),
  ("Does the engine handle retailers and field teams as well as dealers?", "Yes. The same engine runs retailer incentive programs, influencer programs, franchisee incentives and feet-on-street incentives. The proof changes, from ERP invoices to invoice photos, product scans or verified visits, and the calculation and payout rails stay the same."),
  ("Which ERPs and CRMs does the scheme engine integrate with?", "Unotag integrates with SAP (all versions, including ECC, S/4HANA and Business One), Oracle, Microsoft Dynamics, Tally, Zoho, ERPNext, LOGIC ERP, eZee or any other ERP, and with any CRM such as Salesforce, Zoho CRM or Microsoft Dynamics. Where an integration is not ready, invoices can be uploaded from Excel."),
  ("How does the engine help more dealers complete schemes?", "It recalculates every dealer daily, shows one combined next target in rupees across all their schemes, nudges dealers close to a slab before the period ends, and gives sales officers a focus list of the dealers closest to a slab."),
  ("Can it calculate sales team incentives as well?", "Yes. Field sales incentives run on the same invoice feed, with invoices attributed to the salesperson mapped on the invoice date, gates such as percentage of target and beat adherence, earning slabs and components, and manager roll-ups."),
  ("What does it cost?", "Unotag pricing is ₹30,000 to ₹3 lakh per month, set by monthly active users. Scheme payouts are funded by the brand and are separate."),
 ],
 "reading": [
  ("dealer-scheme-engine", "What a Dealer Scheme Engine Is", "The parts, how it differs from ERP and DMS, and the questions to ask a vendor."),
  ("retailer-dealer-incentive-calculation-made-easy", "Incentive Calculation Made Easy", "Seven changes that turn month-end scheme calculation into a daily, checked routine."),
  ("how-to-increase-dealer-scheme-completion", "Increasing Dealer Scheme Completion", "Eight levers that get more dealers over the slab, and how to measure it."),
 ],
 "cta_h": "Send us one scheme circular.",
 "cta_p": "We will configure it in a sandbox within 48 hours, reproduce the worked examples in your circular, and show what it would have cost on your last quarter.",
},
{
 "slug": "incentive-sdk",
 "name": "Scheme and Incentive SDK",
 "service_type": "Scheme and incentive SDK for mobile apps",
 "title": "Scheme and Incentive SDK: Add Dealer Schemes and Channel Incentives to Your Existing App",
 "desc": "An SDK that adds schemes, incentive calculation, progress and rewards to the dealer or retailer app you already have. Unotag manages the schemes and incentives for your channel ecosystem; your app keeps doing ordering, catalogue, ledger and service.",
 "keywords": "incentive SDK, loyalty SDK, rewards SDK for mobile app, dealer scheme SDK, channel partner incentives via app, add loyalty to existing app, dealer app scheme module, scheme management SDK",
 "img": ("fieldrep-visit.jpg", "A company representative showing a retailer the scheme screens inside the brand app on a tablet"),
 "term": ("Scheme and incentive SDK", "A software module embedded in a brand's existing dealer, retailer or field app that displays the schemes a partner is eligible for, their calculated progress, earnings and rewards, while the scheme rules, calculation and payouts are managed by the incentive platform behind it."),
 "h1": "Your app does the ordering. <span class=\"gtext\">Our SDK runs the schemes and incentives.</span>",
 "lead": "Many brands already have a dealer or retailer app for ordering, catalogue, ledger and service. The Unotag SDK adds a scheme and incentive module inside that app. We manage schemes, calculation, progress and payouts for your channel ecosystem; your app carries on with everything else, and your partners install nothing new.",
 "kpis": [("1 app", "Your partners keep the app they already use"), ("0", "App releases needed to launch a new scheme"), ("16", "Scheme kinds available inside the module"), ("1 engine", "Shared with WhatsApp and web")],
 "why": ("Why an SDK", "A second app is the <span class=\"gtext\">hardest thing to ask of a dealer.</span>",
   "A dealer who already orders on your app will not open another one to check a scheme. Building the scheme logic into your own app is the other option, and it turns every new scheme into a development request. The SDK avoids both.",
   [("Adoption comes with the host app",
     "The scheme screens sit where the partner already places orders, so scheme visibility reaches every active user of your app from the first day."),
    ("Schemes change without an app release",
     "Scheme rules, eligibility and calculation live on the Unotag platform. A new or revised scheme appears in the module as soon as it is published."),
    ("Your app team stays on your roadmap",
     "Slabs, growth tiers, clubbed codes, approvals and payouts are our problem. Your team integrates once and returns to ordering, catalogue and service. If you have no app yet, the <a href=\"dealer-scheme-engine.html\" " + LINK + ">scheme engine</a> also ships with our own app, WhatsApp and web portal.")]),
 "sections": [
  {"eyebrow": "Division of work", "h2": "What your app does, what the SDK does",
   "intro": "The boundary is simple: identity and commerce stay with you, schemes and incentives sit with us.",
   "table": (["Area", "Your existing app", "Unotag SDK and platform"], [
     ["Login and identity", "Authenticates the partner as it does today", "Receives the signed-in partner's identity from your app; no second login"],
     ["Ordering, catalogue, ledger, service", "Unchanged", "Not involved; can hand a suggested order to your order API"],
     ["Scheme rules and eligibility", "None", "Configured and managed on the Unotag platform"],
     ["Incentive calculation", "None", "Calculated by the scheme engine from your invoice feed"],
     ["Scheme screens", "Provides the entry point and branding", "Schemes that apply, progress, next target, calculator, invoices counted, earnings"],
     ["Payouts and rewards", "None", "Credit-note file, UPI, gift catalogue or cards, with approvals and tax aggregation"],
     ["Launching a new scheme", "No release needed", "Published from the admin panel"],
   ]),
   "note": "Platform and framework specifics are confirmed with your app team during technical scoping."},
  {"eyebrow": "Inside the module", "h2": "What partners see inside your app",
   "intro": "The same screens that run in Unotag's own app, in your branding, with each function switchable centrally or per sales office.",
   "cards": [
    ("My schemes", "Every scheme the partner is eligible for, grouped as earning now and not yet qualified."),
    ("Progress and next target", "Where the partner stands today and the next purchase figures at which something opens."),
    ("Calculator", "What a planned purchase would earn across all schemes, before the order is placed."),
    ("Invoices counted", "The invoices behind each scheme result, so the number can be checked."),
    ("Earnings and payout status", "What has been earned, approved and paid, kept behind a tap if you prefer."),
    ("Explanation in their language", "Each scheme explained in plain words in 8 Indian languages, in text or voice."),
    ("Rewards", "Redemption to UPI, gift catalogue or cards where the program pays in rewards rather than credit notes."),
    ("Order hand-off", "A suggested quantity passed to your own order flow, so the order stays in your system."),
   ]},
  {"eyebrow": "Who uses it", "h2": "Built for the whole channel ecosystem",
   "intro": "One integration serves whichever partners your app reaches.",
   "cols": 3,
   "cards": [
    ("Dealer and distributor apps", "Volume, growth, collection and cash-discount schemes beside the ordering screens."),
    ("Retailer apps", "Retailer incentive programs with slab progress, invoice proof and rewards."),
    ("Field and franchise apps", "Incentives for feet-on-street teams and franchise outlets inside the app they already report on."),
   ]},
 ],
 "faq_h": "Scheme and incentive SDK: common questions",
 "faqs": [
  ("What is a scheme and incentive SDK?", "It is a software module embedded in a brand's existing dealer, retailer or field app that shows the schemes a partner is eligible for, their calculated progress, earnings and rewards. The scheme rules, calculation and payouts are managed by the incentive platform behind the module, not by the host app."),
  ("We already have a dealer app. Do partners need a second app?", "No. The module sits inside your existing app. Partners sign in as they do today and find a schemes section alongside ordering. Unotag manages the schemes and incentives; your app does the other work."),
  ("Do we need an app release every time a scheme changes?", "No. Scheme rules, eligibility and calculation live on the Unotag platform, so a new or revised scheme appears in the module when it is published. An app release is needed only for the initial integration and for later SDK upgrades you choose to take."),
  ("How does the SDK know who the dealer is?", "Your app authenticates the partner and passes the signed-in identity to the module. There is no separate registration or login. The identity is matched to the dealer master used by the scheme engine."),
  ("Can orders placed from the scheme screens go to our system?", "Yes. When a partner acts on a suggested quantity, the module hands the order to your own order flow or order API, so ordering, credit checks and fulfilment stay in your system."),
  ("Which platforms does the SDK support?", "Platform and framework details depend on how your app is built and are confirmed with your app team during technical scoping. If an embedded module is not suitable, the same engine is available through Unotag's app, WhatsApp and a web portal."),
  ("What if we do not have an app at all?", "Then you do not need the SDK. The same scheme engine is delivered through Unotag's own app, WhatsApp and a web portal, and you can move to an embedded module later without changing the schemes."),
 ],
 "reading": [
  ("incentive-sdk-for-existing-mobile-app", "Incentive SDK for an Existing App", "How embedding works, who is responsible for what, and the questions to ask."),
  ("sdk-vs-white-label-app-vs-whatsapp-incentives", "SDK, White-Label App or WhatsApp", "A decision guide to the four ways of delivering channel incentives."),
  ("channel-partner-incentive-app", "Channel Partner Incentive App", "What a partner-facing incentive app must show, and what it should hide."),
 ],
 "cta_h": "Put schemes inside the app your dealers already use.",
 "cta_p": "Tell us what your app does today and which schemes you run. We will show the module working against a sandbox of your schemes.",
},
]


if __name__ == "__main__":
    for p in PAGES:
        assert os.path.exists(os.path.join(ROOT, "assets", "img", p["img"][0])), p["img"][0]
        path = os.path.join(ROOT, "solutions", p["slug"] + ".html")
        open(path, "w", encoding="utf-8").write(render(p))
        print("wrote", path)
