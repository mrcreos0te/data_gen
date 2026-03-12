"""
Phrase banks for natural language variety in math chain-of-thought generation.

Each category provides 15-20+ variants so that prose stays fresh across
large corpora.  Helper functions draw randomly from each bank.
"""

import random
from typing import Callable

# ── Generic problem openings ───────────────────────────────────────────────────
OPENINGS_GENERAL: list[str] = [
    "Consider the following.",
    "Let us examine a straightforward calculation.",
    "We begin with a simple arithmetic problem.",
    "Here we work through a numerical example.",
    "Suppose we wish to find the result of the following operation.",
    "We now turn to a calculation that proceeds as follows.",
    "The task at hand is to evaluate this expression.",
    "Let us work through this step by step.",
    "We can approach this problem systematically.",
    "Working through this carefully yields a clear answer.",
    "The calculation proceeds as follows.",
    "This problem can be solved by direct computation.",
    "A useful exercise is to compute the following.",
    "We are asked to find a specific numerical value.",
    "The following illustrates a fundamental arithmetic principle.",
    "Consider the problem posed as follows.",
    "We proceed with the following computation.",
    "Let us carry out the arithmetic.",
    "Here is a problem we can solve step by step.",
    "The following calculation is instructive.",
    "We turn our attention to a concrete example.",
    "Let us now work through the numbers carefully.",
]

# ── First-step starters ────────────────────────────────────────────────────────
STEP_STARTERS: list[str] = [
    "First,",
    "To begin,",
    "Starting with the given values,",
    "The first step is to",
    "We proceed by",
    "Initially,",
    "Our first task is to",
    "We start by",
    "At the outset,",
    "The process begins with",
    "We open by",
    "We commence by",
    "To start,",
    "As a first step,",
    "Setting out,",
    "Taking the first step,",
    "Beginning the calculation,",
    "The calculation starts by",
]

# ── Mid-chain result connectors ────────────────────────────────────────────────
CONNECTORS: list[str] = [
    "This gives us",
    "which yields",
    "producing",
    "the result being",
    "we therefore obtain",
    "from which we get",
    "giving",
    "resulting in",
    "and so we have",
    "thus arriving at",
    "the value is therefore",
    "this evaluates to",
    "which comes to",
    "and this equals",
    "the computation gives",
    "we arrive at",
    "this results in",
    "hence we obtain",
    "so the value is",
    "which amounts to",
]

# ── Next-step connectors ───────────────────────────────────────────────────────
NEXT_STEP_CONNECTORS: list[str] = [
    "Next,",
    "Then,",
    "Subsequently,",
    "Following this,",
    "Proceeding further,",
    "Moving on,",
    "Continuing,",
    "We then",
    "Having obtained this,",
    "With this value in hand,",
    "Building on this result,",
    "Using this,",
    "From here,",
    "At this stage,",
    "We now",
    "This done,",
    "Carrying forward,",
    "In the next step,",
    "Turning to the next part,",
    "With that established,",
]

# ── Conclusion phrases ─────────────────────────────────────────────────────────
CONCLUSIONS: list[str] = [
    "The final result is therefore",
    "We conclude that the answer is",
    "This gives a final value of",
    "And so we arrive at",
    "The answer is thus",
    "We can state that the result is",
    "In conclusion, the value is",
    "The calculation yields a final answer of",
    "Therefore, the result is",
    "Thus, the final answer is",
    "The solution is therefore",
    "We have determined that the answer is",
    "Completing the calculation, we find the answer to be",
    "The result of our computation is",
    "It follows that the final value is",
    "Our calculation shows the answer to be",
    "The computation concludes with the value",
    "We obtain a final result of",
    "And so the answer is",
    "The answer, arrived at through this process, is",
    "We find that the answer is",
    "The numbers reveal that the answer is",
]

# ── Verification phrases ───────────────────────────────────────────────────────
VERIFICATION_PHRASES: list[str] = [
    "We can verify this by checking that",
    "To confirm our answer, we note that",
    "As a check,",
    "We may verify this result by observing that",
    "Indeed, we can confirm:",
    "To validate this answer,",
    "A quick check confirms:",
    "Checking our work,",
    "We verify by noting that",
    "To double-check,",
    "Confirming the result,",
    "A simple verification shows",
    "We confirm this by",
    "One way to check is to note that",
    "To be certain of our answer,",
    "We can sanity-check by observing",
    "This result can be cross-checked:",
]


# ── Helper functions ───────────────────────────────────────────────────────────

def random_opening() -> str:
    """Return a random generic opening phrase."""
    return random.choice(OPENINGS_GENERAL)


def random_step_starter() -> str:
    """Return a random first-step starter phrase."""
    return random.choice(STEP_STARTERS)


def random_connector() -> str:
    """Return a random mid-chain connector phrase."""
    return random.choice(CONNECTORS)


def random_conclusion() -> str:
    """Return a random conclusion phrase."""
    return random.choice(CONCLUSIONS)


def random_next_step() -> str:
    """Return a random connector for moving to the next step."""
    return random.choice(NEXT_STEP_CONNECTORS)


def random_verification() -> str:
    """Return a random verification/check phrase."""
    return random.choice(VERIFICATION_PHRASES)


def should_verify() -> bool:
    """Return True approximately 30 percent of the time."""
    return random.random() < 0.30


def should_use_paragraph_break() -> bool:
    """Return True approximately 30 percent of the time."""
    return random.random() < 0.30


def cap(s: str) -> str:
    """Capitalise the first character of a string."""
    return s[:1].upper() + s[1:] if s else s
