"""
RatioProportion operation.
"""

import random
from fractions import Fraction
from typing import Any

from operations.base import Operation


class RatioProportion(Operation):
    """
    Direct proportion word problems, e.g.
    'if 5 apples cost 3 dollars, how much do 12 cost?'
    """

    difficulty = 2

    # (plural, unit, singular)
    _ITEMS = [
        ("apples", "dollars", "apple"),
        ("litres of fuel", "dollars", "litre of fuel"),
        ("notebooks", "dollars", "notebook"),
        ("metres of rope", "dollars", "metre of rope"),
        ("kilograms of flour", "dollars", "kilogram of flour"),
        ("tiles", "dollars", "tile"),
        ("pencils", "cents", "pencil"),
        ("stamps", "cents", "stamp"),
    ]

    def generate(self) -> dict[str, Any]:
        item, unit, item_sg = random.choice(self._ITEMS)
        qty1 = random.randint(2, 15)
        # price1: use a fraction so the unit rate is exact
        unit_rate_num = random.randint(1, 10)
        unit_rate_den = random.randint(1, 4)
        price1_frac = Fraction(qty1 * unit_rate_num, unit_rate_den)
        qty2 = random.randint(qty1 + 1, qty1 * 5)
        price2_frac = Fraction(qty2 * unit_rate_num, unit_rate_den)

        # Format prices
        def _fmt(f: Fraction) -> str:
            if f.denominator == 1:
                return str(f.numerator)
            v = float(f)
            if v == round(v, 2):
                return f"{v:.2f}"
            return f"{f.numerator}/{f.denominator}"

        p1_str = _fmt(price1_frac)
        p2_str = _fmt(price2_frac)
        rate_str = _fmt(Fraction(unit_rate_num, unit_rate_den))

        style = random.randint(1, 5)
        text = self._prose(style, item, unit, item_sg, qty1, p1_str, qty2, p2_str, rate_str)
        return {
            "text": text,
            "answer": p2_str,
            "params": {
                "qty1": qty1, "price1": p1_str, "qty2": qty2,
                "price2": p2_str, "item": item, "unit": unit,
                "ur_num": unit_rate_num, "ur_den": unit_rate_den,
            },
        }

    def verify(self, result: dict[str, Any]) -> bool:
        p = result["params"]
        expected = Fraction(p["qty2"] * p["ur_num"], p["ur_den"])

        def _fmt(f: Fraction) -> str:
            if f.denominator == 1:
                return str(f.numerator)
            v = float(f)
            if v == round(v, 2):
                return f"{v:.2f}"
            return f"{f.numerator}/{f.denominator}"

        return _fmt(expected) == result["answer"]

    @staticmethod
    def _unit_form(rate: str, unit: str) -> str:
        """Return singular unit form when rate equals 1, otherwise plural."""
        _sg = {"dollars": "dollar", "cents": "cent"}
        try:
            if float(rate) == 1.0:
                return _sg.get(unit, unit)
        except ValueError:
            pass
        return unit

    def _prose(
        self, style: int, item: str, unit: str, item_sg: str,
        qty1: int, p1: str, qty2: int, p2: str, rate: str,
    ) -> str:
        unit_r = self._unit_form(rate, unit)
        rate_unit = f"{unit_r} per {item_sg}"

        # --- Phase 1: Narrative Context (The "Setting") ---
        contexts = [
            f"A wholesale supplier lists that {qty1} {item} cost {p1} {unit}.",
            f"During a recent inventory check, it was noted that {qty1} {item} are priced at {p1} {unit}.",
            f"At the current market rate, {qty1} {item} trade for {p1} {unit}.",
            f"According to the latest price catalog, a batch of {qty1} {item} is valued at {p1} {unit}.",
            f"After reviewing the invoices, we see that {qty1} {item} total {p1} {unit}.",
            f"In a local store, {qty1} {item} are being sold for {p1} {unit}."
        ]
        
        # --- Phase 2: The Objective (The "Question") ---
        objectives = [
            f"We need to determine the cost for a larger order of {qty2} {item}.",
            f"The goal is to calculate the expected expense for {qty2} {item}.",
            f"A client has requested a price quote for {qty2} {item}.",
            f"We must project the total cost if the quantity increases to {qty2} {item}.",
            f"The task is to find the fair value for {qty2} {item} based on this rate."
        ]

        intro = random.choice(contexts)
        goal = random.choice(objectives)

        # --- Phase 3: The Logical Style (The "Math") ---
        if style == 1:
            # Unit Rate Method
            explanation = random.choice([
                f"We find the unit cost by dividing: {p1} divided by {qty1} equals {rate} {rate_unit}. "
                f"Scaling up to {qty2} {item}, we multiply {rate} by {qty2} to get {p2} {unit}.",
                
                f"First, we calculate the price of a single {item_sg}, which is {rate} {rate_unit}. "
                f"Multiplying this unit rate by {qty2} yields a total of {p2} {unit}."
            ])
            return f"{intro} {goal} {explanation}"

        elif style == 2:
            # Proportional Relationship
            explanation = random.choice([
                f"The relationship is proportional. The unit rate is {p1}/{qty1}, "
                f"which is {rate} {rate_unit}. For {qty2} {item}, the total is {qty2} times {rate}, "
                f"giving {p2} {unit}.",
                
                f"Since the cost scales linearly, we identify the unit price as {rate} {rate_unit}. "
                f"Therefore, {qty2} {item} will cost exactly {p2} {unit}."
            ])
            return f"{intro} {goal} {explanation}"

        elif style == 3:
            # Multiplier/Factor Method
            explanation = random.choice([
                f"The cost is found by proportion. The multiplier is {qty2} divided by {qty1}. "
                f"Applying this factor to the original {p1} yields {p2} {unit}.",
                
                f"Using the scaling factor of {qty2}/{qty1}, we adjust the price. "
                f"This calculation results in a final amount of {p2} {unit}."
            ])
            return f"{intro} {goal} {explanation}"

        elif style == 4:
            # Ratio Statement
            explanation = random.choice([
                f"The ratio of {qty1} {item} to {p1} {unit} holds. For {qty2} {item}: "
                f"({qty2} / {qty1}) * {p1} equals {p2} {unit}.",
                
                f"Maintaining the same ratio, we solve for {qty2} {item} by multiplying {p1} "
                f"by the ratio of the quantities, resulting in {p2} {unit}."
            ])
            return f"{intro} {goal} {explanation}"

        else:
            # Result-First / Verification
            return random.choice([
                f"{qty2} {item} cost {p2} {unit}. {intro} By scaling {p1} {unit} "
                f"by the factor of {qty2}/{qty1}, we confirm the total is {p2} {unit}.",
                
                f"The total for {qty2} {item} is {p2} {unit}. This follows from the rate "
                f"of {rate} {rate_unit} established when {qty1} {item} cost {p1} {unit}."
            ])

