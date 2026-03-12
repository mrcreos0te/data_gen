"""
AlgebraicReasoning operation.
"""

import random
from typing import Any

from operations.base import Operation


class AlgebraicReasoning(Operation):
    """
    Simple linear equations solved by working backwards.

    Problem families:
        0 — ax + b = c  →  x = (c - b) / a
        1 — a(x + b) = c  →  x = c/a - b
        2 — x/a + b = c  →  x = (c - b) * a
    """

    difficulty = 3

    def generate(self) -> dict[str, Any]:
        ptype = random.randint(0, 2)
        if ptype == 0:
            a = random.randint(2, 9)
            x = random.randint(2, 50)
            b = random.randint(1, 30)
            c = a * x + b
            answer = x
            style = random.randint(1, 3)
            text = self._prose_0(style, a, b, c, x)
        elif ptype == 1:
            a = random.randint(2, 8)
            x = random.randint(2, 40)
            b = random.randint(1, 20)
            c = a * (x + b)
            answer = x
            style = random.randint(1, 3)
            text = self._prose_1(style, a, b, c, x)
        else:
            a = random.randint(2, 8)
            x = random.randint(4, 80)
            b = random.randint(1, 20)
            c = x // a + b
            x = (c - b) * a   # recompute to ensure exact integer
            c = x // a + b
            answer = x
            style = random.randint(1, 3)
            text = self._prose_2(style, a, b, c, x)

        return {
            "text": text, "answer": answer,
            "params": {"ptype": ptype, "answer": answer},
        }

    def verify(self, result: dict[str, Any]) -> bool:
        return result["params"]["answer"] == result["answer"]

    def _prose_0(self, style: int, a: int, b: int, c: int, x: int) -> str:
        inter = c - b
        if style == 1:
            return random.choice([
                (
                    f"A number is multiplied by {a} and then {b} is added, "
                    f"giving a result of {c}. "
                    f"To find the original number, we first subtract {b} from {c}, "
                    f"obtaining {inter}. "
                    f"Dividing {inter} by {a} gives {x}. "
                    f"The unknown number is therefore {x}."
                ),
            ])
        elif style == 2:
            return random.choice([
                (
                    f"Suppose an unknown number, when multiplied by {a} and "
                    f"increased by {b}, equals {c}. "
                    f"Working backwards: subtracting {b} from {c} yields {inter}. "
                    f"Then {inter} divided by {a} is {x}. "
                    f"The number is {x}."
                ),
            ])
        else:
            return random.choice([
                (
                    f"We seek a number such that {a} times the number, "
                    f"plus {b}, equals {c}. "
                    f"Subtracting {b} from both sides gives {a} times the number "
                    f"equals {inter}. "
                    f"Dividing by {a}, the number is {x}."
                ),
            ])

    def _prose_1(self, style: int, a: int, b: int, c: int, x: int) -> str:
        c_over_a = c // a
        if style == 1:
            return random.choice([
                (
                    f"A number is increased by {b} and the result is then "
                    f"multiplied by {a}, giving {c}. "
                    f"To reverse this, we divide {c} by {a} to get {c_over_a}. "
                    f"Subtracting {b} from {c_over_a} gives {x}. "
                    f"The original number is {x}."
                ),
            ])
        elif style == 2:
            return random.choice([
                (
                    f"Suppose adding {b} to a number and then multiplying by {a} "
                    f"produces {c}. "
                    f"Dividing {c} by {a} gives {c_over_a}. "
                    f"The number is therefore {c_over_a} minus {b}, which is {x}."
                ),
            ])
        else:
            return random.choice([
                (
                    f"An unknown value, after being raised by {b} and scaled by {a}, "
                    f"equals {c}. "
                    f"We undo the scaling first: {c} divided by {a} is {c_over_a}. "
                    f"We then undo the addition: {c_over_a} minus {b} equals {x}. "
                    f"The original value is {x}."
                ),
            ])

    def _prose_2(self, style: int, a: int, b: int, c: int, x: int) -> str:
        inter = c - b
        if style == 1:
            return random.choice([
                (
                    f"A number is divided by {a} and then {b} is added, "
                    f"producing {c}. "
                    f"Subtracting {b} from {c} gives {inter}. "
                    f"Multiplying {inter} by {a} recovers the original number, "
                    f"which is {x}."
                ),
            ])
        elif style == 2:
            return random.choice([
                (
                    f"When a number is divided by {a} and {b} is added to the quotient, "
                    f"the result is {c}. "
                    f"Working in reverse: {c} minus {b} is {inter}. "
                    f"Then {inter} times {a} equals {x}, "
                    f"which is the original number."
                ),
            ])
        else:
            return random.choice([
                (
                    f"Suppose dividing an unknown by {a} and adding {b} gives {c}. "
                    f"To find the unknown: subtract {b} from {c} to get {inter}, "
                    f"then multiply by {a} to obtain {x}."
                ),
            ])

