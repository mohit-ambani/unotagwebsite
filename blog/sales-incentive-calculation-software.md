Title: Sales Incentive Calculation Software: Gates and Slabs
URL: https://unotags.com/blog/sales-incentive-calculation-software.html
Updated: 2026-10-14
Summary: How to calculate incentives for a field sales team selling to dealers and retailers: attributing invoices to the right salesperson, qualifying gates and more.

Operations 

# Sales incentive calculation, without the spreadsheet 

A field sales incentive plan in a channel business is rarely a simple commission. It has a gate (no payout below 85 percent of target), a premium-mix condition, a product the company is pushing this quarter, a beat-adherence rule and a different plan for area managers. Calculated in Excel after the quarter, it produces disputes about which invoices belonged to whom and leaves the salesperson guessing all quarter about what he will earn. 

By [Abhay Singh](https://unotags.com/about.html), CTO, Unotag · Updated 14 October 2026 

**Sales incentive calculation software attributes every invoice to the salesperson responsible for that customer on the invoice date, applies the plan's qualifying gates and earning components, rolls results up to managers, and gives each salesperson a statement with the invoices behind every rupee. Unotag calculates sales team incentives on the same invoice feed and engine it uses for dealer and retailer schemes, so a brand runs channel incentives and sales incentives from one set of data.** 

## What makes field sales incentives hard to calculate 

- **Attribution.** Customers move between territories and salespeople change beats. An invoice must count for whoever owned that customer on the invoice date, not whoever owns it today.
- **Gates before earnings.** Plans commonly pay nothing unless the salesperson clears minimum conditions: a share of target, a premium share, beat adherence or a number of new counters opened.
- **Several components.** A slab on total sales, a premium-mix bonus, a product push, new business and growth can all sit in one plan, each with its own rule.
- **Hierarchy.** Territory managers, area managers and state heads earn on their teams' results, sometimes on a different period.
- **Plans change mid-year.** A new product push or a festival sprint is added for six weeks, and finance wants to know what it will cost before it is announced.

## How an incentive engine calculates a sales plan 

1

#### Load the data once

Invoices from SAP (all versions, including ECC, S/4HANA and Business One), Oracle, Microsoft Dynamics, Tally, Zoho, ERPNext, LOGIC ERP, eZee or any other ERP; customers and their salesperson mapping history; beat visits from the SFA; targets; and prospects from any CRM, such as Salesforce, Zoho CRM or Microsoft Dynamics, where new business counts. Excel upload works where an integration is not ready.

2

#### Attribute each invoice

Every invoice line is credited to the salesperson mapped to that customer on the invoice date. Reassignments mid-quarter split correctly without manual adjustment.

3

#### Check the gates

Riders such as minimum sales as a percentage of target (which can differ per person), minimum premium share, beat adherence, new counters or repeating the previous quarter decide whether the plan pays at all, and the statement shows which gate is open or closed.

4

#### Calculate the components

Slabs on sales (on the whole amount or only the increment), premium mix, product push, new business, growth and beat-adherence bonuses or multipliers, each with a status: locked, in progress, earning or capped, and the next slab with its rupee gap.

5

#### Roll up to managers

Manager and state-head plans read their reports' results, so the whole hierarchy is calculated in the same run.

6

#### Project changes before they are made

A proposed plan change is run on real data to show the cost per person, per state and per component against the current plan.

7

#### Publish a statement

Each salesperson sees payout so far, attainment, the gate position, the next slab, and the invoices behind each component, with a calculator to test what a few more orders would do. 

## Worked example: one territory sales manager, one quarter 

An illustrative plan, with the salesperson's position at the end of the second month. 

| Plan element | Rule | Position | Status |
| --- | --- | --- | --- |
| Gate: sales vs target | At least 85% of quarterly target of ₹60 lakh | ₹47 lakh (78%) | Closed: ₹4 lakh more opens payout |
| Gate: beat adherence | At least 80% of planned visits | 84% | Open |
| Slab on sales | 0.5% up to 100% of target, 0.8% above, on whole amount | ₹47 lakh | ₹23,500 waiting on the gate |
| Premium mix | ₹5,000 if premium share is at least 25% | 21% | In progress: about ₹2.5 lakh more premium closes it |
| New counters | ₹750 per new counter billed twice | 6 counters | ₹4,500 earning |

A territory sales manager's plan at the end of month two (illustrative)

Gates decide whether the plan pays

**Sales vs target**78% of ₹60L; gate is 85%

**Beat adherence**84%; gate is 80%

Components decide how much

**Slab on sales**0.5% up to target, 0.8% above: ₹23,500 waiting

**Premium mix**21% vs 25% needed: ₹5,000 bonus

**New counters**6 counters at ₹750: ₹4,500 earning

Next step on the statement: ₹4 lakh more sales opens ₹23,500 already earned; about ₹2.5 lakh of it in premium also unlocks ₹5,000. 

The statement tells this salesperson that the next ₹4 lakh opens ₹23,500 already earned, and that steering part of it to premium products would also unlock the ₹5,000 premium bonus. That is the same principle that lifts dealer scheme completion, described in [how to increase dealer scheme completion](https://unotags.com/blog/how-to-increase-dealer-scheme-completion.html): show the position while there is still time to act. 

Watch: orders, ledgers and incentives for dealers and retailers on a single app.

**Orders, Ledger, Incentives**Unotag manages orders, ledgers and incentives for a brand's dealers and retailers, all on a single app. 

## Sales incentives and channel incentives on one engine 

The salesperson's plan and the dealer's scheme usually reward the same invoices. Running both on one feed removes the reconciliation between them and lets a sales officer see, for each dealer, the dealer's next scheme target alongside his own. The [dealer and retailer incentive calculation](https://unotags.com/blog/retailer-dealer-incentive-calculation-made-easy.html) guide covers the channel side, and [sales incentive scheme design](https://unotags.com/blog/sales-incentive-scheme-design.html) covers how to set the plan in the first place. 

### Key takeaways

- Attribute every invoice to the salesperson who owned the customer on the invoice date, not today's owner.
- Separate gates that decide whether a plan pays from components that decide how much.
- Run proposed plan changes on real data before announcing them, by person, state and component.
- Give every salesperson a statement with invoice-level working and the next slab in rupees.
- Calculate sales and channel incentives from the same invoices to avoid reconciling two systems.

## Frequently asked questions 

### How do you calculate sales incentives for a field sales team?

Attribute each invoice to the salesperson mapped to the customer on the invoice date, check the plan's gates such as minimum percentage of target, then calculate each earning component such as slabs on sales, premium mix and new business, and roll results up to managers. 

### What is a gate or rider in a sales incentive plan?

A condition that must be met before a plan or component pays anything, for example 85 percent of target, a minimum premium share, beat adherence or a number of new counters. Gates can be set per person. 

### Can sales incentive software read data from SAP, Tally and CRM?

Unotag integrates with SAP (all versions, including ECC, S/4HANA and Business One), Oracle, Microsoft Dynamics, Tally, Zoho, ERPNext, LOGIC ERP, eZee or any other ERP for invoices, with any CRM such as Salesforce, Zoho CRM or Microsoft Dynamics for customers and prospects, with SFA tools for beat visits, and accepts Excel uploads where no integration exists. 

### How do you handle territory changes in incentive calculation?

Keep a history of customer-to-salesperson mappings and credit each invoice to whoever was mapped on the invoice date. Mid-period reassignments then split automatically. 

### Can we see the cost of a new incentive plan before launching it?

Yes. A what-if run applies the proposed plan to real sales data and shows the cost per person, per state and per component against the current plan. 

### Does Unotag calculate manager and area manager incentives?

Yes. Manager and state-head plans roll up their teams' results in the same calculation run. 

### Is sales incentive calculation separate from dealer scheme calculation?

The plans are separate but the data is shared. Unotag runs both on one invoice feed, so the salesperson's plan and the dealer's schemes are calculated from the same invoices. 

## Related reading 

[Operations

#### Incentive Calculation Made Easy

Read →](https://unotags.com/blog/retailer-dealer-incentive-calculation-made-easy.html)[

Read →](https://unotags.com/blog/sales-incentive-scheme-design.html)[Program Design

#### Increasing Dealer Scheme Completion

Read →](https://unotags.com/blog/how-to-increase-dealer-scheme-completion.html)
