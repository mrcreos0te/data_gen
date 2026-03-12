"""
EstimationChain operation.
"""

import random
from typing import Any

import templates.phrases as P
from operations.base import Operation


class EstimationChain(Operation):
    """
    Multi-step rounding then arithmetic on the rounded values.
    """

    difficulty = 3

    def generate(self) -> dict[str, Any]:
        # Round a number, then perform an arithmetic operation on the result
        ptype = random.randint(0, 2)
        if ptype == 0:
            return self._round_then_add()
        elif ptype == 1:
            return self._round_then_multiply()
        else:
            return self._two_rounds()

    def verify(self, result: dict[str, Any]) -> bool:
        return result["params"]["expected"] == result["answer"]

    @staticmethod
    def _round_to(n: int, to: int) -> int:
        return round(n / to) * to

    def _round_then_add(self) -> dict[str, Any]:
        to_nearest = random.choice([10, 100, 1_000])
        n = random.randint(to_nearest * 2, to_nearest * 99)
        addend = random.randint(to_nearest, to_nearest * 20)
        rounded = self._round_to(n, to_nearest)
        answer = rounded + addend
        place_name = {10: "ten", 100: "hundred", 1_000: "thousand"}[to_nearest]

        style = random.randint(1, 2)
        if style == 1:
            text = (
                f"We begin by rounding {n} to the nearest {place_name}. "
                f"The nearest {place_name} to {n} is {rounded}. "
                f"We then add {addend} to the rounded value: "
                f"{rounded} plus {addend} equals {answer}."
            )
        else:
            text = (
                f"Rounding {n} to the nearest {place_name} gives {rounded}. "
                f"Adding {addend} to this estimate: {rounded} plus {addend} is {answer}."
            )
        return {
            "text": text, "answer": answer,
            "params": {"expected": answer},
        }

    def _round_then_multiply(self) -> dict[str, Any]:
        to_nearest = random.choice([10, 100])
        n = random.randint(to_nearest * 3, to_nearest * 50)
        mult = random.randint(2, 20)
        rounded = self._round_to(n, to_nearest)
        answer = rounded * mult
        place_name = {10: "ten", 100: "hundred"}[to_nearest]

        text = (
            f"To estimate {n} multiplied by {mult}, "
            f"we first round {n} to the nearest {place_name}, obtaining {rounded}. "
            f"Multiplying the rounded value by {mult}: "
            f"{rounded} times {mult} equals {answer}."
        )
        return {
            "text": text, "answer": answer,
            "params": {"expected": answer},
        }

    def _two_rounds(self) -> dict[str, Any]:
        n1 = random.randint(500, 9_500)
        n2 = random.randint(500, 9_500)
        r1 = self._round_to(n1, 100)
        r2 = self._round_to(n2, 100)
        answer = r1 + r2
        break_ = "\n" if P.should_use_paragraph_break() else " "

        text = (
            f"We wish to estimate the sum {n1} plus {n2} by rounding each "
            f"number to the nearest hundred before adding."
            f"{break_}"
            f"{n1} rounded to the nearest hundred is {r1}. "
            f"{n2} rounded to the nearest hundred is {r2}. "
            f"Adding the rounded values, {r1} plus {r2} gives an estimate of {answer}."
        )
        return {
            "text": text, "answer": answer,
            "params": {"expected": answer},
        }

