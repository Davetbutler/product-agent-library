# product_agent

A growing library of prompt chains I use to do product work — translating fuzzy stakeholder asks, stress-testing decisions before committing, pushing back on solutions handed down as features. Each chain is short, opinionated, and designed to be run in the middle of real work — not as a demo.

Shipped as a CLI toolkit, not a chatbot.

## The thesis

Most "AI for PMs" tooling is a chatbot with a product-flavored system prompt. That's a worse version of ChatGPT. The useful thing is what a sharp advisor actually does: ask the right questions in the right order, push back when the thinking is thin, and refuse to let you move on until you've named what you're really betting on.

This library encodes that kind of thinking as **curated chains** — short, opinionated sequences of questions where each step's answer feeds the next. Output is narrative prose. The artifact at the end of each chain is a one-page brief you can paste into a doc or bring to your stakeholder.

The earlier version of this repo tried to produce JSON-shaped "pre-mortems." It was rewritten when it became clear the structure was hiding the thinking rather than sharpening it. What's here now is the second attempt, and the shape that followed from actually using it.

## The shared spine: bet check

Every chain in this library is a variation on the same four moves:

1. **Name the bets** — what does this proposal need real people to start doing?
2. **Find the weakest** — which bet, if it doesn't pay off, makes the rest moot?
3. **Test it cheap** — what's the smallest experiment that could kill it this week?
4. **Measure what mattered** — what number, months later, confirms the behavior actually changed?

That's the spine. Each chain adapts it to one concrete PM situation by changing the opening move and tuning the priors.

## What's in the library

### [`solution-unpack/`](./solution-unpack/README.md)
For when a stakeholder has handed you a solution — "we need a dashboard" — and you're about to build it without questioning the frame. The chain translates the solution back into the behavior changes it's secretly betting on, then runs the bet check on those. Walk out with a sharper argument, a cheap test, or a narrower build.

### Planned

- **new-idea framing** — founder/PM has a fresh idea and needs to turn fuzz into testable bets.
- **technical derisking** — a build decision where the risk is in the architecture, not the user.
- **gtm** — a launch plan where the bets are channel, price, and ICP fit.

Each chain gets built when I've hit the situation enough times to know the right questions. Shipping a chain I haven't actually used would be the exact failure mode this library is designed to avoid.

## Using it

Each chain is self-contained: its own `cli.py`, `prompts/`, and README. Start with the chain-specific docs.

Requires Python 3.11+ and an Anthropic API key. No dependencies — stdlib only (`urllib` with a `curl` fallback).

```bash
# Example — run the solution-unpack chain from the repo root
python3 solution-unpack/cli.py --input solution-unpack/proposals/<your-proposal>.md
```

See `solution-unpack/README.md` for the full set of flags.

## Status

Active personal toolkit. Chains get added when a real situation warrants one; nothing is built for demo. Patterns here might be useful to other PMs trying to move past feature-factory mode — feedback, issues, and "I wish a chain existed for X" notes are welcome.
