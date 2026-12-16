Title: Build vs Buy a Channel Loyalty Platform
URL: https://unotags.com/blog/build-vs-buy-channel-loyalty-platform.html
Updated: 2026-12-16
Summary: What it really takes to build a channel loyalty platform in-house — QR serialisation, ledger, payouts, 194R and more.

Tax law update: since 1 April 2026, Section 194R is covered by Section 393(1), Table Sl. No. 8(iv) of the Income-tax Act, 2025. The 10% rate and ₹20,000 threshold are unchanged.

Technology 

# Build or buy a channel loyalty platform? 

Buy a channel loyalty platform if you are like most Indian manufacturers, because it is cheaper and faster than building one. The app with points is less than a fifth of the system. Build only if loyalty is a core product, you have a permanent engineering team, or the program is small enough for spreadsheets. 

By [Abhay Singh](https://unotags.com/about.html), CTO, Unotag · Updated 5 September 2026 

**For most Indian manufacturers, buying a specialist channel loyalty platform is cheaper and faster than building one, because the visible part, an app with points, is less than a fifth of the system. The rest is QR serialisation and printing reconciliation, a double-entry ledger, UPI and bank payout rails with failure handling, Section 194R aggregation, anti-gaming rules, WhatsApp in regional languages, and a support desk for members who have never used an app. Building makes sense only when loyalty is a core product, the brand has a permanent engineering team, or the program is small enough to run on spreadsheets.** 

## What you are actually building 

An agency scopes what it can see: enrolment, scan, points, catalogue, admin panel. That is a reasonable app. It is not a loyalty platform. The components that consume the budget after launch are the ones nobody drew in the wireframe. 

| Component | What it involves | Share of effort over 3 years (typical) |
| --- | --- | --- |
| Member app / WhatsApp front end | Enrolment, scan, balance, redeem, in 3–10 languages | 15–20% |
| QR serialisation and print reconciliation | Sparse keyspace, check digits, batch files for printers, reconciling generated vs printed vs shipped vs scanned | 10–15% |
| Ledger | Double-entry points and cash ledger, reversals, expiry, tier recalculation, audit trail | 10–15% |
| Payout rails | UPI and bank transfer via a payment partner, failed-transfer retries, name mismatch handling, reconciliation against bank statements | 10–15% |
| Tax and compliance | Section 194R aggregation across the year, TDS deduction and certificates, GST treatment of rewards | 5–10% |
| Anti-gaming | Velocity limits, geo-fencing, dealer bulk-scan detection, duplicate invoice detection, manual review queue | 10–15% |
| Scheme engine | Slabs, growth-on-base, range width, launch bonuses, festive multipliers, settlement and credit notes | 10% |
| Support and operations | Helpdesk in regional languages, KYC exceptions, disputes, field enablement | 15–20% |

The last row is the one that surprises finance. A program with twenty thousand electricians generates hundreds of support conversations a week, most of them about a scan that did not credit or a payout that bounced. That desk has to exist whether you build or buy; with a platform it comes with the subscription. 

## The cost comparison, honestly 

A custom build from a competent Indian agency for the scope above lands in the tens of lakhs for version one, then a retained team or agency for changes, hosting, payment-partner fees and security. A specialist platform costs a monthly subscription that scales with active members; the [pricing page](https://unotags.com/pricing.html) and [cost calculator](https://unotags.com/tools/loyalty-program-cost-calculator.html) give the bands. Over three years, the build is usually more expensive in cash and far more expensive in time-to-launch, and the difference widens every time the scheme design changes, which in a healthy program is every quarter. 

## Where building is the right answer 

1

#### Loyalty is your product

If you are a marketplace or a distributor whose customer relationship is the business, owning the loyalty stack is strategic and the investment is justified.

2

#### You already have the team

A brand with a standing product-engineering group, a payments integration in production and a data platform can extend it. The marginal cost is lower than the quoted cost.

3

#### The program is tiny

Two hundred dealers and a quarterly scheme do not need a platform. A spreadsheet, a bank file and a good coordinator will do, and you should say so rather than buying software. 

## Questions to put to either option 

- Show me the reconciliation report between codes generated, printed, shipped and scanned.
- What happens when a UPI transfer fails because the member's bank name does not match the KYC name?
- How is Section 194R aggregated when a member earns in cash and in gifts across the year?
- How does the system detect a dealer scanning an entire carton on behalf of retailers?
- Who answers the member's WhatsApp at 7 pm on a Saturday, in Kannada?
- How long does it take to change a slab rate, and who can do it?

A platform should answer all six from a screen. A build proposal should price all six explicitly. The [vendor selection guide](https://unotags.com/blog/loyalty-program-vendor-selection-rfp.html) extends the list, and [switching platforms](https://unotags.com/blog/switching-channel-loyalty-platform.html) covers what happens if you buy and later change. 

### Key takeaways

- The member app is under a fifth of a channel loyalty platform; ledger, payouts, tax, anti-gaming, scheme engine and support are the rest.
- A build is usually more expensive over three years and much slower to launch, and every scheme change widens the gap.
- Build when loyalty is your product, you have a standing engineering team, or the program is small enough for spreadsheets.
- Whichever you choose, insist on answers to the six operational questions above.

## Frequently asked questions 

### Is it cheaper to build a loyalty platform or buy one?

For most manufacturers buying is cheaper over three years. A custom build costs tens of lakhs for version one plus a retained team, hosting and payment fees; a platform subscription scales with active members and includes payouts, tax handling, anti-gaming and support. 

### How long does it take to build a loyalty app in-house?

Version one of the visible app takes three to six months. The ledger, payout rails, 194R handling, anti-gaming and support desk take longer and are usually discovered after launch. A specialist platform launches a program in four to eight weeks. 

### What parts of a loyalty platform are hardest to build?

Payout rails with failure handling and bank reconciliation, Section 194R aggregation, QR print reconciliation, and anti-gaming detection. None appear in a typical agency scope. 

### When should a brand build its own loyalty platform?

When loyalty is the core product, when the brand already has a product-engineering team with payments in production, or when the program is small enough to run on spreadsheets and does not need software at all. 

### Can I start on a platform and move in-house later?

Yes, if the platform lets you export members, ledger history and code status. Ask before signing. The switching guide on this site covers the migration. 

### What questions should I ask a development agency quoting a loyalty app?

Ask for the reconciliation report design, UPI failure handling, 194R aggregation, dealer bulk-scan detection, regional-language support staffing and the process for changing a scheme rate. Price each one explicitly. 

## Related reading 

[Buyer's Guide

#### Loyalty Program Vendor Selection and RFP

Read →](https://unotags.com/blog/loyalty-program-vendor-selection-rfp.html)[Technology

#### Channel Loyalty Software

Read →](https://unotags.com/blog/channel-loyalty-program-software-india.html)[How-To Guide

#### Switching Platforms

Read →](https://unotags.com/blog/switching-channel-loyalty-platform.html)
