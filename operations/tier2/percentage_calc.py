"""
PercentageCalc operation.
"""

import random
from decimal import Decimal, ROUND_HALF_UP
from typing import Any

from operations.base import Operation


class PercentageCalc(Operation):
    """
    Percentage calculations using Decimal arithmetic for accuracy.

    Problem types:
        0 — 'what is P% of N?'
        1 — 'N increased by P%'
        2 — 'N decreased by P%'
    """

    difficulty = 2

    def generate(self) -> dict[str, Any]:
        ptype = random.randint(0, 2)
        n = random.randint(20, 2_000)
        p = random.choice([5, 10, 15, 20, 25, 30, 40, 50, 60, 75, 80])

        dn = Decimal(str(n))
        dp = Decimal(str(p))

        if ptype == 0:
            raw = (dn * dp / Decimal("100")).quantize(Decimal("0.01"), ROUND_HALF_UP)
            answer = float(raw)
        elif ptype == 1:
            raw = (dn * (Decimal("100") + dp) / Decimal("100")).quantize(
                Decimal("0.01"), ROUND_HALF_UP
            )
            answer = float(raw)
        else:
            raw = (dn * (Decimal("100") - dp) / Decimal("100")).quantize(
                Decimal("0.01"), ROUND_HALF_UP
            )
            answer = float(raw)

        # Format answer: drop .00 if whole number
        ans_str = str(int(answer)) if answer == int(answer) else f"{answer:.2f}"

        style = random.randint(1, 5)
        text = self._prose(style, ptype, n, p, ans_str)
        return {
            "text": text,
            "answer": answer,
            "params": {"n": n, "p": p, "ptype": ptype},
        }

    def verify(self, result: dict[str, Any]) -> bool:
        p = result["params"]
        n, pct, ptype = p["n"], p["p"], p["ptype"]
        dn, dp = Decimal(str(n)), Decimal(str(pct))
        if ptype == 0:
            expected = float(
                (dn * dp / Decimal("100")).quantize(Decimal("0.01"), ROUND_HALF_UP)
            )
        elif ptype == 1:
            expected = float(
                (dn * (Decimal("100") + dp) / Decimal("100")).quantize(
                    Decimal("0.01"), ROUND_HALF_UP
                )
            )
        else:
            expected = float(
                (dn * (Decimal("100") - dp) / Decimal("100")).quantize(
                    Decimal("0.01"), ROUND_HALF_UP
                )
            )
        return abs(expected - result["answer"]) < 1e-6

    def _prose(
        self, style: int, ptype: int, n: int, p: int, ans_str: str
    ) -> str:
        frac_str = f"{p}/100"

        if ptype == 0:
            if style == 1:
                return random.choice([
                    (
                        f"To find {p} percent of {n}, we multiply {n} by {frac_str}. "
                        f"The calculation {n} times {frac_str} gives {ans_str}."
                    ),
                ])
            elif style == 2:
                return random.choice([
                    (
                        f"What is {p} percent of {n}? "
                        f"We convert the percentage to a decimal fraction: "
                        f"{p} percent is {frac_str}. "
                        f"Multiplying {n} by {frac_str} yields {ans_str}."
                    ),
                ])
            elif style == 3:
                return random.choice([
                    (
                        f"Finding {p} percent of {n}: the fraction {frac_str} of {n} "
                        f"is computed as {n} multiplied by {frac_str}, "
                        f"which equals {ans_str}."
                    ),
                ])
            elif style == 4:
                return random.choice([
                    (
                        f"{p} percent of {n} is determined by taking {n} and "
                        f"multiplying it by {frac_str}. The result is {ans_str}."
                    ),
                ])
            else:
                return random.choice([
                    (
                        f"{ans_str} is {p} percent of {n}. "
                        f"This follows from multiplying {n} by {frac_str}, "
                        f"since {p} percent is equivalent to the fraction {frac_str}."
                    ),
                ])
        elif ptype == 1:
            if style == 1:
                return random.choice([
                    (
                        f"To increase {n} by {p} percent, we compute {n} multiplied by "
                        f"(100 plus {p}) divided by 100, "
                        f"that is, {n} times {100+p}/100. "
                        f"This gives {ans_str}."
                    ),
                ])
            elif style == 2:
                return random.choice([
                    (
                        f"A value of {n} is increased by {p} percent. "
                        f"The increase itself is {p} percent of {n}, which is "
                        f"{n} times {frac_str}. "
                        f"Adding this increase to the original value of {n} "
                        f"gives a result of {ans_str}."
                    ),
                ])
            elif style == 3:
                return random.choice([
                    (
                        f"Increasing {n} by {p} percent: "
                        f"we scale {n} by a factor of {100+p}/100, "
                        f"arriving at {ans_str}."
                    ),
                ])
            elif style == 4:
                return random.choice([
                    (
                        f"We start with {n} and apply a {p} percent increase. "
                        f"The multiplying factor is 1 plus {p}/100, which equals "
                        f"{100+p}/100. Applying this factor to {n} gives {ans_str}."
                    ),
                ])
            else:
                return random.choice([
                    (
                        f"Applying a {p} percent increase to {n} is equivalent to "
                        f"scaling by a factor of {100+p}/100. "
                        f"Computing {n} times {100+p}/100 gives {ans_str}."
                    ),
                ])
        else:  # ptype == 2
            if style == 1:
                return random.choice([
                    (
                        f"Reducing {n} by {p} percent: "
                        f"we multiply {n} by (100 minus {p}) divided by 100, "
                        f"that is {n} times {100-p}/100. "
                        f"The result is {ans_str}."
                    ),
                ])
            elif style == 2:
                return random.choice([
                    (
                        f"A value of {n} is decreased by {p} percent. "
                        f"The decrease is {p} percent of {n}, computed as "
                        f"{n} times {frac_str}. "
                        f"Subtracting this from {n} gives {ans_str}."
                    ),
                ])
            elif style == 3:
                return random.choice([
                    (
                        f"To find {n} after a {p} percent reduction, "
                        f"we apply a scaling factor of {100-p}/100. "
                        f"The product {n} times {100-p}/100 equals {ans_str}."
                    ),
                ])
            elif style == 4:
                return random.choice([
                    (
                        f"Starting from {n} and removing {p} percent: "
                        f"the scale factor is {100-p}/100. "
                        f"Multiplying {n} by {100-p}/100 produces {ans_str}."
                    ),
                ])
            else:
                return random.choice([
                    (
                        f"A {p} percent reduction retains {100-p} percent of the original. "
                        f"{100-p} percent of {n} is {n} times {100-p}/100, "
                        f"which equals {ans_str}."
                    ),
                ])

