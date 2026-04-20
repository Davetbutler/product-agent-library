# Goal

Lift 12-month subscriber retention by giving users a social reason to keep their streak alive — especially during the 6–18 month window where lapse risk peaks for users who've moved past the "new content" phase of the product.

# Proposal

## Idea Summary: Streak Squads

### Concept

Match each opted-in user into a four-person "squad" based on timezone and typical active hours. Squads share a single collective streak. If anyone in the squad misses a day, the collective streak breaks for everyone.

Each squadmate still has their personal streak as today. The squad streak sits alongside it as a second, visible counter.

### Why This Might Work

The core bet is that peer accountability is a stronger retention lever than individual accountability, because:

1. The cost of breaking the chain isn't just your own streak — it's letting down three other people.
2. Existing streak anxiety already motivates solo users, and the loss is self-contained. Squad streak anxiety adds asymmetric social loss that is known to be more motivating in other domains (e.g. workout partners, book clubs).
3. Duolingo has tried solo features and notification pressure; it has not deeply tested team-based retention mechanics.

### Basic User Flow

1. Opted-in users are auto-matched into squads of four based on timezone and active-hour overlap. Identity is anonymous by default (a chosen display name and avatar, no real name).
2. Squad dashboard appears as a second pane in the home screen, showing each squadmate's status today (Done / Pending / Missed) and the collective streak counter.
3. When one squadmate hasn't completed their lesson by a configurable "squad deadline" (e.g. 3 hours before midnight in the squad's timezone), all members get a soft notification: "Your squad is counting on Alex."
4. If the squadmate still hasn't completed by midnight, the squad streak breaks.
5. Each squad can spend a shared pool of Streak Freeze items to rescue a teammate — items are earned collectively through squad activity.

### Supporting Mechanics

- **Squad chat.** Limited to preset reactions and fixed phrases at launch. Free-text chat is a later, gated feature. Intent is to keep moderation surface area minimal.
- **Squad leaderboards.** Weekly ranking across squads in the same league-like cohort, with perks for top squads. Distinct from the existing individual Leagues feature.
- **Reshuffling.** If a squad goes inactive (streak breaks and isn't rebuilt within 7 days), remaining active members are re-matched into new squads. Inactive users sit out a week before being re-matched.

### Monetization Angle

- Streak Freezes for squad use are purchasable. A squad under threat has a higher willingness-to-pay than an individual.
- "Squad Revival" — a paid one-time rescue after a squad streak breaks, which restores the streak for all four members. Available only to Super subscribers, positioning Super as protecting the squad.

### Rollout

- Opt-in beta in a single market (proposed: UK or Canada) for six weeks.
- Limited to casual and early-streaker cohorts (streaks under 180 days) for the beta. Power streakers are excluded at launch to protect the long-streak base.
- Measured on 30-day and 90-day retention of squad members vs. a matched control cohort not offered the feature.

### Framing

Peer accountability is underused in consumer retention mechanics. If it moves 12-month subscriber retention by even 1–2 percentage points, the LTV impact across the subscriber base is substantial. If it works, the same pattern could be extended to the math and music verticals, and potentially to the Max tier as a premium social experience.

The prior proposal — a "friends tab" with opt-in individual friend connections — did not move retention in internal tests. The difference here is that the squad is auto-formed and the streak is genuinely shared, creating real rather than theoretical social pressure.
