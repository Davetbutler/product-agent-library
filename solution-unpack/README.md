# solution-unpack

A four-question thinking chain for product managers who have been handed a feature request as a solution ("we need a dashboard") and want to push back with better thinking *before* committing to build.

## Why this exists

Most PMs believe they're outcome-driven. In practice, the system pulls them into feature-factory mode:

- **Stakeholders speak in solutions.** "We need a dashboard" is easier to act on than "improve retention by 15%."
- **Outcomes are fuzzy, features are shippable.** Jira rewards output, not behavior change.
- **The feedback loop is too slow.** By the time there's data to course-correct, next quarter's roadmap is already locked.

This chain is one PM-sized tool against those forces. It does not do the diagnosis for you — it makes you **faster and more honest** doing it yourself. A good run leaves the PM with a sharper argument to take back to the stakeholder, not a finished answer.

## The chain

Four questions, plus a final synthesis:

1. **Behavior Change** — What problem is this feature really trying to solve? List the behavior changes the proposal is betting on, rank them by likelihood, name the single biggest bet.
2. **Assumption Fail** — What would make this totally fail? State the one thing that must be true and say honestly whether there's evidence or wishful thinking.
3. **Cheapest Test** — How do we validate before building? Three experiments, cheapest first, all runnable in under two weeks.
4. **Success Metric** — What number confirms it worked? A three-rung metric ladder (week 1 / month 1 / day 90) with decision thresholds.
5. **Outcome Brief** — One page of narrative prose the PM can paste into a doc or bring to their stakeholder.

Between steps the CLI previews the next step and invites the PM to fold in extra context, which gets appended to the accumulating transcript.

## Part of a toolkit

This is the first of what will become several curated chains, each tuned for a different PM situation — `solution-unpack` (this one, for stakeholder-handed feature requests), new-idea framing, technical derisking, GTM, and so on. The shared spine across chains is a **bet check**: name the bets, find the weakest, test it cheap, measure whether it paid off. The specific questions and priors are tuned to the situation and should not be generalized across situations. v1 (`premortem/` sibling directory) produced JSON-shaped output and is being superseded — don't extend it without checking.

## Install

Requires Python 3.11+ and an Anthropic API key.

```bash
cd solution-unpack
cp .env.example .env   # if present; otherwise create one
# Put ANTHROPIC_API_KEY=sk-ant-... in .env
```

No dependencies — `llm.py` uses stdlib `urllib` with a `curl` fallback.

## Run

From the **repo root** (not from inside `solution-unpack/`):

```bash
# Interactive, paste-in proposal:
python3 solution-unpack/cli.py

# With a proposal file:
python3 solution-unpack/cli.py --input solution-unpack/proposals/dashboard_request.md

# With a proposal AND a company context file (prepended to transcript so every step sees it):
python3 solution-unpack/cli.py \
  --input solution-unpack/proposals/verifier_rounds.md \
  --context solution-unpack/contexts/nillion.md

# Skip the per-step extra-context prompts (fast/dry runs):
python3 solution-unpack/cli.py --input <file> --non-interactive
```

Each step streams its response to stdout as it completes. At the end, the full transcript and Outcome Brief are written to `outputs/YYYY-MM-DD-HHMM-<slug>.md`.

## Layout

```
solution-unpack/
  cli.py              # entry point — orchestrates the chain
  llm.py              # thin Anthropic Messages API client (urllib + curl fallback)
  .env                # ANTHROPIC_API_KEY, optional SOLUTION_UNPACK_MODEL override
  prompts/
    system.md         # advisor-identity system prompt, used for every step
    01_behavior_change.md
    02_assumption_fail.md
    03_cheapest_test.md
    04_success_metric.md
    05_outcome_brief.md
  proposals/          # example proposals for testing the flow
  contexts/           # reusable company-context files (optional --context)
  outputs/            # timestamped transcripts + briefs (written by cli.py)
```

## Configuration

- `ANTHROPIC_API_KEY` — required. Loaded from `.env` or the environment.
- `SOLUTION_UNPACK_MODEL` — optional. Defaults to `claude-sonnet-4-6`.

## Testing the flow

There is no unit-test suite. "Testing" means running the chain end-to-end against a proposal and reading the transcript critically. Useful fixtures live in `proposals/` and `contexts/`. The dashboard example is intentionally thin (stakeholder belief with no evidence) — good for checking that the advisor pushes back rather than flattering the idea.
