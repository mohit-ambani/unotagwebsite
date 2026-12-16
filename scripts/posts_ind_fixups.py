# -*- coding: utf-8 -*-
"""Post-processing for the industry blog cluster (posts_ind_*.py):
hero images matched to the right trade, and each segment's four posts
cross-linked as related posts."""

HERO = {
 "how-to-onboard-plumbers-to-your-app": ("people/plumber.webp", "A happy plumber in a bathroom under construction holding his phone after scanning a fittings pack"),
 "how-to-onboard-carpenters-to-your-app": ("people/carpenter.webp", "A happy carpenter in his workshop holding his phone beside a half-built wardrobe"),
 "how-to-onboard-masons-to-your-app": ("people/mason.webp", "A happy mason at a house construction site holding his phone"),
 "how-to-onboard-tile-masons-to-your-app": ("people/tile-mason.webp", "A happy tile mason beside freshly laid floor tiles looking at his phone"),
 "how-to-onboard-contractors-and-bar-benders-to-your-app": ("people/bar-bender.webp", "A happy bar bender at a construction site with bundles of TMT bars, holding his phone"),
 "how-to-onboard-fabricators-to-your-app": ("people/fabricator.webp", "A happy aluminium fabricator in his workshop with window frames, holding his phone"),
 "how-to-onboard-applicators-to-your-app": ("people/applicator.webp", "A happy waterproofing applicator on a terrace job looking at his phone"),
 "how-to-onboard-mechanics-to-your-app": ("people/mechanic.webp", "A happy two-wheeler mechanic in his garage holding his phone"),
 "how-to-onboard-solar-installers-to-your-app": ("people/solar-installer.webp", "A happy solar installer on a rooftop beside installed panels, holding his phone"),
 "how-to-onboard-technicians-and-installers-to-your-app": ("people/technician.webp", "A happy appliance technician beside a newly installed air conditioner, holding his phone"),
 "how-to-onboard-feed-dealers-and-farmers-to-your-app": ("people/farmer.webp", "A happy dairy farmer in his cattle shed holding his phone"),
 "how-to-onboard-agro-dealers-to-your-app": ("industries/chemicals-fertilizers-solved.webp", "A happy agro-dealer in his krishi kendra looking at his phone"),
 "how-to-onboard-beauty-advisors-and-salons-to-your-app": ("industries/cosmetics-solved.webp", "A happy beauty advisor at a cosmetics counter looking at her phone"),
 "how-to-onboard-kirana-retailers-to-your-app": ("industries/fmcg-solved.webp", "A happy kirana store owner behind his counter looking at his phone"),
 "how-to-onboard-chemists-to-your-app": ("industries/pharmaceuticals-solved.webp", "A happy chemist behind his pharmacy counter looking at his phone"),
 "electrical-dealer-strategy": ("industries/bm-electricals-problem.webp", "An electrical-goods dealer working through scheme circulars and registers at his counter"),
 "solar-inverter-dealer-strategy": ("industries/solar-power-backup-problem.webp", "A solar and inverter dealer working through scheme papers in his shop"),
 "plywood-dealer-strategy": ("industries/bm-plywood-problem.webp", "A plywood dealer working through scheme papers among stacks of sheets"),
 "furniture-fittings-dealer-strategy": ("industries/furniture-hardware-problem.webp", "A furniture-fittings dealer working through registers in his hardware shop"),
 "adhesives-dealer-strategy": ("industries/bm-adhesives-problem.webp", "An adhesives and hardware dealer working through scheme papers in his shop"),
 "consumer-electronics-dealer-strategy": ("industries/electronics-problem.webp", "An appliance dealer working through scheme papers in his showroom"),
 "apparel-retailer-strategy": ("industries/apparel-hosiery-solved.webp", "A happy clothing retailer in his store looking at his phone"),
 "footwear-retailer-strategy": ("industries/footwear-solved.webp", "A happy footwear retailer in his store looking at his phone"),
}


def apply(posts):
    for p in posts:
        if p["slug"] in HERO:
            p["hero"] = HERO[p["slug"]]
    # each module lists a segment's four posts consecutively: link them to each other
    for i in range(0, len(posts) - len(posts) % 4, 4):
        group = posts[i:i + 4]
        for p in group:
            sib = [(q["slug"], "", "") for q in group if q is not p]
            p["related"] = sib
    return posts
