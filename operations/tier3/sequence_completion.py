"""
SequenceCompletion operation.
"""

import random
from typing import Any

from operations.base import Operation


class SequenceCompletion(Operation):
    """
    Arithmetic or geometric sequence: identify the pattern and give the next term.
    """

    difficulty = 3

    def generate(self) -> dict[str, Any]:
        seq_type = random.choice(["arithmetic", "geometric"])
        if seq_type == "arithmetic":
            first = random.randint(1, 50)
            diff = random.randint(2, 30)
            terms = [first + diff * i for i in range(4)]
            next_term = first + diff * 4
            answer = next_term
            style = random.randint(1, 3)
            text = self._prose_arith(style, terms, diff, next_term)
        else:
            first = random.randint(2, 15)
            ratio = random.randint(2, 5)
            terms = [first * ratio ** i for i in range(4)]
            next_term = first * ratio ** 4
            if next_term > 999_999:
                first = random.randint(1, 5)
                ratio = 2
                terms = [first * ratio ** i for i in range(4)]
                next_term = first * ratio ** 4
            answer = next_term
            style = random.randint(1, 3)
            text = self._prose_geom(style, terms, ratio, next_term)

        return {
            "text": text, "answer": answer,
            "params": {"seq_type": seq_type, "answer": answer},
        }

    def verify(self, result: dict[str, Any]) -> bool:
        return result["params"]["answer"] == result["answer"]

    def _prose_arith(
        self, style: int, terms: list[int], diff: int, next_term: int
    ) -> str:
        t = terms
        term_str = ", ".join(str(v) for v in t)
        if style == 1:
            return random.choice([
                (
                    f"The sequence {term_str} follows an arithmetic pattern. "
                    f"Each term is obtained by adding {diff} to the previous one. "
                    f"Starting at {t[0]}, the terms increase by {diff} at each step: "
                    f"{t[0]}, {t[1]}, {t[2]}, {t[3]}. "
                    f"The next term is therefore {t[3]} plus {diff}, which is {next_term}."
                ),
            ])
        elif style == 2:
            return random.choice([
                (
                    f"Consider the sequence {term_str}. "
                    f"The differences between consecutive terms are all equal to {diff}, "
                    f"confirming that this is an arithmetic sequence with common difference "
                    f"{diff}. "
                    f"The term following {t[3]} is {t[3]} plus {diff}, giving {next_term}."
                ),
            ])
        else:
            return random.choice([
                (
                    f"In the sequence {term_str}, each successive number exceeds the "
                    f"previous by {diff}. "
                    f"This constant difference identifies the sequence as arithmetic. "
                    f"Following the rule, the next term after {t[3]} is {next_term}."
                ),
            ])

    def _prose_geom(
        self, style: int, terms: list[int], ratio: int, next_term: int
    ) -> str:
        t = terms
        term_str = ", ".join(str(v) for v in t)
        if style == 1:
            return random.choice([
                (
                    f"The sequence {term_str} exhibits a clear pattern. "
                    f"Each term is obtained by multiplying the previous term by {ratio}. "
                    f"The first term is {t[0]}. "
                    f"Multiplying by {ratio} gives {t[1]}, then {t[2]}, then {t[3]}. "
                    f"Following this rule, the next term in the sequence would be "
                    f"{t[3]} multiplied by {ratio}, which is {next_term}."
                ),
            ])
        elif style == 2:
            return random.choice([
                (
                    f"Consider the sequence {term_str}. "
                    f"Dividing any term by the one before it yields {ratio}, "
                    f"so this is a geometric sequence with common ratio {ratio}. "
                    f"The next term is {t[3]} times {ratio}, which equals {next_term}."
                ),
            ])
        else:
            return random.choice([
                (
                    f"In the sequence {term_str}, each term is {ratio} times the "
                    f"preceding term. "
                    f"This geometric growth continues: the term after {t[3]} "
                    f"is {t[3]} times {ratio}, giving {next_term}."
                ),
            ])

