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
    "solutions/retailer-incentives.html": ("Further reading on retailer incentives", [
        ("retailer-incentive-program", "Fundamentals", "Retailer Incentive Program: The Complete Guide"),
        ("dealer-retailer-franchisee-fos-incentives-compared", "Strategy", "Dealer, Retailer, Franchisee and FOS Incentives Compared"),
        ("channel-partner-incentive-app", "Platform", "Channel Partner Incentive App"),
    ]),
    "solutions/scheme-implementation.html": ("Further reading on scheme implementation", [
        ("dealer-scheme-digitisation-rollout", "How-To Guide", "Dealer Scheme Digitisation: The Rollout"),
        ("dealer-scheme-engine", "Fundamentals", "What Is a Dealer Scheme Engine?"),
        ("dealer-scheme-what-if-cost-projection", "Program Design", "Scheme Cost Projection and What-If Analysis"),
    ]),
    "features/qr-programs.html": ("Further reading on QR code programs", [
        ("qr-code-program", "Fundamentals", "What Is a QR Code Program?"),
        ("how-to-create-a-qr-code-loyalty-program", "How-To Guide", "How to Create a QR Code Loyalty Program"),
        ("unique-qr-codes-serialisation-guide", "Technology", "Unique QR Codes and Serialisation"),
    ]),
    "solutions/anti-counterfeit.html": ("Further reading on anti-counterfeit", [
        ("anti-counterfeit-code", "Brand Protection", "What Is an Anti-Counterfeit Code?"),
        ("anti-counterfeit-qr-code", "Brand Protection", "Anti-Counterfeit QR Codes Explained"),
        ("product-authentication-solutions", "Buyer's Guide", "Product Authentication Solutions Compared"),
        ("anti-counterfeit-software", "Brand Protection", "Anti-Counterfeit Software: The Complete Guide"),
        ("image-based-product-authentication", "Brand Protection", "Image-Based Product Authentication"),
        ("cost-of-counterfeits-to-your-brand", "Brand Protection", "How Much Do Counterfeits Cost Your Brand?"),
    ]),
    "solutions/supply-chain-traceability.html": ("Further reading on brand protection", [
        ("anti-counterfeit-software", "Brand Protection", "Anti-Counterfeit Software: The Complete Guide"),
        ("counterfeit-detection-field-programme", "Brand Protection", "Running a Counterfeit Detection Programme"),
        ("print-forensics-counterfeit-detection", "Brand Protection", "Print Forensics for Counterfeit Detection"),
    ]),

    "features/dealer-incentives.html": ("Further reading on channel incentives", [
        ("dealer-scheme-engine", "Fundamentals", "What Is a Dealer Scheme Engine?"),
        ("how-to-calculate-dealer-scheme-payout", "How-To Guide", "How to Calculate a Dealer Scheme Payout"),
        ("types-of-dealer-schemes-india", "Program Design", "Types of Dealer Schemes in India"),
        ("channel-incentive-programs", "Fundamentals", "Channel Incentive Programs: The Complete Guide"),
        ("dealer-incentive-programs", "Program Design", "Dealer Incentive Programs"),
        ("sales-incentive-for-dealers", "Program Design", "15 Sales Incentive Structures for Dealers"),
        ("live-incentive-program-examples", "Program Design", "25 Live Incentive Program Examples"),
        ("qps-scheme-quantity-purchase-scheme", "Fundamentals", "QPS Scheme: Full Form and How It Works"),
        ("incentive-slab", "Program Design", "Incentive Slab Design"),
    ]),
    "solutions/sales-incentive-programs.html": ("Further reading on incentive design", [
        ("dealer-retailer-franchisee-fos-incentives-compared", "Strategy", "Dealer, Retailer, Franchisee and FOS Incentives Compared"),
        ("feet-on-street-incentive-program", "Program Design", "Feet on Street Incentive Programs"),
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
        ("how-to-digitize-warranty-management", "How-To Guide", "How to Digitize Warranty Management"),
        ("warranty-management-system-india", "Buyer's Guide", "Warranty Management Systems in India"),
        ("warranty-scanner", "Fundamentals", "What Is a Warranty Scanner?"),
        ("warranty-claim-tracking-portal-automotive", "Automotive", "Warranty Claim Tracking Portals for Automotive"),
        ("qr-code-warranty-registration", "Program Design", "QR Code Warranty Registration"),
        ("consumer-loyalty-and-warranty-programs", "Program Design", "Consumer Loyalty and Warranty Programs"),
    ]),
    "solutions/distributor-rewards-platform.html": ("Further reading on distributor programs", [
        ("distributor-rewards-program", "Distributor Loyalty", "Distributor Rewards Program: The Complete Guide"),
        ("distributor-rewards-software", "Buyer's Guide", "Distributor Rewards Software and Platforms"),
        ("distributor-educational-package", "Distributor Loyalty", "Distributor Educational Package"),
        ("distributor-incentive-programs", "Program Design", "Distributor Incentive Programs"),
        ("channel-rewards-program", "Program Design", "Channel Rewards Programs"),
        ("secondary-sales-tracking-guide", "Technology", "Secondary Sales Tracking Guide"),
    ]),
    "solutions/cashback-rebate-programs.html": ("Further reading on rebates", [
        ("how-to-manage-rebate-claims", "How-To Guide", "How to Manage Rebate Claims"),
        ("rebate-management-companies-india", "Buyer's Guide", "Rebate Management Companies and Software in India"),
        ("automotive-parts-customer-rebate-management", "Automotive", "Automotive Parts Rebate Management"),
        ("sales-claim-program", "Program Design", "Sales Claim Programs"),
    ]),
    "solutions/retailer-schemes.html": ("Further reading on schemes", [
        ("qps-scheme-quantity-purchase-scheme", "Fundamentals", "QPS Scheme: Full Form and How It Works"),
        ("scheme-management-software", "Buyer's Guide", "Scheme Management Software"),
        ("incentive-slab", "Program Design", "Incentive Slab Design"),
        ("live-incentive-program-examples", "Program Design", "25 Live Incentive Program Examples"),
        ("50-retailer-scheme-examples-india", "Program Design", "50 Retailer Scheme Examples"),
        ("sales-claim-program", "Program Design", "Sales Claim Programs"),
    ]),
    "solutions/instore-promoter-management.html": ("Further reading on in-store execution", [
        ("in-store-promoter-management-software", "Buyer's Guide", "In-Store Promoter Management Software and Apps"),
        ("retailer-onboarding-playbook", "Retailer Loyalty", "Retailer Onboarding Playbook"),
        ("what-retailers-want-from-brands", "Retailer Loyalty", "What Retailers Want From Brands"),
    ]),
    "solutions/channel-partner-engagement.html": ("Further reading on partner engagement", [
        ("channel-partner-scheme-management", "Fundamentals", "Channel Partner Scheme Management"),
        ("channel-partner-incentive-app", "Platform", "Channel Partner Incentive App"),
        ("channel-partner-engagement-tools", "Technology", "12 Channel Partner Engagement Tools"),
        ("channel-rewards-program", "Program Design", "Channel Rewards Programs"),
        ("dealer-engagement-ideas", "Program Design", "Dealer Engagement Ideas"),
    ]),
    "solutions/loyalty-program-software.html": ("Further reading on loyalty software", [
        ("cloud-loyalty-program", "Technology", "Cloud Loyalty Program Software in India"),
        ("best-channel-loyalty-platforms-india", "Buyer's Guide", "Best Channel Loyalty Platforms in India"),
        ("build-vs-buy-channel-loyalty-platform", "Technology", "Build vs Buy a Loyalty Platform"),
    ]),
    "industries/automotive.html": ("Further reading for automotive brands", [
        ("auto-repair-shop-loyalty-reward-app", "Automotive", "Auto Repair Shop Loyalty Reward Apps"),
        ("automotive-parts-customer-rebate-management", "Automotive", "Automotive Parts Rebate Management"),
        ("warranty-claim-tracking-portal-automotive", "Automotive", "Warranty Claim Tracking for Automotive Consumers"),
    ]),
    "industries/electronics.html": ("Further reading for electronics brands", [
        ("electronics-referral-program", "Program Design", "Electronics Referral Programs"),
        ("how-to-digitize-warranty-management", "How-To Guide", "How to Digitize Warranty Management"),
        ("loyalty-programs-fan-appliance-brands", "Industry Playbook", "Loyalty Programs for Fan and Appliance Brands"),
    ]),
    "industries/chemicals-fertilizers.html": ("Further reading for agri-input brands", [
        ("ag-retail-rewards", "Retailer Loyalty", "Ag Retail Rewards"),
        ("loyalty-programs-agri-input-brands", "Industry Playbook", "Loyalty Programs for Agri-Input Brands"),
        ("rural-trade-loyalty-programs", "Program Design", "Rural Trade Loyalty Programs"),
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
