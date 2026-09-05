#!/usr/bin/env python3
"""Inserts contextual 'Further reading' blocks into feature and solution pages.

Those pages carry the most internal authority on the site but previously linked
only to blog/index.html, so none of it reached the individual pillar articles.
This passes that equity to the right cluster and gives answer engines a
traversable path from a product page to the explanatory content behind it.

Idempotent: re-running replaces the block rather than stacking copies.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# page -> (heading, [(slug, category, title), ...])
MAP = {
    "features/qr-programs.html": ("Further reading on QR code programs", [
        ("qr-code-program", "Fundamentals", "What Is a QR Code Program?"),
        ("how-to-create-a-qr-code-loyalty-program", "How-To Guide", "How to Create a QR Code Loyalty Program"),
        ("unique-qr-codes-serialisation-guide", "Technology", "Unique QR Codes and Serialisation"),
    ]),
    "solutions/anti-counterfeit.html": ("Further reading on anti-counterfeit", [
        ("anti-counterfeit-software", "Brand Protection", "Anti-Counterfeit Software: The Complete Guide"),
        ("image-based-product-authentication", "Brand Protection", "Image-Based Product Authentication"),
        ("anti-counterfeit-without-qr-codes", "Brand Protection", "Anti-Counterfeit Without QR Codes"),
    ]),
    "solutions/supply-chain-traceability.html": ("Further reading on brand protection", [
        ("anti-counterfeit-software", "Brand Protection", "Anti-Counterfeit Software: The Complete Guide"),
        ("counterfeit-detection-field-programme", "Brand Protection", "Running a Counterfeit Detection Programme"),
        ("print-forensics-counterfeit-detection", "Brand Protection", "Print Forensics for Counterfeit Detection"),
    ]),

    "features/dealer-incentives.html": ("Further reading on channel incentives", [
        ("channel-incentive-programs", "Fundamentals", "Channel Incentive Programs: The Complete Guide"),
        ("dealer-incentive-programs", "Program Design", "Dealer Incentive Programs"),
        ("channel-incentive-program-examples", "Program Design", "18 Channel Incentive Program Examples"),
    ]),
    "solutions/sales-incentive-programs.html": ("Further reading on incentive design", [
        ("channel-incentive-programs", "Fundamentals", "Channel Incentive Programs: The Complete Guide"),
        ("channel-incentive-vs-channel-loyalty", "Fundamentals", "Channel Incentives vs Channel Loyalty"),
        ("channel-incentive-program-software", "Technology", "Channel Incentive Program Software"),
    ]),
    "solutions/influencer-loyalty-program.html": ("Further reading on influencer programs", [
        ("plumber-loyalty-program-india", "Influencer Loyalty", "Plumber Loyalty Programs in India"),
        ("electrician-incentive-program-ideas", "Influencer Loyalty", "Electrician Incentive Programs"),
        ("installer-incentive-programs", "Influencer Loyalty", "Installer Incentive Programs"),
    ]),
    "solutions/retailer-loyalty-program.html": ("Further reading on retailer loyalty", [
        ("retailer-loyalty-program-ideas", "Retailer Loyalty", "20 Retailer Loyalty Ideas"),
        ("sub-dealer-loyalty-programs", "Retailer Loyalty", "Sub-Dealer Loyalty Programs"),
        ("retailer-coupon-schemes-india", "Coupon Mechanics", "Retailer Coupon Schemes in India"),
    ]),
    "solutions/digital-warranty-management.html": ("Further reading on warranty", [
        ("qr-code-warranty-registration", "Program Design", "QR Code Warranty Registration"),
        ("consumer-loyalty-and-warranty-programs", "Program Design", "Consumer Loyalty and Warranty Programs"),
        ("installer-incentive-programs", "Influencer Loyalty", "Installer Incentive Programs"),
    ]),
    "pricing.html": ("Understanding the numbers", [
        ("qr-code-program-cost-india", "Buyer's Guide", "QR Code Program Cost in India"),
        ("loyalty-program-budget-planning", "Program Design", "Loyalty Program Budget Planning"),
        ("build-vs-buy-channel-loyalty-platform", "Technology", "Build vs Buy a Loyalty Platform"),
        ("loyalty-program-earn-rate-points-per-rupee", "Program Design", "How Many Points Per Rupee?"),
        ("best-channel-loyalty-platforms-india", "Buyer's Guide", "Best Channel Loyalty Platforms in India"),
        ("channel-loyalty-program-faq", "Fundamentals", "Channel Loyalty: 30 Questions Answered"),
    ]),
    "features/ai-tools.html": ("Further reading on AI in channel loyalty", [
        ("ai-in-channel-loyalty-programs", "Technology", "AI in Channel Loyalty Programs: What It Does Today"),
        ("loyalty-platform-erp-integration-sap-tally", "Technology", "Integrating with SAP, Tally or a DMS"),
        ("loyalty-program-fraud-prevention", "Risk & Fraud", "Loyalty Program Fraud Prevention"),
    ]),
    "features/whatsapp-portal.html": ("Further reading on WhatsApp programs", [
        ("whatsapp-vs-app-loyalty-program", "Technology", "WhatsApp vs App for Channel Loyalty"),
        ("multilingual-loyalty-programs-india", "Program Design", "Multilingual Loyalty Programs in India"),
        ("whatsapp-loyalty-programs", "Technology", "WhatsApp Loyalty Programs"),
    ]),
    "about.html": ("Read more about Unotag", [
        ("what-is-unotag", "Fundamentals", "What Is Unotag?"),
        ("best-channel-loyalty-platforms-india", "Buyer's Guide", "Best Channel Loyalty Platforms in India"),
        ("channel-loyalty-program-faq", "Fundamentals", "Channel Loyalty: 30 Questions Answered"),
    ]),
}

MARK_OPEN, MARK_CLOSE = "<!--FURTHERREADING-->", "<!--/FURTHERREADING-->"


def block(heading, items, prefix):
    cards = "".join(
        f'<a class="card" href="{prefix}blog/{s}.html" style="display:block">'
        f'<span class="eyebrow" style="font-size:11px">{c}</span>'
        f'<h4 style="margin-top:10px;font-size:16px">{t}</h4>'
        '<div style="margin-top:12px;color:var(--accent-2);font-size:13px;font-weight:600">Read →</div></a>'
        for s, c, t in items)
    return (f'{MARK_OPEN}<section class="section" style="padding-top:0">'
            f'<div class="container"><h2 style="font-size:22px">{heading}</h2>'
            f'<div class="grid-3 mt-24">{cards}</div></div></section>{MARK_CLOSE}')


def main():
    done, missing = [], []
    for page, (heading, items) in MAP.items():
        path = os.path.join(ROOT, page)
        if not os.path.exists(path):
            missing.append(page)
            continue
        prefix = "" if "/" not in page else "../"
        # Only link targets that actually exist, so this can never create a 404.
        live = [i for i in items if os.path.exists(os.path.join(ROOT, "blog", i[0] + ".html"))]
        if not live:
            missing.append(page + " (no targets)")
            continue
        src = open(path, encoding="utf-8").read()
        src = re.sub(re.escape(MARK_OPEN) + ".*?" + re.escape(MARK_CLOSE), "", src, flags=re.S)
        if "<footer" not in src:
            missing.append(page + " (no footer anchor)")
            continue
        i = src.index("<footer")
        src = src[:i] + block(heading, live, prefix) + "\n" + src[i:]
        open(path, "w", encoding="utf-8").write(src)
        done.append(f"{page} -> {len(live)} links")
    print(f"inserted into {len(done)} pages")
    for d in done:
        print("  ", d)
    if missing:
        print("skipped:", missing)


if __name__ == "__main__":
    main()
