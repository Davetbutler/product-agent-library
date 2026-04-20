from __future__ import annotations

import argparse
import datetime as dt
import os
import re
import sys
import textwrap
from pathlib import Path


HERE = Path(__file__).resolve().parent
PROMPT_DIR = HERE / "prompts"
OUTPUT_DIR = HERE / "outputs"
ENV_FILE = HERE / ".env"


def load_dotenv(path: Path) -> None:
    if not path.exists():
        return
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = value


load_dotenv(ENV_FILE)

from llm import call_claude  # noqa: E402  (imported after .env load so model default picks it up)

STEPS = [
    ("01_behavior_change.md", "Behavior Change"),
    ("02_assumption_fail.md", "Assumption Fail"),
    ("03_cheapest_test.md", "Cheapest Test"),
    ("04_success_metric.md", "Success Metric"),
]
OUTCOME_BRIEF_FILE = "05_outcome_brief.md"

NEXT_PREVIEW = {
    "Behavior Change": "stress-test the single biggest behavior bet and name what must be true for the proposal to work",
    "Assumption Fail": "design three cheap experiments, ordered cheapest first, that could validate or kill that assumption in under two weeks",
    "Cheapest Test": "lay out a three-rung metric ladder (week 1 / month 1 / day 90) for telling whether the behavior change actually happened",
    "Success Metric": "synthesize everything into the final Outcome Brief",
}


def main() -> int:
    parser = argparse.ArgumentParser(
        prog="solution-unpack",
        description="Run the four-question solution-unpack chain on a proposal.",
    )
    parser.add_argument(
        "--input",
        type=Path,
        help="Path to a file containing the proposal. If omitted, reads from stdin (Ctrl-D to end).",
    )
    parser.add_argument(
        "--context",
        type=Path,
        help="Optional path to a company/context file. Prepended to the transcript so every step sees it.",
    )
    parser.add_argument(
        "--non-interactive",
        action="store_true",
        help="Skip the per-step extra-context prompts. Useful for fast runs and dry tests.",
    )
    args = parser.parse_args()

    proposal = read_proposal(args.input)
    if not proposal.strip():
        print("No proposal provided. Exiting.", file=sys.stderr)
        return 1

    system_prompt = (PROMPT_DIR / "system.md").read_text(encoding="utf-8")
    transcript: list[tuple[str, str]] = []
    if args.context is not None:
        context_text = args.context.read_text(encoding="utf-8").strip()
        if context_text:
            transcript.append(("Company Context", context_text))
    transcript.append(("Proposal", proposal.strip()))

    print_preamble(args.input, args.context, proposal, args.non_interactive)

    for filename, label in STEPS:
        print(f"\n{'=' * 8} {label} {'=' * 8}\n", flush=True)
        prompt = build_prompt(PROMPT_DIR / filename, transcript)
        response = call_claude(prompt, system=system_prompt)
        print(response, flush=True)
        transcript.append((label, response))

        if not args.non_interactive:
            extra = prompt_for_extra_context(NEXT_PREVIEW.get(label, ""))
            if extra:
                transcript.append((f"User context after {label}", extra))

    print(f"\n{'=' * 8} Outcome Brief {'=' * 8}\n", flush=True)
    final_prompt = build_prompt(PROMPT_DIR / OUTCOME_BRIEF_FILE, transcript)
    brief = call_claude(final_prompt, system=system_prompt, max_tokens=6000, temperature=0.5)
    print(brief, flush=True)

    out_path = save(transcript, brief, proposal)
    print(f"\nSaved transcript and brief to {out_path}", flush=True)
    return 0


def print_preamble(
    proposal_path: Path | None,
    context_path: Path | None,
    proposal: str,
    non_interactive: bool,
) -> None:
    print()
    print("Solution unpack — let's translate this proposal into the bets it's making before you build it.")
    print()
    print("Working with:")
    if proposal_path is not None:
        print(f"  Proposal: {proposal_path}")
    else:
        print("  Proposal: (pasted via stdin)")
    if context_path is not None:
        print(f"  Context:  {context_path}")
    else:
        print("  Context:  (none — reasoning from the proposal alone)")

    idea_name, goal_text = extract_proposal_summary(proposal)
    if idea_name or goal_text:
        print()
        if idea_name:
            print(f"The proposal: {idea_name}")
        if goal_text:
            print(
                textwrap.fill(
                    goal_text,
                    width=88,
                    initial_indent="The goal:    ",
                    subsequent_indent="             ",
                )
            )

    print()
    print("Here's how I'll work through it:")
    print("  1) Behavior Change  — the bets your proposal is quietly making, ranked")
    print("  2) Assumption Fail  — the single thing that must be true for it to work")
    print("  3) Cheapest Test    — three experiments you could run in under two weeks")
    print("  4) Success Metric   — a week-1 / month-1 / day-90 metric ladder")
    print("  5) Outcome Brief    — a one-page synthesis you can share with your team")
    print()
    if not non_interactive:
        print(
            "After each step I'll pause so you can add context or corrections "
            "before I continue. Press Enter to skip."
        )
        print()
    print("Starting with Behavior Change.", flush=True)


def extract_proposal_summary(proposal: str) -> tuple[str | None, str | None]:
    idea_name = None
    goal_text = None

    name_match = re.search(
        r"^##\s*Idea Summary:\s*(.+?)\s*$", proposal, re.MULTILINE
    )
    if name_match:
        idea_name = name_match.group(1).strip()

    goal_match = re.search(
        r"^#\s*Goal\s*$\n+(.+?)(?=\n#|\Z)", proposal, re.MULTILINE | re.DOTALL
    )
    if goal_match:
        goal_text = " ".join(goal_match.group(1).strip().split())

    return idea_name, goal_text


def read_proposal(path: Path | None) -> str:
    if path is not None:
        return path.read_text(encoding="utf-8")
    print("Paste your proposal. End with Ctrl-D on its own line:\n", flush=True)
    return sys.stdin.read()


def prompt_for_extra_context(next_preview: str) -> str:
    if next_preview:
        print(f"\nNext I'll {next_preview}.", flush=True)
        prompt = "Anything you'd like me to factor in before I do? (Enter to skip): "
    else:
        prompt = "\nPress Enter to proceed, or type extra context/comment: "
    try:
        line = input(prompt)
    except EOFError:
        return ""
    return line.strip()


def build_prompt(template_path: Path, transcript: list[tuple[str, str]]) -> str:
    template = template_path.read_text(encoding="utf-8")
    return template.replace("{{TRANSCRIPT}}", format_transcript(transcript))


def format_transcript(transcript: list[tuple[str, str]]) -> str:
    parts = [f"## {label}\n\n{content}" for label, content in transcript]
    return "\n\n".join(parts)


def save(transcript: list[tuple[str, str]], brief: str, proposal: str) -> Path:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    timestamp = dt.datetime.now().strftime("%Y-%m-%d-%H%M")
    slug = slugify(first_line(proposal))
    path = OUTPUT_DIR / f"{timestamp}-{slug}.md"
    sections = [
        "# Solution Unpack",
        "",
        "## Outcome Brief",
        "",
        brief.strip(),
        "",
        "---",
        "",
        "## Full Transcript",
        "",
        format_transcript(transcript),
        "",
    ]
    path.write_text("\n".join(sections), encoding="utf-8")
    return path


def first_line(text: str) -> str:
    for line in text.splitlines():
        cleaned = line.strip().lstrip("#").strip()
        if cleaned:
            return cleaned
    return "proposal"


def slugify(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", "-", text).strip("-")
    return text[:60] or "proposal"


if __name__ == "__main__":
    raise SystemExit(main())
