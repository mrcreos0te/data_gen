"""
MultiStepWordProblem operation.
"""

import math
import random
from typing import Any

import templates.phrases as P
from operations.base import Operation


class MultiStepWordProblem(Operation):
    """
    Prose word problems with at least three arithmetic steps.

    Five scenario families: shopping, travel, production, collection, savings.
    """

    difficulty = 3

    def generate(self) -> dict[str, Any]:
        scenario = random.randint(0, 4)
        if scenario == 0:
            return self._shopping()
        elif scenario == 1:
            return self._travel()
        elif scenario == 2:
            return self._production()
        elif scenario == 3:
            return self._collection()
        else:
            return self._savings()

    def verify(self, result: dict[str, Any]) -> bool:
        # Each scenario stores expected_answer in params
        return result["params"]["expected"] == result["answer"]

    # ── Shopping ──────────────────────────────────────────────────────────────
    def _shopping(self) -> dict[str, Any]:
        price_a = random.randint(1, 20)
        qty_a = random.randint(2, 12)
        price_b = random.randint(1, 15)
        qty_b = random.randint(2, 12)
        paid = (price_a * qty_a + price_b * qty_b) + random.randint(1, 20)
        total = price_a * qty_a + price_b * qty_b
        change = paid - total
        items = random.choice([
            ("apples", "oranges"), ("pens", "notebooks"),
            ("sandwiches", "drinks"), ("stamps", "envelopes")
        ])
        style = random.randint(1, 3)
        break_ = "\n" if P.should_use_paragraph_break() else " "
        if style == 1:
            text = (
                f"A customer buys {qty_a} {items[0]} at {price_a} dollars each "
                f"and {qty_b} {items[1]} at {price_b} dollars each. "
                f"The cost of the {items[0]} is {qty_a} times {price_a}, "
                f"which is {price_a * qty_a} dollars."
                f"{break_}"
                f"The cost of the {items[1]} is {qty_b} times {price_b}, "
                f"equalling {price_b * qty_b} dollars. "
                f"The total comes to {price_a * qty_a} plus {price_b * qty_b}, "
                f"which is {total} dollars. "
                f"The customer pays with {paid} dollars, "
                f"so the change is {paid} minus {total}, giving {change} dollars."
            )
        elif style == 2:
            text = (
                f"Consider a purchase of {qty_a} {items[0]} costing {price_a} dollars "
                f"apiece and {qty_b} {items[1]} at {price_b} dollars each. "
                f"The subtotal for {items[0]} is {qty_a} times {price_a} equals "
                f"{price_a * qty_a} dollars; the subtotal for {items[1]} is "
                f"{qty_b} times {price_b} equals {price_b * qty_b} dollars."
                f"{break_}"
                f"Adding the two subtotals, {price_a * qty_a} plus "
                f"{price_b * qty_b} equals {total} dollars. "
                f"With payment of {paid} dollars, the change returned is "
                f"{paid} minus {total} equals {change} dollars."
            )
        else:
            text = (
                f"Suppose {qty_a} {items[0]} are priced at {price_a} dollars each "
                f"and {qty_b} {items[1]} at {price_b} dollars each. "
                f"Multiplying quantities by prices: "
                f"{qty_a} times {price_a} is {price_a * qty_a}, "
                f"and {qty_b} times {price_b} is {price_b * qty_b}. "
                f"The grand total is therefore {price_a * qty_a} plus "
                f"{price_b * qty_b}, which is {total} dollars. "
                f"If the buyer tenders {paid} dollars, "
                f"the change due is {change} dollars."
            )
        return {
            "text": text, "answer": change,
            "params": {"expected": change, "scenario": "shopping"}
        }

    # ── Travel ────────────────────────────────────────────────────────────────
    def _travel(self) -> dict[str, Any]:
        hours = random.randint(1, 6)
        minutes = random.choice([0, 15, 30, 45])
        total_min = hours * 60 + minutes
        if minutes == 0:
            speed = random.randint(40, 120)
            distance = speed * hours
            time_str = f"{hours} hour{'s' if hours > 1 else ''}"
            dist_calc = f"{speed} times {hours}"
        else:
            # speed * total_min must be divisible by 60 for an exact integer distance.
            # Required: speed % (60 // gcd(total_min, 60)) == 0
            g = math.gcd(total_min, 60)
            req_div = 60 // g
            valid_speeds = [s for s in range(40, 121) if s % req_div == 0]
            speed = random.choice(valid_speeds)
            tfn, tfd = total_min // g, 60 // g   # simplified fraction of an hour
            distance = speed * total_min // 60   # exact integer guaranteed
            time_str = f"{hours} hours and {minutes} minutes"
            dist_calc = (
                f"{speed} times {tfn}/{tfd} (since {total_min} minutes is "
                f"{tfn}/{tfd} of an hour)"
            )

        style = random.randint(1, 2)
        break_ = "\n" if P.should_use_paragraph_break() else " "
        if style == 1:
            text = (
                f"A vehicle travels at a constant speed of {speed} kilometres "
                f"per hour for {time_str}. "
                f"The distance covered is speed multiplied by time: "
                f"{dist_calc}."
                f"{break_}"
                f"The total distance travelled is therefore {distance} kilometres."
            )
        else:
            text = (
                f"Suppose a car maintains a steady speed of {speed} kilometres "
                f"per hour throughout a journey lasting {time_str}. "
                f"Using the formula distance equals speed times time, "
                f"we compute {dist_calc} to obtain a distance of "
                f"{distance} kilometres."
            )
        return {
            "text": text, "answer": distance,
            "params": {"expected": distance, "scenario": "travel"}
        }

    # ── Production ────────────────────────────────────────────────────────────
    def _production(self) -> dict[str, Any]:
        defect_pct = random.choice([5, 10, 20])
        # produced * defect_pct must be divisible by 100 for an exact integer count.
        # Minimum unit: 100 / gcd(defect_pct, 100)  →  20 for 5%, 10 for 10%, 5 for 20%
        min_unit = 100 // math.gcd(defect_pct, 100)
        valid_rates = list(range(min_unit, 81, min_unit))
        rate = random.choice(valid_rates)
        hours_work = random.randint(3, 10)
        produced = rate * hours_work
        defects = produced * defect_pct // 100  # exact integer, guaranteed by constraint
        good = produced - defects
        style = random.randint(1, 2)
        break_ = "\n" if P.should_use_paragraph_break() else " "
        if style == 1:
            text = (
                f"A factory produces {rate} units per hour. "
                f"Over {hours_work} hours of operation, "
                f"the total output is {rate} times {hours_work}, "
                f"which equals {produced} units."
                f"{break_}"
                f"Quality control finds that {defect_pct} percent of units are "
                f"defective. The number of defective units is "
                f"{defect_pct} percent of {produced}, "
                f"which is {defects} units. "
                f"The number of acceptable units is therefore "
                f"{produced} minus {defects}, giving {good} units."
            )
        else:
            text = (
                f"Operating at {rate} units per hour, a production line runs "
                f"for {hours_work} hours and manufactures {produced} units in total. "
                f"Of these, {defect_pct} percent fail inspection, "
                f"accounting for {defects} defective units. "
                f"The remaining {good} units pass quality control."
            )
        return {
            "text": text, "answer": good,
            "params": {"expected": good, "scenario": "production"}
        }

    # ── Collection ────────────────────────────────────────────────────────────
    def _collection(self) -> dict[str, Any]:
        n_start = random.randint(10, 80)
        n_add = random.randint(5, 40)
        n_give = random.randint(2, n_start // 2)
        after_add = n_start + n_add
        final = after_add - n_give
        obj = random.choice(["books", "coins", "marbles", "stamps", "cards"])
        style = random.randint(1, 2)
        break_ = "\n" if P.should_use_paragraph_break() else " "
        if style == 1:
            text = (
                f"A person starts with a collection of {n_start} {obj}. "
                f"They acquire {n_add} more, bringing the total to "
                f"{n_start} plus {n_add}, which is {after_add}."
                f"{break_}"
                f"Later, they give away {n_give} {obj}. "
                f"The collection now contains "
                f"{after_add} minus {n_give} equals {final} {obj}."
            )
        else:
            text = (
                f"Starting with {n_start} {obj} and adding {n_add} more "
                f"gives a total of {after_add}. "
                f"After {n_give} {obj} are given away, "
                f"the final count is {after_add} minus {n_give}, "
                f"which is {final} {obj}."
            )
        return {
            "text": text, "answer": final,
            "params": {"expected": final, "scenario": "collection"}
        }

    # ── Savings ───────────────────────────────────────────────────────────────
    def _savings(self) -> dict[str, Any]:
        weekly = random.randint(10, 100)
        weeks = random.randint(4, 20)
        spend = random.randint(5, weekly * weeks // 3)
        total_saved = weekly * weeks
        remaining = total_saved - spend
        style = random.randint(1, 2)
        break_ = "\n" if P.should_use_paragraph_break() else " "
        if style == 1:
            text = (
                f"A person saves {weekly} dollars every week for {weeks} weeks. "
                f"The total accumulated is {weekly} times {weeks}, "
                f"which equals {total_saved} dollars."
                f"{break_}"
                f"They then spend {spend} dollars on a purchase. "
                f"The remaining savings are {total_saved} minus {spend}, "
                f"giving {remaining} dollars."
            )
        else:
            text = (
                f"Saving {weekly} dollars per week for {weeks} weeks yields "
                f"{total_saved} dollars in total. "
                f"After spending {spend} dollars, "
                f"{total_saved} minus {spend} equals {remaining} dollars remain."
            )
        return {
            "text": text, "answer": remaining,
            "params": {"expected": remaining, "scenario": "savings"}
        }

