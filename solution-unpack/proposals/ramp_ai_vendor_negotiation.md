# Goal

Produce demonstrable hard-dollar savings at enterprise and mid-market accounts, differentiating Ramp from Brex on AI substance rather than AI features, and giving sales a concrete ROI artifact CFOs can put in front of their boards.

# Proposal

## Idea Summary: AI Vendor Auto-Negotiation

### Concept

At a customer's software vendor renewal, Ramp's AI drafts and sends a negotiation email directly to the vendor, under the customer's finance team's name, proposing a price reduction with justification. The AI uses Ramp's cross-customer benchmarks (what comparable companies pay for the same SKU) to anchor the ask. It handles a first round of vendor response and escalates to a human at the customer if the vendor pushes back hard.

Ramp charges a success fee of 15% of first-year savings, on top of standard subscription. The fee is collected only on dollars actually saved.

### Why This Is Different From "Renewal Reminders"

Existing Ramp procurement features flag upcoming renewals and surface benchmark data. The customer still does the negotiation. This proposal takes the *labor* of negotiation off the customer's hands — the AI sends the email, manages the back-and-forth, and only pulls the customer in at decision points.

The shift from "decision support" to "decision execution" is the core of the proposal. Brex does not do this today.

### Basic Flow

1. Customer connects SaaS spend to Ramp (often already true via bill pay and card).
2. 45 days before a vendor renewal, Ramp flags it and shows the customer a projected savings range based on cross-customer benchmarks for that SKU.
3. Customer approves a target-discount range (e.g., "ask for 12–18% off, accept 8%+") with one click.
4. Ramp's AI drafts the negotiation email. Customer reviews and approves; one click to send.
5. Email is sent from a Ramp-hosted finance address (e.g., `finance-ops@customer.ramp.com`) with the customer's finance lead in CC by default.
6. Vendor replies. AI drafts the response. For straightforward back-and-forth (single-digit-percent counteroffers, minor term adjustments) the AI proceeds autonomously within the customer's pre-approved range.
7. For escalations — vendor counter outside the range, aggressive terms changes, or legal objections — the AI pauses and pings the customer's finance lead for a human decision.
8. Final terms land; the negotiated contract is routed to legal via the customer's existing process. Ramp logs the savings and invoices the success fee.

### Guardrails

- Opt-in per vendor. No blanket auto-enrollment.
- Customer-defined exclusion list — relationships too sensitive or strategic for AI to touch.
- Every email is reviewable before send at launch; autonomous mode is gated behind a customer's decision after seeing the AI's track record on their first 5 negotiations.
- Legal and procurement at the customer can be configured as mandatory CC on all outbound AI emails.
- Ramp maintains a vendor-side disclosure: the email footer can be set to say "drafted with Ramp's negotiation assistant" if the customer prefers transparency with the vendor.

### Data Edge

Ramp's bill-pay and subscription-tracking data includes price-per-seat and line items for thousands of customers buying the same SaaS products. Benchmark prices are the negotiation anchor: "Companies of your size pay $X per seat for this product; you are paying $Y." This data asset is the main defensible advantage vs. any competitor launching a similar feature.

### Monetization

- Success fee: 15% of documented first-year savings.
- No savings, no fee.
- Included at no cost for Enterprise-tier customers as a sweetener (success fee is waived, but Ramp gets the strategic benefit of enterprise wins with this pitch).

### Rollout

- Alpha with 10 design-partner customers, all mid-market, across their software renewals over one quarter. Every email reviewed by a human at Ramp before send.
- Beta widens to 50 customers and a narrower set of renewal categories (SaaS only, not infrastructure or hardware).
- General availability gated on documented savings rates above a 2x-the-fee threshold (i.e., customers save at least 30% more than the fee in aggregate).

### Measurement

- Average negotiated discount rate on vendor renewals run through the AI vs. customer-side baseline.
- Customer win rate: share of negotiations that land a discount of any kind.
- Escalation rate: share of negotiations that require human intervention.
- Vendor-side relationship damage: measured via customer post-negotiation survey and vendor-side NPS for participating vendors.
- Attach rate: share of eligible renewals where the customer opts in.
- Net new enterprise ARR attributable to this feature as a differentiated sales pitch.

### Framing

Ramp's enterprise pitch has been that AI-native tooling produces harder savings than legacy procurement. This feature makes that pitch concrete. A CFO can point to a specific negotiation, a specific discount, and a specific dollar figure. That artifact is more valuable in a board context than any dashboard metric.

The load-bearing bet is that vendors will treat AI-authored negotiation emails as legitimate and respond substantively — not ignore them, not route them to abuse, and not hold the tactic against the customer relationship. The bet is further that finance teams will trust Ramp enough to let it communicate with vendors under their name. Both bets are materially untested.
