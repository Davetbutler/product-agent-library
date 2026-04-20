# Goal

Give NIL holders a real recurring reason to stake on L2, and attract privacy-adjacent users from ecosystems that are not ideologically opposed to TEE-based verification.

# Proposal

## Idea Summary: Verifier Rounds for NIL Stakers

### Concept

Stake NIL on L2 and become eligible to participate in daily "verifier rounds" — short, browser-based tasks where a staker validates a small, randomized set of real Blacklight attestation reports. Stakers whose verdicts match consensus earn a pro-rata share of a daily reward pool.

The activity is grounded in what Nillion already does at the protocol level. Full-node verifiers validate TEE attestations today; the staker-verifier tier adds a lightweight, broadly-accessible layer of redundancy on top. The daily loop is not synthetic — it is a stripped-down version of the actual work the network performs.

### Why This Replaces the View-Key Mechanic

Three things change:

1. **No user secret is ever shared.** A staker-verifier only receives public attestation data and verifies it locally. No view keys, no wallet histories, no cryptographic access to any third party.
2. **The proof of "privacy activity" is the verification work itself**, not proof of external-chain usage. Stakers are contributing to privacy infrastructure by verifying it, which is an action that only makes sense in this ecosystem.
3. **The acquisition thesis shifts away from privacy maximalists.** We stop trying to convert Monero and Zcash users — a population with strong, justified objections to the prior mechanic — and target privacy-adjacent audiences that are already comfortable with TEE and ZK trust models.

### Basic User Flow

1. User bridges to L2 and stakes at least 1,000 NIL. (Lower threshold than prior proposal to reduce acquisition friction; tune after UX testing.)
2. Each day the protocol assigns the staker N attestation reports to verify. N scales sub-linearly with stake so participation matters more than whale size.
3. User visits the frontend, sees assigned rounds, and clicks Verify on each. A WASM verification client in the browser fetches the attestation, parses the quote, checks the certificate chain, and compares expected measurements. The user sees a pass/fail verdict and signs it.
4. At end-of-day, verdicts are compared across the staker pool. Stakers whose verdict matches consensus on all assigned rounds earn a share of the day's pool. Missed or wrong rounds forfeit that day's reward but do not slash stake at launch.
5. Over time, consistent correct participation accrues non-transferable "verifier reputation" on that wallet.

### Reward Structure

- Annual reward pool drawn from inflation, split into daily pools.
- Each day's pool is distributed pro-rata across stakers who correctly completed all assigned rounds that day.
- Stake size sets the base share; rounds-completed acts as a multiplier so purely passive large stakers do not dominate.

This preserves the original proposal's virtue — stake-size-weighted rewards that pull NIL into staking — while ensuring the reward is tied to observable action rather than an untrusted third-party attestation of external behavior.

### Acquisition: Privacy-Adjacent, Not Privacy-Maximalist

Target ecosystems whose users are already operating under TEE or ZK trust assumptions:

- Aztec, Railgun, Penumbra users
- Oasis, Secret, Phala holders
- Aleo and zkSync privacy-pool users
- Confidential compute developer communities (SGX/TDX/Nitro tinkerers)

Onboarding hook: a one-time bonus (e.g., 100 NIL worth of verifier credits) for any new L2 wallet that can produce a signature from a wallet that has previously interacted with a curated allowlist of privacy-adjacent public contracts. The signature is public and proves nothing sensitive — it only demonstrates prior engagement with the ecosystem we care about.

This replaces "prove you transact on Monero" with "prove you already live in the privacy-curious corner of Ethereum." The same spirit — rewarding an adjacent behavior — without asking anyone to share a key.

### Forward-Looking Access as a Hold Incentive

Staked NIL accrues non-transferable verifier reputation scored on consistent, correct participation. Reputation tiers gate early access to upcoming Nillion products (private AI inference, private data rooms, confidential compute marketplaces). This gives stakers a reason to hold and stay engaged even before those products ship: the reputation is building while they wait.

### Core Characteristics

- Staking plus daily participation, as before.
- Action is grounded in Nillion's actual protocol work, not proof of external chains.
- Acquisition targets a population that does not have ideological objections to the trust model.
- No user secrets are shared with any system, at any point.
- Forward-looking reputation creates a holding incentive decoupled from pure yield.

### Framing

This proposal keeps the prior proposal's structure — stake, qualify daily, earn pro-rata — but replaces the load-bearing assumption. The prior mechanic depended on privacy maximalists extending trust to a TEE they had not audited, in exchange for yield in a token they did not hold. That bet is one the pre-mortem and the author both said would not land. This proposal substitutes a testable, less-hostile bet: that privacy-adjacent users will participate in real verification work for a network that already has their mindshare-adjacent attention.
