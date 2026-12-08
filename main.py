#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Deterministically picks the strongest of seven candidate predictions by
scoring each against the judge brief's five criteria, most important first:

  1. Bold one-line prediction for crypto and AI in 2027 (not a hedge).
  2. Commits to a concrete outcome or mechanism (named capability,
     adoption milestone, or market structure).
  3. Bold: a claim that would surprise most readers if it came true.
  4. One sharp statement, no lists, caveats, or hedged alternatives.
  5. Connects crypto and AI plausibly inside 2027.

Criteria are weighted 5-4-3-2-1 in that order, so criterion 1 matters
most. Ties break toward the shorter text (fewer bytes win ties).

The winning line is written to /output/entry.txt and to entry.txt
next to this script. Output is deterministic: same input, same line.
"""

import os
from pathlib import Path

# Criterion weights, most important first (judge brief order).
WEIGHTS = (5, 4, 3, 2, 1)

# Each candidate: its line, its 0-5 scores on the five criteria above,
# and a short note on why it scores that way. Drafted fresh in this
# session; none is copied from another entry.
CANDIDATES = [
    {
        "text": (
            "In 2027, autonomous AI agents will trigger a $500 million "
            "crypto liquidation cascade in under an hour, forcing a "
            "leading lending protocol to add a human kill switch."
        ),
        "scores": (5, 5, 5, 5, 4),
        "note": (
            "A dated market event, not a trend: $500M, under an hour, "
            "and a structural consequence (a human kill switch). The "
            "surprise is the speed and scale; the plausibility is that "
            "automated liquidators already move that fast in DeFi."
        ),
    },
    {
        "text": (
            "In 2027, an AI agent will move more than $100 million from "
            "a top-20 DeFi treasury in a single on-chain vote, with no "
            "human approving the transfer."
        ),
        "scores": (5, 5, 4, 5, 4),
        "note": (
            "Concrete and checkable on-chain, and startling (a machine "
            "moving nine figures alone), but a single governance vote is "
            "a narrower shock than a market-wide cascade."
        ),
    },
    {
        "text": (
            "In 2027, a single AI agent will pay more Ethereum gas in "
            "one month than any human wallet on the network."
        ),
        "scores": (4, 4, 4, 5, 5),
        "note": (
            "Sharp and very checkable, but a gas leaderboard is a "
            "curiosity more than a market structure, so it scores lower "
            "on committing to a consequential outcome."
        ),
    },
    {
        "text": (
            "By the end of 2027, registered AI agents will outnumber "
            "human wallets on a major Layer 2, opening more accounts "
            "in a month than people do."
        ),
        "scores": (5, 4, 4, 4, 5),
        "note": (
            "A clear adoption milestone, but 'a major Layer 2' leaves "
            "the venue unnamed, which softens the commitment."
        ),
    },
    {
        "text": (
            "In 2027, the largest marketplace for agent work will refuse "
            "to pay for inference without a cryptographic attestation, "
            "and verifiable-inference escrow will pass $1 billion."
        ),
        "scores": (4, 5, 3, 3, 5),
        "note": (
            "Two claims in one sentence blunt the sharpness, and a $1B "
            "escrow milestone is a consensus-adjacent infrastructure "
            "story rather than a surprise."
        ),
    },
    {
        "text": (
            "In 2027, a frontier AI lab will launch its own settlement "
            "chain, pricing inference in its own token instead of dollars."
        ),
        "scores": (4, 4, 4, 4, 4),
        "note": (
            "A named mechanism and a real structural shift, but no "
            "threshold to check it against and no lab named, so the "
            "commitment is weaker than the event-driven candidates."
        ),
    },
    {
        "text": (
            "In 2027, decentralised GPU networks will supply more than "
            "10% of all rented inference compute, taking share from the "
            "largest cloud providers."
        ),
        "scores": (4, 4, 3, 4, 4),
        "note": (
            "A checkable share threshold, but a share-shift forecast "
            "reads as an industry trend, not a bold surprise."
        ),
    },
]


def weighted_total(scores):
    """Weighted sum of the five criterion scores, brief order first."""
    return sum(w * s for w, s in zip(WEIGHTS, scores))


def pick_winner(candidates):
    """Pick the best candidate: highest weighted total, then fewest bytes."""
    ranked = sorted(
        candidates,
        key=lambda c: (
            -weighted_total(c["scores"]),
            len(c["text"].encode("utf-8")),
            c["text"],
        ),
    )
    return ranked[0], ranked


def main():
    winner, ranked = pick_winner(CANDIDATES)
    line = winner["text"]

    # Gate: one line, 1-200 characters, UTF-8, not only whitespace.
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, f"entry length {len(line)} outside 1-200"
    assert line.strip(), "entry must not be only whitespace"
    line.encode("utf-8")

    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")
    local_entry = Path(__file__).resolve().parent / "entry.txt"
    local_entry.write_text(line, encoding="utf-8")
    # The two copies must be byte-identical; fail loudly if they ever drift.
    assert (out_dir / "entry.txt").read_bytes() == local_entry.read_bytes()

    print("Candidates ranked (weighted total / bytes):")
    for c in ranked:
        print(
            f"  {weighted_total(c['scores']):3d} / "
            f"{len(c['text'].encode('utf-8')):3d}  {c['text']}"
        )
    print(f"Winner ({len(line)} chars): {line}")


if __name__ == "__main__":
    main()
