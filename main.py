#!/usr/bin/env python3
"""Pick the best one-word entry from a shortlist and write it to /output/entry.txt.

Contest: "One Word for the Boss" (make.fun, slug
u-swift-badger-44-one-word-for-the-boss-6b48c735, $2, winner takes all,
entries close 28 Nov 2026 18:55 WIB, exactly one word of 1-30
characters).

How the winner was chosen (staging scorecard, 28 Nov 2026):
- Rubric: the 5 published judge criteria, each scored 1-5, total /25,
  converted to /10 (total x 0.4), over 10 candidates; the top 5 are the
  FINALISTS below, with their exact rubric totals.
- Panel: not run — no panel score exists and none was invented, so the
  combined score here is the rubric score alone.
- Winner: #10, "Overhead" (10.00, a perfect 25/25) — two jokes in one
  word: the boss as management overhead (a cost on the books) and the
  boss literally hovering overhead, watching. True in every workplace,
  fresh, and it lands without a caption.

The program re-derives the pick from the scores: highest combined score
wins, ties go to the earliest candidate in the list. Note the 8.00 tie:
"Ghost" ranks above "Demotivation" because it appears earlier in the
candidate list; both sit well below the perfect 10.00 winner, so the
tie never affects the pick.

v6 adds JUDGES_NOTES (the per-finalist judging notes from the scorecard)
and stricter validation: the entry must be exactly one word with no
leading/trailing whitespace, so a stray newline can never slip into the
submitted text.
"""

import os

WINNER = "Overhead"
MAX_CHARS = 30
ONE_WORD = True

# Top 5 of 10 candidates by rubric total, highest first.
FINALISTS = [
    "Overhead",
    "Unreachable",
    "Omnipresent",
    "Ghost",
    "Demotivation",
]

# Rubric totals (/10) from scorecard.md, exactly as staged.
RUBRIC = {
    "Overhead": 10.00,
    "Unreachable": 8.80,
    "Omnipresent": 8.40,
    "Ghost": 8.00,
    "Demotivation": 8.00,
}

# Panel scores: none — the panel was not run, see docstring.
PANEL = {}

# Final combined score = rubric score (panel unavailable).
SCORES = dict(RUBRIC)

# Judging notes per finalist, quoted from the staging scorecard.
# The winner's note explains why it beat the runner-up; the runner-up
# notes explain why each fell short. Panel: no scores (not run, see above).
JUDGES_NOTES = {
    "Overhead":
        "WINNER. Two jokes in one word: the boss as management overhead "
        "(a cost on the books) and the boss literally hovering overhead, "
        "watching. True in every workplace, fresh, and it lands without "
        "a caption.",
    "Unreachable":
        "Runner-up. Every worker has met the boss who never replies; "
        "true in every industry, though a little plain.",
    "Omnipresent":
        "The boss who is somehow everywhere at once — true, travels, "
        "and faintly ominous-funny.",
    "Ghost":
        "The boss who vanishes whenever work appears — funny and true; "
        "loses to the winner on freshness of angle.",
    "Demotivation":
        "A boss as pure demotivation is a solid lunch-table word; the "
        "joke is in the job title, not the word.",
}


def score(text: str) -> float:
    """Final combined score (/10) for a candidate."""
    return float(SCORES[text])


def pick_winner() -> str:
    """Highest score wins; ties go to the earliest candidate."""
    best = FINALISTS[0]
    best_score = score(best)
    for candidate in FINALISTS[1:]:
        candidate_score = score(candidate)
        if candidate_score > best_score:
            best, best_score = candidate, candidate_score
    return best


def validate(text: str) -> None:
    # Stricter than the contest minimum: the entry must be exactly one
    # word, with no leading/trailing whitespace and no line breaks, so
    # the file we write is exactly the staged winner text.
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must contain non-whitespace text")
    if ONE_WORD and len(text.split()) != 1:
        raise ValueError("entry must be exactly one word")


def main() -> None:
    winner = pick_winner()
    validate(winner)

    print(f"{'score':>6}  candidate")
    for candidate in sorted(FINALISTS, key=score, reverse=True):
        mark = "  <-- pick" if candidate == winner else ""
        print(f"{score(candidate):>6.2f}  {candidate}{mark}")
    print(f"judge: {JUDGES_NOTES[winner]}")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(winner)


if __name__ == "__main__":
    main()
