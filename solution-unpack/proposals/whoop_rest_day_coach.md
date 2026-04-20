# Goal

Lift 12-month subscription retention by giving users an unambiguous, memorable story that Whoop prevented an injury, an illness, or a burnout cycle — moving the product from "metric dashboard I glance at" to "coach I follow."

# Proposal

## Idea Summary: AI Rest-Day Coach

### Concept

When a user's morning Recovery score is in the red (below 34%), the Whoop app pushes a directive notification — not a suggestion — telling the user to skip their planned workout today. The language shifts from Whoop's current soft tone ("you might consider a lighter day") to an unambiguous rest instruction ("Rest today. Training on this recovery increases your injury risk significantly.").

If the user ignores the directive and logs or records a workout anyway, the AI:

1. Flags the override in the user's journal automatically.
2. Shows a post-workout note the next morning, with the recovery cost.
3. After 2 overrides in a 7-day window, sends a weekly digest email to the user's linked coach (if set up) summarizing the pattern.

### Why This Is Different From Current Coaching Suggestions

Whoop today tells users what their recovery is and leaves the decision to them. That is the right default for mature athletes but is also the reason many users report "I stopped looking at it" — low-recovery mornings produce a number without a clear instruction, and the user either trains through it or skips for their own reasons. Either way, Whoop didn't add decision value.

This proposal takes a directive posture on the specific case where the recovery-science story is strongest: red recovery. If Whoop's own science says you shouldn't train, the app should say so plainly. Anything less is hedged.

### Basic Flow

1. User opts into the AI Rest-Day Coach during setup or later in settings. Opt-in required; not a default-on change.
2. Optionally, user links a coach by email. Coach is notified and consents before any data is shared.
3. Each morning, if Recovery < 34%, the app pushes a directive notification. The app's home screen likewise shows "Rest today" as the headline rather than the current "Recovery: 31%."
4. If the user logs a workout that day (via Whoop's own strain detection or via Strava/TrainingPeaks integration), the override is recorded.
5. After 2 overrides in 7 days, a weekly coach digest email is queued, sent the following Monday. Digest shows dates, recovery levels, strain logged, and the AI's commentary.
6. Users can toggle between "coach mode" (directive) and "classic mode" (soft suggestions) at any time in settings.

### What Makes This High Stakes

- **Directive posture is new.** Whoop's science credibility must hold up to scrutiny if the app is taking a directive position. Any false-negative (user rests on Whoop's advice when they felt fine) is a more emotional product failure than any suggestion would have been.
- **Coach loop introduces a social-accountability layer.** For serious athletes, coach involvement can be positive or intrusive depending on the pre-existing relationship. The proposal assumes linked coaches consent to receive the digest.
- **Casual users may over-rest.** Red recovery for a deconditioned user is not the same as red recovery for a competitive athlete. The model may need per-segment calibration.

### Measurement

- 12-month subscription retention: coach-mode cohort vs. classic-mode cohort, matched on prior engagement.
- Daily app open rate on the morning of red-recovery days.
- Override rate (proportion of red-recovery days where the user trained anyway).
- Self-reported "Whoop prevented an injury or illness" survey rate at 6 and 12 months.
- Coach-linked user retention delta vs. non-coach-linked users in the same cohort.

### Rollout

- Opt-in beta to a cohort of serious amateur users (defined by prior high compliance and strain patterns) for 8 weeks.
- Coach-linked mode available only to users with a verified coach email, in a separate cohort.
- Broader rollout gated on retention lift at 90 days and an override rate below a defined threshold (proxy for user trust in the directive).

### Framing

Whoop's retention problem is that the product doesn't make itself indispensable. A user who "stops checking" is a user who doesn't cancel out of dissatisfaction but because the product failed to be load-bearing. Directive coaching on red-recovery days is the smallest, highest-conviction place to test whether shifting product posture from dashboard to coach moves the retention needle.

If it works, the posture can extend to high-strain warnings, sleep debt, and training-plan integration. If it doesn't, the test was cheap and scoped; the product can revert to soft language for the cohort.

The load-bearing bet is that serious athletes will treat a directive from Whoop as authoritative enough to change their training decision. They already have coaches, programs, and intuition. Whoop needs to earn that authority, and the directive language is itself the bet being made.
