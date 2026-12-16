#!/usr/bin/env python3
"""Homepage motion layer: rotating real-photo hero (a happy dealer, retailer,
influencer, channel partner or sales executive, random on every visit) and
motion-graphic industry cards. Idempotent, marker-delimited. CSS in styles.css
(.hp-hero*, .vm*), behaviour in site.js (heroRotate)."""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

HERO = [  # (file, who, alt, event title, event detail)
    ("dealer", "Dealer", "A happy dealer in his building-materials showroom checking scheme progress on his phone",
     "Scheme completed", "₹7,200 credit note approved"),
    ("retailer", "Retailer", "A happy retailer behind the counter of his hardware store holding his phone",
     "Slab reached", "2% bonus on ₹1,00,000 purchase"),
    ("influencer", "Influencer", "A happy electrician on a residential site smiling at his phone after a reward",
     "Scan rewarded", "₹120 sent to UPI in seconds"),
    ("partner", "Channel partner", "A happy distributor in her warehouse office holding a tablet",
     "Gold tier unlocked", "Higher earn rate from this month"),
    ("sales", "Sales team", "A happy field sales executive on a market street smiling at his phone",
     "Champion level", "108% of quarterly target"),
]

INDUSTRIES = [  # (href, name, sub, who, action, value, bar %, foot label, foot value)
    ("building-materials", "Building Materials", "Paints, cement, tiles, plywood, sanitaryware, electricals.", "Mason", "scans a bag", "₹10 UPI", 78, "Dealer slab", "950 / 1,200 bags"),
    ("fmcg", "FMCG", "Food, personal care, home care, dairy, beverages.", "Retailer", "uploads bill", "1.5% bonus", 86, "Monthly slab", "₹86,000 / ₹1L"),
    ("electronics", "Electronics", "Appliances, lighting, wires, components.", "Electrician", "installs and scans", "Warranty + ₹50", 64, "Installer tier", "Silver to Gold"),
    ("automotive", "Automotive Parts", "Lubricants, batteries, tyres, spares, filters.", "Mechanic", "scans a pack", "₹25 UPI", 72, "Garage target", "36 / 50 packs"),
    ("pharmaceuticals", "Pharmaceuticals", "Chemists, stockists, OTC counters.", "Chemist", "orders the range", "Range bonus", 90, "Focus SKUs", "9 / 10 stocked"),
    ("cosmetics", "Cosmetics", "Salons, beauty advisors, counters.", "Advisor", "logs a sale", "Daily incentive", 58, "Weekly target", "58% done"),
    ("chemicals-fertilizers", "Chemicals & Fertilizers", "Agro-dealers, krishi kendras, seed channels.", "Agro-dealer", "lifts early in season", "Season bonus", 81, "Season slab", "81% of target"),
    ("apparel-hosiery", "Apparel & Hosiery", "MBOs, wholesalers, franchisees.", "Retailer", "buys the new range", "Spurt bonus", 69, "Spurt window", "Day 5 of 7"),
    ("solar-power-backup", "Solar & Power Backup", "Inverters, batteries, solar panels.", "Installer", "scans at install", "Warranty + ₹100", 74, "Installer tier", "Silver to Gold"),
    ("footwear", "Footwear", "MBOs, wholesalers, brand stores.", "Salesman", "sells the range", "Counter reward", 63, "Season slab", "63% of target"),
    ("furniture-hardware", "Furniture Fittings & Hardware", "Hinges, handles, locks, laminates.", "Carpenter", "scans a pack", "₹15 UPI", 77, "Retailer range", "8 / 10 lines"),
    ("animal-feed-veterinary", "Animal Feed & Veterinary", "Cattle feed, supplements, vet supplies.", "Farmer", "buys again", "Repeat reward", 84, "Dealer slab", "84% of target"),
]


def esc(s):
    return s.replace("&", "&amp;").replace('"', "&quot;")


def hero_html():
    slides = []
    for i, (f, who, alt, t, d) in enumerate(HERO):
        load = 'fetchpriority="high"' if i == 0 else 'loading="lazy" decoding="async"'
        slides.append(
            f'<figure class="hp-slide{" on" if i == 0 else ""}" data-i="{i}"><img src="assets/img/hero/{f}.webp" alt="{esc(alt)}" width="720" height="900" {load}/>'
            f'<span class="hp-who">Happy {who.lower()}</span>'
            f'<div class="hp-event"><span class="hp-dot"></span><div><strong>{t}</strong><em>{d}</em></div></div>'
            f'<div class="hp-meter"><span>Next target</span><i></i></div></figure>')
    dots = "".join(f'<button type="button" class="hp-pip{" on" if i == 0 else ""}" data-i="{i}" aria-label="Show happy {w.lower()}"></button>' for i, (_, w, _, _, _) in enumerate(HERO))
    return ('<!--HEROPHOTO--><div class="reveal hp-hero" aria-roledescription="carousel" aria-label="Happy channel partners using Unotag">'
            '<div class="hp-blob a"></div><div class="hp-blob b"></div>'
            f'<div class="hp-stage">{"".join(slides)}</div><div class="hp-pips">{dots}</div></div><!--/HEROPHOTO-->')


def industries_html():
    cards = []
    for i, (slug, name, sub, who, act, val, pct, fl, fv) in enumerate(INDUSTRIES):
        cards.append(
            f'<a class="card vm-card" href="industries/{slug}.html" style="--d:{i * 0.7:.1f}s">'
            f'<div class="vm"><div class="vm-row"><span class="vm-who">{who}</span><span class="vm-track"><i></i></span><span class="vm-val">{val}</span></div>'
            f'<div class="vm-act">{act}</div>'
            f'<div class="vm-bar"><i style="--w:{pct}%"></i></div>'
            f'<div class="vm-foot"><span>{fl}</span><b>{fv}</b></div></div>'
            f'<h4>{esc(name)}</h4><p style="font-size:14px;margin-top:6px">{sub}</p>'
            '<div style="margin-top:14px;color:var(--accent-2);font-size:14px;font-weight:600">Explore</div></a>')
    return '<!--INDMOTION--><div class="grid-4 mt-48 vm-grid">' + "".join(cards) + "</div><!--/INDMOTION-->"


def main():
    h = open("index.html", encoding="utf-8").read()
    if "<!--HEROPHOTO-->" in h:
        h = re.sub(r"<!--HEROPHOTO-->.*?<!--/HEROPHOTO-->", lambda m: hero_html(), h, flags=re.S)
    else:
        start = h.index('<div class="reveal hero-visual">')
        end = h.index("      </div>\n    </div>\n  </div>\n</section>", start)
        h = h[:start] + hero_html() + "\n" + h[end + len("      </div>\n"):]
    if "<!--INDMOTION-->" in h:
        h = re.sub(r"<!--INDMOTION-->.*?<!--/INDMOTION-->", lambda m: industries_html(), h, flags=re.S)
    else:
        anchor = 'distribution-heavy</span> sectors of India.</h2></div>\n    <div class="grid-4 mt-48">'
        s = h.index(anchor) + len(anchor) - len('<div class="grid-4 mt-48">')
        e = h.index("\n    </div>\n  </div>\n</section>", s)
        h = h[:s] + industries_html() + h[e + len("\n    </div>"):]
    open("index.html", "w", encoding="utf-8").write(h)
    print("home motion built")


if __name__ == "__main__":
    main()
