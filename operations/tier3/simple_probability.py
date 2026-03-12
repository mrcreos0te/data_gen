"""
SimpleProbability operation.
"""

import random
from fractions import Fraction
from typing import Any

import templates.phrases as P
from operations.base import Operation


class SimpleProbability(Operation):
    """
    Simple probability from equally-likely outcomes.
    """

    difficulty = 3

    def generate(self) -> dict[str, Any]:
        scenario = random.choice(["marbles", "cards", "dice"])
        if scenario == "marbles":
            return self._marbles()
        elif scenario == "cards":
            return self._cards()
        else:
            return self._dice()

    def verify(self, result: dict[str, Any]) -> bool:
        return result["params"]["expected"] == result["answer"]

    def _marbles(self) -> dict[str, Any]:
        red = random.randint(2, 10)
        blue = random.randint(2, 10)
        green = random.choice([0, random.randint(1, 6)])
        total = red + blue + green
        target_color = random.choice(["red", "blue"])
        favorable = red if target_color == "red" else blue

        frac = Fraction(favorable, total)
        ans_frac = f"{frac.numerator}/{frac.denominator}"
        prob_decimal = round(float(frac), 4)
        prob_pct = round(float(frac) * 100, 2)
        pct_str = str(int(prob_pct)) if prob_pct == int(prob_pct) else f"{prob_pct}"

        style = random.randint(1, 3)
        break_ = "\n" if P.should_use_paragraph_break() else " "
        color_counts = f"{red} red and {blue} blue"
        if green:
            color_counts += f" and {green} green"

        if style == 1:
            text = (
                f"A bag contains {color_counts} marbles, giving {total} marbles "
                f"in total."
                f"{break_}"
                f"If one marble is drawn at random, the probability of selecting "
                f"a {target_color} marble is {favorable} divided by {total}, "
                f"which simplifies to {ans_frac}. "
                f"There is therefore a {pct_str} percent chance of drawing "
                f"a {target_color} marble."
            )
        elif style == 2:
            text = (
                f"Suppose a bag holds {color_counts} marbles. "
                f"The total number of marbles is {total}. "
                f"The probability of drawing a {target_color} marble at random "
                f"is the number of {target_color} marbles divided by the total: "
                f"{favorable} over {total}, or {ans_frac} in lowest terms."
            )
        else:
            text = (
                f"A jar contains {total} marbles: {color_counts}. "
                f"One marble is selected without looking. "
                f"The chance of picking a {target_color} marble "
                f"is {favorable}/{total}, which simplifies to {ans_frac}, "
                f"equivalent to {pct_str} percent."
            )
        return {
            "text": text, "answer": ans_frac,
            "params": {"expected": ans_frac, "scenario": "marbles"},
        }

    def _cards(self) -> dict[str, Any]:
        # Simplified: a deck of n cards where k are marked
        total = random.choice([10, 12, 15, 20, 24])
        favorable = random.randint(2, total // 2)
        frac = Fraction(favorable, total)
        ans_frac = f"{frac.numerator}/{frac.denominator}"
        pct = round(float(frac) * 100, 2)
        pct_str = str(int(pct)) if pct == int(pct) else f"{pct}"

        text = (
            f"A set of {total} cards contains {favorable} marked cards. "
            f"If a card is chosen at random, the probability that it is marked "
            f"is {favorable} divided by {total}. "
            f"This fraction simplifies to {ans_frac}, "
            f"or equivalently {pct_str} percent."
        )
        return {
            "text": text, "answer": ans_frac,
            "params": {"expected": ans_frac, "scenario": "cards"},
        }

    def _dice(self) -> dict[str, Any]:
        sides = random.choice([6, 8, 10])
        target = random.randint(1, sides // 2)
        # Probability of rolling <= target
        frac = Fraction(target, sides)
        ans_frac = f"{frac.numerator}/{frac.denominator}"
        pct = round(float(frac) * 100, 2)
        pct_str = str(int(pct)) if pct == int(pct) else f"{pct}"

        text = (
            f"A fair die with {sides} faces numbered 1 to {sides} is rolled once. "
            f"The probability of obtaining a result of {target} or lower "
            f"is {target} divided by {sides}, since {target} of the {sides} "
            f"equally-likely outcomes satisfy the condition. "
            f"This simplifies to {ans_frac}, or {pct_str} percent."
        )
        return {
            "text": text, "answer": ans_frac,
            "params": {"expected": ans_frac, "scenario": "dice"},
        }

