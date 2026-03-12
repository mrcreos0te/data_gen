"""
CompoundPercentage operation.
"""

import random
from decimal import Decimal, ROUND_HALF_UP
from typing import Any

import templates.phrases as P
from operations.base import Operation


class CompoundPercentage(Operation):
    """
    Successive percentage changes applied to an initial value.
    """

    difficulty = 3

    def generate(self) -> dict[str, Any]:
        initial = random.randint(100, 2_000)
        p1 = random.choice([5, 10, 15, 20, 25, 30, 50])
        p2 = random.choice([5, 10, 15, 20, 25, 30, 50])
        dir1 = random.choice(["increase", "decrease"])
        dir2 = random.choice(["increase", "decrease"])

        di = Decimal(str(initial))
        dp1 = Decimal(str(p1))
        dp2 = Decimal(str(p2))

        f1 = (Decimal("100") + dp1) / Decimal("100") if dir1 == "increase" else \
             (Decimal("100") - dp1) / Decimal("100")
        f2 = (Decimal("100") + dp2) / Decimal("100") if dir2 == "increase" else \
             (Decimal("100") - dp2) / Decimal("100")

        after1 = (di * f1).quantize(Decimal("0.01"), ROUND_HALF_UP)
        final = (after1 * f2).quantize(Decimal("0.01"), ROUND_HALF_UP)
        answer = float(final)
        ans_str = str(int(answer)) if answer == int(answer) else f"{answer:.2f}"
        after1_str = str(int(float(after1))) if float(after1) == int(float(after1)) \
            else f"{float(after1):.2f}"

        style = random.randint(1, 3)
        break_ = "\n" if P.should_use_paragraph_break() else " "
        text = self._prose(
            style, initial, p1, dir1, p2, dir2,
            after1_str, ans_str, break_
        )
        return {
            "text": text, "answer": ans_str,
            "params": {"initial": initial, "p1": p1, "dir1": dir1,
                       "p2": p2, "dir2": dir2, "expected": ans_str},
        }

    def verify(self, result: dict[str, Any]) -> bool:
        return result["params"]["expected"] == result["answer"]

    def _prose(
        self, style: int, initial: int, p1: int, dir1: str,
        p2: int, dir2: str, after1: str, final: str, break_: str,
    ) -> str:
        verb1 = "increased" if dir1 == "increase" else "decreased"
        verb2 = "increased" if dir2 == "increase" else "decreased"
        fac1_num = (100 + p1) if dir1 == "increase" else (100 - p1)
        fac2_num = (100 + p2) if dir2 == "increase" else (100 - p2)

        if style == 1:
            return random.choice([
                (
                    f"A value of {initial} is first {verb1} by {p1} percent, "
                    f"then {verb2} by {p2} percent."
                    f"{break_}"
                    f"After the first change, the value becomes "
                    f"{initial} times {fac1_num}/100, which is {after1}. "
                    f"Applying the second change to {after1}: "
                    f"{after1} times {fac2_num}/100 gives the final value of {final}."
                ),
            ])
        elif style == 2:
            return random.choice([
                (
                    f"Starting from {initial}, we apply two successive percentage changes. "
                    f"First, a {p1} percent {dir1} brings the value to {after1}."
                    f"{break_}"
                    f"Next, a {p2} percent {dir2} is applied to {after1}, "
                    f"scaling it by {fac2_num}/100. "
                    f"The result is {final}."
                ),
            ])
        else:
            return random.choice([
                (
                    f"Consider {initial} subject to a {p1} percent {dir1} "
                    f"followed by a {p2} percent {dir2}. "
                    f"The first operation multiplies {initial} by {fac1_num}/100, "
                    f"yielding {after1}. "
                    f"The second operation multiplies {after1} by {fac2_num}/100, "
                    f"giving a final result of {final}."
                ),
            ])

