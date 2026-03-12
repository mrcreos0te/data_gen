"""
math_cot_generator.py
=====================
Generates math chain-of-thought examples formatted as natural expository prose,
suitable for use as LLM pre-training data.

Each example reads like a paragraph from a mathematics textbook — no Q/A
labels, no bullet points, no numbered steps.  Every example is independently
verified before being written to disk; failed verifications are logged and
discarded.

Usage
-----
    python math_cot_generator.py --num-examples 100000 --output math_corpus.txt

Run with --help for the full list of options.
"""

from __future__ import annotations

import argparse
import random
import sys
import time
from collections import deque
from pathlib import Path
from typing import Optional

from operations import (
    TIER1_CLASSES,
    TIER2_CLASSES,
    TIER3_CLASSES,
    ALL_CLASSES,
)
from operations.base import Operation

# Maps class name (case-insensitive) → class object, for --operation lookup
_NAME_TO_CLASS: dict[str, type[Operation]] = {
    cls.__name__.lower(): cls for cls in ALL_CLASSES
}


# ─────────────────────────────────────────────────────────────────────────────
# Sampling helpers
# ─────────────────────────────────────────────────────────────────────────────

def _build_pool(
    tier_weights: tuple[float, float, float],
) -> list[type[Operation]]:
    """
    Build a flat pool of Operation *classes* weighted by tier.

    The pool is used for random.choice() sampling, so tier proportions are
    approximated by replication.
    """
    w1, w2, w3 = tier_weights
    total = w1 + w2 + w3
    n1 = round(1_000 * w1 / total)
    n2 = round(1_000 * w2 / total)
    n3 = round(1_000 * w3 / total)

    pool: list[type[Operation]] = []
    for cls in TIER1_CLASSES:
        pool.extend([cls] * (n1 // len(TIER1_CLASSES)))
    for cls in TIER2_CLASSES:
        pool.extend([cls] * (n2 // len(TIER2_CLASSES)))
    for cls in TIER3_CLASSES:
        pool.extend([cls] * (n3 // len(TIER3_CLASSES)))
    return pool


# ─────────────────────────────────────────────────────────────────────────────
# Core generation loop
# ─────────────────────────────────────────────────────────────────────────────

def generate_corpus(
    num_examples: int,
    output_path: Path,
    seed: Optional[int],
    tier_weights: tuple[float, float, float],
    min_length: int,
    max_length: int,
    progress_every: int,
    operation: Optional[type[Operation]] = None,
) -> None:
    """
    Generate *num_examples* verified prose examples and write them to *output_path*.

    Parameters
    ----------
    num_examples   : total accepted examples to produce
    output_path    : destination .txt file
    seed           : optional RNG seed for reproducibility
    tier_weights   : (w1, w2, w3) unnormalised weights for tier 1/2/3
    min_length     : discard examples shorter than this (characters)
    max_length     : discard examples longer than this (characters)
    progress_every : print a progress line every N accepted examples
    operation      : if set, generate only from this single operation class
    """
    if seed is not None:
        random.seed(seed)

    if operation is not None:
        pool = [operation] * 1000
    else:
        pool = _build_pool(tier_weights)

    # Instantiate one object per class so we don't reconstruct on every sample
    instances: dict[type[Operation], Operation] = {cls: cls() for cls in set(pool)}

    total_attempts = 0
    total_failed_verify = 0
    total_too_short = 0
    total_too_long = 0
    accepted = 0

    opening_history: deque[str] = deque(maxlen=10)  # track last 10 opening patterns

    output_path.parent.mkdir(parents=True, exist_ok=True)
    start_time = time.monotonic()

    with output_path.open("w", encoding="utf-8") as fh:
        while accepted < num_examples:
            cls = random.choice(pool)
            op = instances[cls]
            total_attempts += 1

            try:
                result = op.generate()
            except Exception:
                # Silently skip any rare edge-case generation error
                total_failed_verify += 1
                continue

            # Verification
            try:
                ok = op.verify(result)
            except Exception:
                ok = False
            if not ok:
                total_failed_verify += 1
                continue

            text: str = result["text"].strip()

            # Length filter
            if len(text) < min_length:
                total_too_short += 1
                continue
            if len(text) > max_length:
                total_too_long += 1
                continue

            # Avoid repeating the same opening pattern within the last 10 examples.
            opening_pat = " ".join(text.split()[:4])
            if opening_pat in opening_history:
                continue
            opening_history.append(opening_pat)

            fh.write(text)
            fh.write("\n<|endoftext|>\n")
            accepted += 1

            if progress_every > 0 and accepted % progress_every == 0:
                elapsed = time.monotonic() - start_time
                rate = accepted / elapsed if elapsed > 0 else 0
                print(
                    f"  {accepted:,} / {num_examples:,} examples accepted  "
                    f"({rate:.0f}/s)  "
                    f"[attempts: {total_attempts:,}  "
                    f"failed verify: {total_failed_verify:,}  "
                    f"too short: {total_too_short:,}  "
                    f"too long: {total_too_long:,}]",
                    flush=True,
                )

    elapsed = time.monotonic() - start_time
    failure_rate = total_failed_verify / total_attempts if total_attempts else 0.0

    print("\n-- Generation complete --------------------------------------------------")
    print(f"  Output file      : {output_path}")
    print(f"  Total accepted   : {accepted:,}")
    print(f"  Total attempts   : {total_attempts:,}")
    print(f"  Failed verify    : {total_failed_verify:,}")
    print(f"  Too short (<{min_length} chars)  : {total_too_short:,}")
    print(f"  Too long  (>{max_length} chars): {total_too_long:,}")
    print(f"  Failure rate     : {failure_rate:.2%}")
    print(f"  Wall time        : {elapsed:.1f}s")


# ─────────────────────────────────────────────────────────────────────────────
# CLI
# ─────────────────────────────────────────────────────────────────────────────

def _parse_tier_weights(raw: str) -> tuple[float, float, float]:
    parts = raw.split(",")
    if len(parts) != 3:
        raise argparse.ArgumentTypeError(
            f"--tier-weights must be three comma-separated numbers, got: {raw!r}"
        )
    try:
        w = tuple(float(p) for p in parts)
    except ValueError:
        raise argparse.ArgumentTypeError(
            f"Could not parse tier weights as floats: {raw!r}"
        )
    if any(v < 0 for v in w):
        raise argparse.ArgumentTypeError("Tier weights must be non-negative.")
    return w  # type: ignore[return-value]


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description=(
            "Generate math chain-of-thought examples as expository prose "
            "for LLM pre-training."
        ),
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    p.add_argument(
        "--num-examples", type=int, required=True,
        help="Number of verified examples to generate.",
    )
    p.add_argument(
        "--output", type=Path, required=True,
        help="Output .txt file path.",
    )
    p.add_argument(
        "--seed", type=int, default=None,
        help="Random seed for reproducibility.",
    )
    p.add_argument(
        "--tier-weights", type=str, default="0.4,0.1,0.0",
        dest="tier_weights_raw",
        help="Comma-separated weights for tier 1, 2, 3 (e.g. '0.3,0.5,0.2').",
    )
    p.add_argument(
        "--min-length", type=int, default=30,
        help="Minimum character length per example.",
    )
    p.add_argument(
        "--max-length", type=int, default=800,
        help="Maximum character length per example.",
    )
    p.add_argument(
        "--progress-every", type=int, default=10_000,
        help="Print a progress line every N accepted examples.",
    )
    p.add_argument(
        "--operation", type=str, default=None,
        help=(
            "Restrict output to a single operation class, e.g. 'BasicAddition' "
            "or 'PercentageCalc'. Case-insensitive. "
            f"Available: {', '.join(sorted(c.__name__ for c in ALL_CLASSES))}"
        ),
    )
    return p


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    try:
        tier_weights = _parse_tier_weights(args.tier_weights_raw)
    except argparse.ArgumentTypeError as exc:
        parser.error(str(exc))

    op_class: Optional[type[Operation]] = None
    if args.operation is not None:
        key = args.operation.lower()
        if key not in _NAME_TO_CLASS:
            available = ", ".join(sorted(c.__name__ for c in ALL_CLASSES))
            parser.error(
                f"Unknown operation {args.operation!r}. Available: {available}"
            )
        op_class = _NAME_TO_CLASS[key]

    print(f"Math CoT Generator")
    print(f"  examples        : {args.num_examples:,}")
    print(f"  output          : {args.output}")
    print(f"  seed            : {args.seed}")
    if op_class:
        print(f"  operation       : {op_class.__name__} (single-class mode)")
    else:
        print(f"  tier weights    : {tier_weights}")
    print(f"  length range    : [{args.min_length}, {args.max_length}] chars")
    print()

    generate_corpus(
        num_examples=args.num_examples,
        output_path=args.output,
        seed=args.seed,
        tier_weights=tier_weights,
        min_length=args.min_length,
        max_length=args.max_length,
        progress_every=args.progress_every,
        operation=op_class,
    )


if __name__ == "__main__":
    main()
