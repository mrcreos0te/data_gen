"""
Combinatorics operation.
"""

import math
import random
from typing import Any

from operations.base import Operation


class Combinatorics(Operation):
    """
    Basic counting problems: permutations and combinations.
    """

    difficulty = 3

    def generate(self) -> dict[str, Any]:
        ptype = random.choice(["perm_all", "perm_k", "combo"])
        if ptype == "perm_all":
            n = random.randint(3, 8)
            answer = math.factorial(n)
            style = random.randint(1, 3)
            text = self._prose_perm_all(style, n, answer)
        elif ptype == "perm_k":
            n = random.randint(5, 10)
            k = random.randint(2, min(4, n - 1))
            answer = math.perm(n, k)
            style = random.randint(1, 2)
            text = self._prose_perm_k(style, n, k, answer)
        else:
            n = random.randint(5, 12)
            k = random.randint(2, min(5, n - 1))
            answer = math.comb(n, k)
            style = random.randint(1, 3)
            text = self._prose_combo(style, n, k, answer)

        return {
            "text": text, "answer": answer,
            "params": {"ptype": ptype, "answer": answer},
        }

    def verify(self, result: dict[str, Any]) -> bool:
        return result["params"]["answer"] == result["answer"]

    def _prose_perm_all(self, style: int, n: int, answer: int) -> str:
        fact_str = " times ".join(str(i) for i in range(n, 0, -1))
        if style == 1:
            return random.choice([
                (
                    f"How many ways can {n} distinct objects be arranged in a row? "
                    f"The number of such arrangements is {n} factorial. "
                    f"Computing: {fact_str} equals {answer}. "
                    f"There are therefore {answer} possible arrangements."
                ),
            ])
        elif style == 2:
            return random.choice([
                (
                    f"The number of ways to arrange {n} different items in a sequence "
                    f"is given by {n} factorial. "
                    f"This is {fact_str}, which evaluates to {answer}."
                ),
            ])
        else:
            return random.choice([
                (
                    f"Consider arranging {n} distinct items on a shelf. "
                    f"There are {n} choices for the first position, "
                    f"{n - 1} for the second, and so on down to 1 for the last. "
                    f"Multiplying these choices together, {fact_str}, gives {answer} "
                    f"possible arrangements."
                ),
            ])

    def _prose_perm_k(self, style: int, n: int, k: int, answer: int) -> str:
        factors_str = " times ".join(str(n - i) for i in range(k))
        if style == 1:
            return random.choice([
                (
                    f"From {n} distinct items, we select {k} and arrange them in order. "
                    f"There are {n} choices for the first position, {n - 1} for the "
                    f"second, and so forth for {k} positions in total. "
                    f"Multiplying: {factors_str} equals {answer} ordered arrangements."
                ),
            ])
        else:
            return random.choice([
                (
                    f"The number of ordered selections of {k} items from {n} is "
                    f"computed by taking the product of the top {k} integers starting "
                    f"from {n}: {factors_str}. "
                    f"This gives {answer} arrangements."
                ),
            ])

    def _prose_combo(self, style: int, n: int, k: int, answer: int) -> str:
        numer = math.perm(n, k)
        denom = math.factorial(k)
        if style == 1:
            return random.choice([
                (
                    f"In how many ways can {k} items be chosen from a group of {n} "
                    f"if the order of selection does not matter? "
                    f"We use the combination formula: {n} choose {k} equals "
                    f"{n} factorial divided by ({k} factorial times {n - k} factorial). "
                    f"The numerator product for the top {k} terms is {numer}, "
                    f"and the denominator is {k} factorial, which is {denom}. "
                    f"Dividing, {numer} divided by {denom} gives {answer}."
                ),
            ])
        elif style == 2:
            return random.choice([
                (
                    f"The number of ways to choose {k} items from {n} "
                    f"(without regard to order) is {n} choose {k}. "
                    f"Evaluating: the ordered count is {numer}, "
                    f"and we divide by {k} factorial (which is {denom}) "
                    f"to remove the effect of ordering. "
                    f"The result is {numer} divided by {denom}, giving {answer}."
                ),
            ])
        else:
            return random.choice([
                (
                    f"Selecting {k} from {n} objects, order irrelevant: "
                    f"the combination is {numer} divided by {denom}, which is {answer}. "
                    f"This accounts for the {denom} ways each selection of {k} "
                    f"could have been ordered."
                ),
            ])

