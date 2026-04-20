# AGENT.md — repo-level guidance

This repo is a library of curated prompt chains for PM work. Each chain lives in its own top-level directory with its own `README.md` and `AGENT.md`. Read the per-chain `AGENT.md` before editing any specific chain — it captures design intent the code alone won't tell you.

## The shape of the repo

- **One directory per chain.** Sibling dirs at the repo root. Current: `solution-unpack/`. Planned siblings: new-idea framing, technical derisking, GTM.
- **Each chain is self-contained.** `cli.py`, `llm.py`, `prompts/system.md`, numbered `prompts/NN_*.md` step files, `{{TRANSCRIPT}}` placeholder convention, `proposals/` and `contexts/` fixtures, `outputs/` for generated artifacts.
- **Output is narrative prose, never JSON.** The artifact at the end of each chain is a one-page brief. An earlier version produced JSON-shaped output; it was rewritten because the structure was hiding the thinking.
- **The shared spine is a bet check:** name the bets → find the weakest → test it cheap → measure what mattered. Every chain adapts this spine to its situation by changing the opening move and tuning priors.

## Invariants — don't break without a conversation

1. **Chains are independent.** Do not factor shared utilities out of `cli.py` yet. Three similar `cli.py` files across chains is fine; a premature abstraction layer is worse than duplication at this stage.
2. **No router.** The long-term vision is multi-chain routing with the pick + reason surfaced to the user. It's speculative until there are ≥3 chains in active use. Do not pre-build it.
3. **New situations = new chains, not extensions.** If the user asks for functionality that doesn't fit an existing chain's situation, build a sibling directory. The specific questions and priors inside a chain are tuned to its situation — that's the whole premise. Generalizing a chain across situations breaks the product.
4. **No dependencies.** `llm.py` is stdlib-only (`urllib` + `curl` fallback). Don't add the Anthropic SDK or any third-party library without explicit user sign-off.
5. **No per-step system prompts.** One `system.md` per chain governs every step. Role drift between steps is a smell.

## When the user asks for a new chain

1. Ask which **concrete situation** it's for — not the topic, but the moment in a PM's week it gets used. "GTM" isn't a situation; "the night before a launch plan goes to the CEO" is.
2. Propose 3–5 questions that adapt the bet-check spine to that situation. Get the user's agreement on the questions before writing prompts.
3. Copy the directory structure from `solution-unpack/` as the skeleton. Do not reuse step prompts verbatim — fresh priors per situation.
4. Write the per-chain `README.md` and `AGENT.md` from scratch, matching the tone of the existing ones.

## When working across multiple chains

- Don't refactor shared patterns until there are ≥3 chains and the shared shape is obvious. Until then, duplication is documentation.
- If you notice divergence in `llm.py` across chains (e.g. one has a retry, another doesn't), flag it to the user — don't silently converge them.

## Things to avoid

- Don't build a shared `common/` or `lib/` directory.
- Don't add JSON/structured-output instructions to any prompt.
- Don't add a web UI, Streamlit wrapper, or notebook — the CLI-plus-output-file shape is deliberate.
- Don't commit anything in `solution-unpack/contexts/nillion*` or `solution-unpack/proposals/nillion_*` — those are real-company fixtures and are gitignored. If you need a public fixture, write a synthetic one.

## Repo layout

```
product_agent/
  README.md           # public-facing narrative
  AGENT.md            # this file
  .gitignore
  solution-unpack/    # first chain — stakeholder-handed solution → bet check
    README.md
    AGENT.md
    cli.py
    llm.py
    prompts/
    proposals/
    contexts/
    outputs/          # gitignored — regenerated on each run
```
