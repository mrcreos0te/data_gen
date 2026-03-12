"""
SimpleComparison operation.
"""

import random
from typing import Any

from operations.base import Operation


class SimpleComparison(Operation):
    """Generates number comparison problems.

    Every style includes at least one intermediate reasoning step.
    When the two numbers have different digit counts, style 6
    (digit-count reasoning) is forced at least 60% of the time.
    Numbers are biased toward same-digit-count pairs to produce
    more interesting comparisons.
    """

    difficulty = 1

    def generate(self) -> dict[str, Any]:
        # 70% of the time, force same digit count for more interesting comparisons
        if random.random() < 0.70:
            digit_count = random.choice([2, 3, 4, 5])
            lo = 10 ** (digit_count - 1)
            hi = 10 ** digit_count - 1
            a = random.randint(lo, hi)
            b = random.randint(lo, hi)
            while a == b:
                b = random.randint(lo, hi)
        else:
            a = random.randint(10, 99_999)
            b = random.randint(10, 99_999)
            while a == b:
                b = random.randint(10, 99_999)

        larger = max(a, b)
        smaller = min(a, b)
        diff = larger - smaller
        answer = larger

        digits_a = len(str(a))
        digits_b = len(str(b))
        same_digits = digits_a == digits_b

        # When digit counts differ, force digit-count reasoning (style 6) 60% of the time
        if not same_digits and random.random() < 0.60:
            style = 6
        else:
            style = random.randint(1, 10)

        text = self._prose(style, a, b, larger, smaller, diff)
        return {
            "text": text,
            "answer": answer,
            "params": {"a": a, "b": b, "larger": larger},
        }

    def verify(self, result: dict[str, Any]) -> bool:
        p = result["params"]
        return max(p["a"], p["b"]) == result["answer"]

    def _prose(
        self, style: int, a: int, b: int, larger: int, smaller: int, diff: int
    ) -> str:

        digits_a = len(str(a))
        digits_b = len(str(b))
        same_digits = digits_a == digits_b

        # Ratio descriptor
        if smaller > 0:
            ratio = larger / smaller
            if ratio >= 2.0:
                ratio_note = "more than double"
            elif ratio >= 1.5:
                ratio_note = "roughly one and a half times"
            else:
                ratio_note = "somewhat larger than"
        else:
            ratio_note = "larger than"

        # --- Style 1: Direct comparison with difference as evidence ---
        if style == 1:
            return random.choice([
                (
                    f"Comparing {a} and {b}: {larger} is greater than "
                    f"{smaller}, since their difference is {diff}. "
                    f"The larger number is {larger}."
                ),
                (
                    f"Between {a} and {b}, we compute the difference: "
                    f"{larger} minus {smaller} equals {diff}. Since the "
                    f"result is positive, {larger} is the greater value."
                ),
                (
                    f"Placing {a} and {b} side by side, we subtract the "
                    f"smaller from the larger: {larger} minus {smaller} "
                    f"gives {diff}. The larger number is {larger}."
                ),
                (
                    f"Of the pair {a} and {b}, subtracting gives a gap "
                    f"of {diff}. The number on top is {larger}."
                ),
            ])

        # --- Style 2: Interrogative with explicit subtraction ---
        elif style == 2:
            return random.choice([
                (
                    f"Which is greater, {a} or {b}? Computing the "
                    f"difference, {larger} minus {smaller} equals {diff}. "
                    f"Since {diff} is positive, {larger} is the greater "
                    f"number."
                ),
                (
                    f"Is {a} or {b} larger? We subtract: {larger} minus "
                    f"{smaller} gives {diff}. The larger value is {larger}."
                ),
                (
                    f"Which of {a} and {b} is bigger? The difference "
                    f"{larger} minus {smaller} is {diff}, confirming "
                    f"that {larger} exceeds {smaller}."
                ),
                (
                    f"Between {a} and {b}, which number is greater? "
                    f"Subtracting, {larger} minus {smaller} equals {diff}. "
                    f"The answer is {larger}."
                ),
            ])

        # --- Style 3: Gap / margin with both values shown ---
        elif style == 3:
            return random.choice([
                (
                    f"The gap between {a} and {b} is found by subtracting: "
                    f"{larger} minus {smaller} equals {diff}. Since {larger} "
                    f"is the one being reduced, it is the greater value."
                ),
                (
                    f"{larger} and {smaller} are separated by {diff}, "
                    f"computed as {larger} minus {smaller}. The number "
                    f"further from zero is {larger}."
                ),
                (
                    f"The distance between {a} and {b} on the number "
                    f"line is {larger} minus {smaller}, which equals {diff}. "
                    f"{larger} sits to the right, making it the larger."
                ),
                (
                    f"Subtracting {smaller} from {larger} yields {diff}. "
                    f"This margin confirms that {larger} is the greater "
                    f"of {a} and {b}."
                ),
            ])

        # --- Style 4: Procedural, method named ---
        elif style == 4:
            return random.choice([
                (
                    f"To identify the greater of {a} and {b}, we subtract "
                    f"the smaller from the larger. {larger} minus {smaller} "
                    f"gives {diff}, a positive number, so {larger} is "
                    f"the answer."
                ),
                (
                    f"The task is to determine which of {a} and {b} is "
                    f"larger. We compute {larger} minus {smaller} and "
                    f"obtain {diff}. Since the difference is positive, "
                    f"{larger} is the greater."
                ),
                (
                    f"We compare {a} and {b} by subtraction. "
                    f"{larger} minus {smaller} equals {diff}, which is "
                    f"positive, confirming {larger} as the larger value."
                ),
            ])

        # --- Style 5: Result-first, then justification ---
        elif style == 5:
            return random.choice([
                (
                    f"The larger of {a} and {b} is {larger}. We can "
                    f"verify: {larger} minus {smaller} equals {diff}, "
                    f"a positive difference."
                ),
                (
                    f"{larger} is the greater of {a} and {b}. "
                    f"Confirmation: subtracting {smaller} from {larger} "
                    f"gives {diff}, which is positive."
                ),
                (
                    f"Between {a} and {b}, the answer is {larger}. "
                    f"This is because {larger} minus {smaller} is {diff}, "
                    f"meaning {larger} exceeds {smaller} by that amount."
                ),
            ])

        # --- Style 6: Digit-count reasoning ---
        elif style == 6:
            if not same_digits:
                return random.choice([
                    (
                        f"Comparing {a} and {b}: {larger} has "
                        f"{len(str(larger))} digits while {smaller} has "
                        f"{len(str(smaller))}. A number with more digits "
                        f"is always larger when both are positive, so "
                        f"{larger} is the greater value."
                    ),
                    (
                        f"We can settle {a} versus {b} by counting digits. "
                        f"{larger} is a {len(str(larger))}-digit number and "
                        f"{smaller} is a {len(str(smaller))}-digit number. "
                        f"The {len(str(larger))}-digit number, {larger}, "
                        f"is necessarily larger."
                    ),
                    (
                        f"Since {larger} has {len(str(larger))} digits and "
                        f"{smaller} has only {len(str(smaller))}, the "
                        f"comparison is immediate: {larger} is the greater "
                        f"of {a} and {b}. The difference between them "
                        f"is {diff}."
                    ),
                    (
                        f"No detailed calculation is needed: {larger} "
                        f"contains {len(str(larger))} digits, while "
                        f"{smaller} contains only {len(str(smaller))}. "
                        f"A {len(str(larger))}-digit positive integer "
                        f"always exceeds a {len(str(smaller))}-digit one. "
                        f"The larger number is {larger}."
                    ),
                ])
            else:
                lead_larger = str(larger)[0]
                lead_smaller = str(smaller)[0]
                if lead_larger != lead_smaller:
                    return random.choice([
                        (
                            f"Both {a} and {b} are {digits_a}-digit numbers, "
                            f"so we compare their leading digits. {larger} "
                            f"begins with {lead_larger}, while {smaller} "
                            f"begins with {lead_smaller}. Since "
                            f"{lead_larger} exceeds {lead_smaller}, "
                            f"{larger} is the larger number."
                        ),
                        (
                            f"{a} and {b} each have {digits_a} digits. "
                            f"Looking at the leftmost digit: {larger} starts "
                            f"with {lead_larger} and {smaller} starts with "
                            f"{lead_smaller}. The higher leading digit "
                            f"belongs to {larger}, which is therefore "
                            f"greater by {diff}."
                        ),
                        (
                            f"With both numbers having {digits_a} digits, "
                            f"we look at the most significant digit. "
                            f"{larger} leads with {lead_larger} versus "
                            f"{lead_smaller} for {smaller}. The comparison "
                            f"is decided: {larger} is greater."
                        ),
                    ])
                else:
                    # Same leading digit — compare second digit or fall
                    # through to difference
                    if len(str(larger)) >= 2:
                        d2_larger = str(larger)[1]
                        d2_smaller = str(smaller)[1]
                        if d2_larger != d2_smaller:
                            return random.choice([
                                (
                                    f"{a} and {b} are both {digits_a}-digit "
                                    f"numbers beginning with {lead_larger}. "
                                    f"Moving to the second digit, {larger} "
                                    f"has {d2_larger} while {smaller} has "
                                    f"{d2_smaller}. Since {d2_larger} exceeds "
                                    f"{d2_smaller}, {larger} is the greater, "
                                    f"by a margin of {diff}."
                                ),
                                (
                                    f"Both {a} and {b} start with "
                                    f"{lead_larger}, so the first digit "
                                    f"does not decide. The second digit of "
                                    f"{larger} is {d2_larger}, compared to "
                                    f"{d2_smaller} for {smaller}. "
                                    f"{larger} is therefore larger."
                                ),
                            ])
                    return (
                        f"{a} and {b} are both {digits_a}-digit numbers "
                        f"beginning with {lead_larger}. Comparing further "
                        f"digits reveals that {larger} is the greater of "
                        f"the two, exceeding {smaller} by {diff}."
                    )

        # --- Style 7: Subtraction sign test ---
        elif style == 7:
            if a > b:
                return random.choice([
                    (
                        f"One way to compare {a} and {b} is to subtract: "
                        f"{a} minus {b} equals {diff}. Since the result "
                        f"is positive, {a} is greater."
                    ),
                    (
                        f"Computing {a} minus {b} gives {diff}. A positive "
                        f"result tells us {a} is the larger of the two."
                    ),
                ])
            else:
                neg_diff = b - a
                return random.choice([
                    (
                        f"One way to compare {a} and {b} is to compute "
                        f"{a} minus {b}. The result would be negative "
                        f"(since {a} is smaller), meaning {b} is greater. "
                        f"The actual gap is {neg_diff}."
                    ),
                    (
                        f"If we try {a} minus {b}, we get a negative "
                        f"number, which tells us {b} exceeds {a}. "
                        f"The difference is {neg_diff}."
                    ),
                ])

        # --- Style 8: Ratio / scale reasoning ---
        elif style == 8:
            return random.choice([
                (
                    f"{larger} is {ratio_note} {smaller}. The exact "
                    f"difference is {diff}, computed as {larger} minus "
                    f"{smaller}. Between {a} and {b}, the larger "
                    f"number is {larger}."
                ),
                (
                    f"Comparing {a} and {b} in terms of scale: {larger} "
                    f"is {ratio_note} {smaller}. The gap between them, "
                    f"{larger} minus {smaller}, is {diff}."
                ),
                (
                    f"Not only is {larger} greater than {smaller}, it is "
                    f"{ratio_note} {smaller}. Subtracting confirms: "
                    f"{larger} minus {smaller} equals {diff}."
                ),
            ])

        # --- Style 9: Contextual ---
        elif style == 9:
            # Use constrained ranges for realism
            contexts = [
                (
                    f"Two containers hold {a} and {b} litres respectively. "
                    f"Subtracting the smaller from the larger: {larger} "
                    f"minus {smaller} equals {diff}. The one with more "
                    f"capacity holds {larger} litres."
                ),
                (
                    f"Comparing distances of {a} kilometres and {b} "
                    f"kilometres: {larger} minus {smaller} gives {diff}. "
                    f"The longer route is {larger} kilometres, which is "
                    f"{diff} kilometres farther."
                ),
                (
                    f"A library owns {a} books at one branch and {b} at "
                    f"another. Which collection is larger? {larger} minus "
                    f"{smaller} is {diff}, so the branch with {larger} "
                    f"books has more."
                ),
                (
                    f"City A has a population of {a} and City B has {b}. "
                    f"Computing {larger} minus {smaller} gives {diff}. "
                    f"The more populous city has {larger} residents."
                ),
                (
                    f"Two buildings stand {a} and {b} metres tall. "
                    f"The difference in height is {larger} minus {smaller}, "
                    f"which is {diff} metres. The taller building "
                    f"reaches {larger} metres."
                ),
            ]
            return random.choice(contexts)

        # --- Style 10: Number-line / landmark reasoning ---
        else:
            magnitude = 10 ** (len(str(larger)) - 1)
            landmark = round(larger, -len(str(larger)) + 1)

            if smaller < landmark < larger:
                return random.choice([
                    (
                        f"On the number line, consider the round number "
                        f"{landmark}. {smaller} falls below {landmark} "
                        f"while {larger} falls above it. This tells us "
                        f"{larger} is the greater of {a} and {b}. "
                        f"Their difference is {diff}."
                    ),
                    (
                        f"Using {landmark} as a reference point: {smaller} "
                        f"sits below it and {larger} sits above it. "
                        f"Since {larger} has passed {landmark} and "
                        f"{smaller} has not, {larger} is greater. "
                        f"The gap is {diff}."
                    ),
                ])
            elif smaller < landmark and larger >= landmark:
                return (
                    f"Taking {landmark} as a benchmark: {smaller} has "
                    f"not yet reached {landmark}, while {larger} has "
                    f"passed it. The greater of {a} and {b} is {larger}, "
                    f"and the difference between them is {diff}."
                )
            else:
                # Both on same side — use midpoint reasoning
                midpoint = (a + b) // 2
                return random.choice([
                    (
                        f"The midpoint of {a} and {b} is approximately "
                        f"{midpoint}. {larger} lies above this midpoint "
                        f"and {smaller} lies below it. The difference "
                        f"between them is {diff}, and the larger "
                        f"is {larger}."
                    ),
                    (
                        f"Placing {a} and {b} on a number line, their "
                        f"midpoint is near {midpoint}. {larger} is to "
                        f"the right of this midpoint, {smaller} to the "
                        f"left. The greater value is {larger}, with a "
                        f"gap of {diff}."
                    ),
                ])

