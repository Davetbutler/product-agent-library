# AGENT.md — notes for future agents working on solution-unpack

Read this before editing. It captures design intent that isn't obvious from the code alone.

## What this is and who it's for

A curated prompt chain built for a **product manager pushing back on a stakeholder-framed feature request**. Canonical scenario: a stakeholder says "we need a dashboard," the PM runs this chain before committing to build, and walks out with either a sharper argument to push back with, a cheap test to run first, or a narrowed version of the build.

The four questions adapt a "resist the feature factory" framing:

1. **Behavior Change** — What problem does this feature *really* try to solve? (Translate solution back into bet.)
2. **Assumption Fail** — What would make this totally fail?
3. **Cheapest Test** — How do we validate before building?
4. **Success Metric** — What number confirms it worked?

Then a final **Outcome Brief** that synthesizes everything into one page.

Not a framework. Not a JSON generator. Not an oracle. The chain — the *order* of questions and the advisor posture — is the product. The AI's role is to make the PM **faster and more honest** at the diagnosis they'd be doing anyway.

### What this is NOT for

- Founder-led ideation on a new startup idea
- Technical derisking or architecture decisions
- GTM, launch, or pricing work
- General "run a bet check" on anything that isn't a stakeholder-framed feature request

Those should be separate chains (not yet built). The *shape* is portable — advisor framing, curated question order, accumulating transcript, narrative output — but the specific questions and priors must be tuned to the situation. Do not extend this chain to cover other cases; build a sibling chain with the right questions.

## Mental model

- **Transcript accumulates.** Each step's prompt template contains a `{{TRANSCRIPT}}` placeholder. Before calling the model, `cli.py` replaces it with every prior section (Company Context if present, Proposal, each completed step's answer, and any user interjections). The model sees everything so far on every call.
- **System prompt is fixed.** `prompts/system.md` sets the advisor identity and tone and is sent on *every* step. Step prompts don't re-establish role.
- **Output is narrative.** No JSON, no schemas, no rigid bullets. Light markdown structure is fine; bullet salad isn't. The one artifact the user shares with a team is the Outcome Brief at the end.
- **Routing is not yet built.** The long-term vision is multiple chains with a router that picks the right one for the situation. This repo is currently one chain only. Don't pre-build the router.

## Files and their roles

| File | Role |
|---|---|
| `cli.py` | Orchestrates the chain. Owns the transcript, the per-step loop, the interactive extra-context prompts, and the output file. |
| `llm.py` | Single function `call_claude(prompt, system=, model=, max_tokens=, temperature=)`. Uses `urllib` with a `curl` subprocess fallback for environments where `urllib` can't reach the API. No SDK dependency. |
| `prompts/system.md` | Advisor identity + tone. Edit carefully — it governs every step. |
| `prompts/NN_*.md` | Step templates. Must contain exactly one `{{TRANSCRIPT}}` placeholder, usually at the top. Below the placeholder is the step's task. |
| `prompts/05_outcome_brief.md` | Final synthesis. Called with higher `max_tokens` (6000) and lower temperature (0.5) — see `cli.py`. |
| `proposals/`, `contexts/` | Input fixtures for manual testing. Not wired into any automated test. |
| `outputs/` | Written by `cli.py`. Safe to delete; it's regenerated on each run. |

## Invariants — don't break these without a conversation

1. **Advisor framing in `system.md`.** The v1 mistake was opening prompts with "You are generating a memo." Keep the role: an advisor helping a real person avoid building the wrong thing.
2. **`{{TRANSCRIPT}}` placeholder.** Every step template must include it. `build_prompt()` in `cli.py` replaces it; if missing, that step runs blind.
3. **Narrative prose, no JSON.** Don't add "return valid JSON" instructions. Don't add structured-output tool calls. Users get prose; the Outcome Brief is the artifact.
4. **Each step can cite prior answers.** Because the full transcript is in context, step N can reference what step N-1 said. Prompts are written assuming this — don't strip the transcript to save tokens.
5. **User interjections are first-class.** After each step (unless `--non-interactive`), the user can type extra context that gets appended as `User context after <label>`. This folds into `{{TRANSCRIPT}}` for later steps. Don't remove this — it's the mechanism for correcting the chain mid-flight.

## Common edits

### Tuning a step's prompt
Edit the relevant `prompts/NN_*.md`. Keep `{{TRANSCRIPT}}` at the top followed by `---` and the step header. Test by running against both a thin proposal (`dashboard_request.md`) and a substantive one (`verifier_rounds.md` with `contexts/nillion.md`).

### Adding a step
1. Add `prompts/NN_new_step.md` with the `{{TRANSCRIPT}}` placeholder.
2. Add a `(filename, label)` tuple to `STEPS` in `cli.py`.
3. Add a one-line entry to `NEXT_PREVIEW` for the step *before* the new one, describing what comes next.
4. Renumber downstream files only if you care about ordering on disk — `STEPS` is the source of truth.

### Adding a whole new chain
Out of scope for this directory. Future chains should be sibling directories (e.g., `gtm-chain/`) with the same shape: `cli.py`, `prompts/system.md`, numbered step files, `{{TRANSCRIPT}}` convention. A router that picks between chains is a later concern.

### Changing the model
Set `SOLUTION_UNPACK_MODEL` in `.env`. Default is `claude-sonnet-4-6`. The Outcome Brief uses `max_tokens=6000` and `temperature=0.5`; other steps use defaults (4096, 0.7).

## Things to avoid

- **Don't extend `premortem/` (v1).** It's the JSON-schema version being superseded. Confirm with the user before touching it.
- **Don't add dependencies.** `llm.py` is deliberately stdlib-only. The curl fallback exists because some environments block direct `urllib` calls to the Anthropic API.
- **Don't convert output to structured data.** If you find yourself wanting JSON, the user wants prose. If evals need structure later, add a separate extraction pass — don't corrupt the user-facing output.
- **Don't build the router yet.** There's only one chain. A router without chains to route between is speculative work.
- **Don't add per-step system prompts.** One `system.md` for the whole chain. Role drift between steps is a smell.

## Testing the flow

No automated tests. The manual loop:

```bash
python3 solution-unpack/cli.py \
  --input solution-unpack/proposals/<proposal>.md \
  --context solution-unpack/contexts/<context>.md \
  --non-interactive
```

Then read `outputs/<timestamp>-<slug>.md` critically. Signs the chain is working:

- Step 1 names behavior changes, not features. The "single biggest bet" should feel uncomfortable, not obvious.
- Step 2 is willing to say "the user has not shown evidence for this." If every assumption is judged well-evidenced, the advisor is flattering.
- Step 3's cheapest experiment should be runnable this week. If it requires building the feature, the step failed.
- Step 4 avoids vanity metrics (signups, page views, raw adoption). The day-90 rung should measure the actual behavior change.
- Outcome Brief fits on roughly one screen and an operator could act from it alone.

If any of these fail, the fix is almost always in the relevant step's prompt, not in `cli.py`.
