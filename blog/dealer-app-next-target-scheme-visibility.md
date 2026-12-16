Title: Dealer Scheme Visibility: Show Dealers the Next Target
URL: https://unotags.com/blog/dealer-app-next-target-scheme-visibility.html
Updated: 2026-10-04
Summary: Dealers running several schemes at once cannot tell which purchase figure pays best.

Program Design 

# Dealer scheme visibility: state the next target, do not make the dealer guess 

A dealer with one scheme knows where he stands. A dealer with a volume slab, a growth scheme, a premium product scheme and a quarterly bonus running together does not, and neither does the sales officer standing in front of him. The purchase that pays best is hidden in the overlap between schemes. This page is about putting that number on the screen. 

By [Mohit Ambani](https://unotags.com/about.html), Director & Co-founder, Unotag · Updated 4 October 2026 

**Dealer scheme visibility means a dealer can see, at any point in the period, what he is earning across all schemes and the exact purchase figures at which more opens up. The most useful form is a short list of next targets: the nearest point where any scheme starts paying or moves to a higher slab, and the two points after it, each with the additional quantity needed and the earning it unlocks. This replaces the calculator-first approach, where the dealer has to try numbers until something changes, and it is what turns a scheme circular into a buying decision.** 

## Why several schemes together become unreadable 

Each scheme in a circular is clear enough alone. The difficulty is that they are written separately and counted on different things. A volume slab counts total tonnes or units. A growth scheme counts the same purchases against last year's figure for that dealer. A product-mix scheme counts only the premium range. A consistency bonus counts whether a minimum was met in each month of the quarter. The [scheme engine](https://unotags.com/solutions/dealer-scheme-engine.html) can hold all of these, and Unotag configures sixteen scheme kinds, but the dealer has to hold them in his head.

Each scheme has its own threshold, and the thresholds do not line up. So the dealer's real question, "how much more should I buy this month", has an answer that no single scheme states. The sales officer usually answers from memory, for the one scheme he was told to push. The dealer buys to that, and misses a second threshold that sat a few units further on. 

## A calculator alone is not enough 

The usual response is a calculator: enter a quantity, see the payout. It is useful and should be there. But a calculator answers only the question the dealer thinks to ask. He types 480, sees a figure, types 500, sees a bigger one, and has no way of knowing that 484 was the point at which a growth scheme opened, or that fifteen of those units had to be from the premium range to open another. He is searching in the dark for cliffs that the system already knows the position of.

The engine has every threshold for this dealer in configuration and every invoice counted so far. It can work out the points where something changes and say so. The app should therefore state the next target and the two after it, across all schemes, and keep the calculator for exploring beyond them. On Unotag the partner app shows next targets, a calculator, and the invoices counted per scheme. 

## Earning now and not yet qualified 

The second piece of visibility is grouping. A flat list of schemes with a progress bar each makes the dealer read every one. Splitting the list in two is easier on the eye and on the decision:

- **Earning now.** Schemes where the dealer has crossed the entry condition and is accruing, with the current rate and amount. These are settled questions; the only thing to show is the next slab.
- **Not yet qualified.** Schemes that apply to the dealer but have paid nothing so far, each with the gap to entry in plain words: "24 tonnes more" or "15 tonnes of premium grade more". These are where the decision lies.

A dealer reading the second group sees at a glance what is within reach and what is not worth chasing this month. Schemes that do not apply to him at all should not appear in either group. 

## Show the invoices counted 

A next-target figure is only as believable as the progress figure beneath it. If the dealer thinks he has bought 475 and the app says 460, he will not act on "24 more". Under each scheme, the app should list the invoices that were counted, with date, product, quantity and value, and mark any invoice that was excluded with the reason: outside the period, product not in the scheme, billed to a different dealer code, a return. Most disagreements turn out to be an invoice in transit or a purchase billed under an old code, and both are quick to resolve when they can be seen. Clubbing old and new dealer codes in the master removes the second kind altogether. How invoices arrive is covered in [ERP integration with SAP and Tally](https://unotags.com/blog/loyalty-platform-erp-integration-sap-tally.html). 

## A worked example 

The following is an illustrative example with invented figures, built to show the mechanics. A cement dealer has bought 460 tonnes by the 24th of the month, of which 85 tonnes are premium grade. Four schemes apply to him: 

| Scheme | Rule (illustrative) | Position at 460 tonnes | Status |
| --- | --- | --- | --- |
| A. Monthly volume slab | 300 to 499 tonnes: ₹40 a tonne. 500 to 749: ₹60. 750 and above: ₹80. Rate applies to all tonnes in the month. | 460 tonnes at ₹40 = ₹18,400 | Earning now |
| B. Growth over last year | ₹25 a tonne on all tonnes if the month is at least 10 percent above the same month last year. Last year: 440 tonnes, so the threshold is 484. | 24 tonnes short | Not yet qualified |
| C. Premium grade | ₹50 a tonne on premium tonnes if at least 100 premium tonnes are bought in the month. | 85 premium tonnes; 15 short | Not yet qualified |
| D. Quarter consistency bonus | ₹10,000 if at least 500 tonnes are bought in each month of the quarter. First two months met. | 40 tonnes short in the final month | Not yet qualified |

At 460 tonnes the dealer is earning ₹18,400, or ₹40 a tonne, from one scheme out of four. Asked what to do next, most dealers would say "reach 500 for the next slab". That is right but incomplete: it does not tell him that the mix of those 40 tonnes matters. The app's next-target list would read: 

| Target | What to buy | What opens | Total earning | Per tonne on the month |
| --- | --- | --- | --- | --- |
| Today | Nothing more (460 tonnes, 85 premium) | Scheme A only | ₹18,400 | ₹40.00 |
| Next target | 15 tonnes more, all premium grade (475 total, 100 premium) | Scheme C: 100 x ₹50 = ₹5,000 | ₹19,000 + ₹5,000 = ₹24,000 | ₹50.53 |
| Target after that | 24 tonnes more in all (484 total, 100 premium) | Scheme B: 484 x ₹25 = ₹12,100 | ₹19,360 + ₹12,100 + ₹5,000 = ₹36,460 | ₹75.33 |
| Third target | 40 tonnes more in all (500 total, 100 premium) | Scheme A moves to ₹60; scheme D bonus of ₹10,000 | ₹30,000 + ₹12,500 + ₹5,000 + ₹10,000 = ₹57,500 | ₹115.00 |

Adding 40 tonnes, under 9 percent more than he has already bought, takes the dealer from one scheme to four and from ₹18,400 to ₹57,500. The extra ₹39,100 works out to ₹977.50 for each of the 40 additional tonnes, and his earning across the whole month rises from ₹40 to ₹115 a tonne. If the 40 tonnes contain no premium grade, scheme C stays shut and the total is ₹52,500, which is ₹5,000 less for the same quantity. That one line, "15 of them premium", is the kind of detail a dealer trying numbers in a calculator would not find.

The following target, 750 tonnes for the ₹80 slab, is 250 tonnes away. The app should show it as out of the short list or mark it as distant, so the dealer is not encouraged to over-stock. The [QPS guide](https://unotags.com/blog/qps-scheme-quantity-purchase-scheme.html) works through the dealer's break-even on holding extra stock. 

## What happens in the last week of the month 

The behavioural effect concentrates at the end of the period. A dealer who can see that he is 40 tonnes from a point where four things open at once has a concrete reason to place one more order, and a concrete size for it. Without the figure, the last-week conversation is the sales officer asking for "some more billing" and the dealer asking what is in it for him, and neither knows precisely. With it, the order is specific, the dealer can check the result in the calculator, and the officer is carrying the dealer's own numbers and not a request.

It also changes which dealers the field team visits. A list of dealers within a short distance of a target is a better call plan for the 25th than a list sorted by size. And it works in the other direction: a dealer far from every target can see that too and will not be pressed into stock he cannot sell. The partner can ask for the explanation in his own language, or by voice, which matters when the owner is not the one who reads circulars. [The scheme communication plan](https://unotags.com/blog/trade-scheme-communication-plan.html) covers the messages that go with this. 

## The brand's side: cliffs are a design choice 

It would be dishonest to present this as costless. Making thresholds visible makes dealers better at reaching them, so more dealers will qualify than under a scheme nobody understood. If the scheme was budgeted on the assumption that a share of dealers would miss out through confusion, the cost will rise. Visibility also sharpens end-of-period loading where slabs pay retroactively on all units, as scheme A does here. Both are properties of the scheme, not of the app. The answers are to project the cost on real purchase history before the scheme is saved, which Unotag does at configuration, and to look at whether a marginal slab or a cap would serve better. [Incentive slab design](https://unotags.com/blog/incentive-slab.html) compares retroactive and marginal payout, and the [slab designer](https://unotags.com/tools/slab-designer.html) helps place thresholds. A scheme that only works when dealers cannot read it is not one to keep.

Earnings shown in this much detail are also sensitive. They should sit behind a tap, not on the home screen, for the reasons given in the [channel partner incentive app](https://unotags.com/blog/channel-partner-incentive-app.html) guide. 

### Key takeaways

- With several schemes running, the best purchase figure sits in the overlap between them, and no single scheme circular states it.
- The app should state the next target and the two after it across all schemes, with the quantity needed and what each one opens; the calculator is for exploring beyond that.
- Group schemes into earning now and not yet qualified, and list the invoices counted under each so the progress figure is trusted.
- Visibility raises qualification and can raise scheme cost; project the cost on real purchase history and review retroactive slabs before launch.

## Frequently asked questions 

### What is dealer scheme visibility?

It is the dealer's ability to see, during the scheme period, which schemes apply to him, what has been counted, what he is earning and the exact purchase figures at which more would open up. It is delivered through an app, WhatsApp or a portal fed by live invoice data. 

### How much more should a dealer buy for the next slab?

It depends on every scheme running for that dealer, not just the slab scheme. The nearest worthwhile figure is the point where the most opens for the least additional quantity. A dealer app should state this as a next target, with the quantity, any product-mix condition and the earning it unlocks. 

### What is a dealer target calculator?

A dealer target calculator lets a dealer enter a quantity he is thinking of buying and see what each scheme would pay at that figure. It is most useful alongside a stated list of next targets, so the dealer is checking known thresholds and not searching for them. 

### Why show three targets and not just the next one?

Because the nearest target is not always the best one. In the worked example on this page, the first target adds ₹5,600 and the third, only 25 tonnes further on, adds ₹39,100 in all. Seeing three lets the dealer choose how far to go. 

### What does earning now versus not yet qualified mean?

Earning now lists schemes where the dealer has crossed the entry condition and is accruing. Not yet qualified lists schemes that apply to him but have not started paying, each with the gap to entry. The split shows at a glance where a further purchase would make a difference. 

### Why should the app show which invoices were counted?

Because the dealer will act on a next-target figure only if he believes the progress figure beneath it. Listing the invoices counted per scheme, with a reason for any exclusion, turns a dispute about the total into a question about one invoice. 

### Does showing next targets encourage dealers to over-stock?

It can at retroactive slab thresholds, which is a feature of the slab design. The app should mark distant targets as distant, and the brand should project scheme cost on real purchase history and consider marginal payout or caps where end-of-period loading is a concern. 

### Can sales officers see their dealers' next targets?

They should see each dealer's distance from the next target, since that makes a far better call plan for the last week of the month than a list sorted by size. Whether an officer also sees the dealer's earnings in rupees is a policy choice for the company. 

## Related reading 

[Platform

#### Channel Partner Incentive App

Read →](https://unotags.com/blog/channel-partner-incentive-app.html)[Program Design

#### Incentive Slab Design

Read →](https://unotags.com/blog/incentive-slab.html)[Fundamentals

#### QPS Scheme

Read →](https://unotags.com/blog/qps-scheme-quantity-purchase-scheme.html)
