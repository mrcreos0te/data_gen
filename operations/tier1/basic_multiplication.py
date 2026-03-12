"""
BasicMultiplication operation.
"""

import random
from typing import Any

import templates.phrases as P
from operations.base import Operation


class BasicMultiplication(Operation):
    """
    Generates multiplication problems.

    Every style includes at least one intermediate reasoning step.
    For single-digit or round multipliers, the prose still shows
    verification, decomposition, or repeated-addition reasoning.
    For two-digit multipliers the partial-product method is spelled
    out in detail with multiple structural variants.
    """

    difficulty = 1

    def generate(self) -> dict[str, Any]:
        # Keep the product under 6 digits
        a = random.randint(10, 999)
        b = random.randint(2, 99)
        while a * b > 999_999:
            b = random.randint(2, 99)
        answer = a * b
        if b < 10 or b % 10 == 0:
            style = random.randint(1, 8)
        else:
            style = random.randint(1, 10)
        text = self._prose(style, a, b, answer)
        return {"text": text, "answer": answer, "params": {"a": a, "b": b}}

    def verify(self, result: dict[str, Any]) -> bool:
        p = result["params"]
        return p["a"] * p["b"] == result["answer"]

    def _prose(self, style: int, a: int, b: int, answer: int) -> str:
        if b < 10 or b % 10 == 0:
            return self._simple_prose(style, a, b, answer)
        return self._partial_product_prose(style, a, b, answer)

    # ------------------------------------------------------------------
    # Simple multiplication (single-digit or round multiplier)
    # ------------------------------------------------------------------

    def _simple_prose(self, style: int, a: int, b: int, answer: int) -> str:

        # --- Style 1: Direct statement with verification by division ---
        if style == 1:
            return random.choice([
                (
                    f"The product of {a} and {b} is {answer}. "
                    f"To confirm, {answer} divided by {b} gives "
                    f"back {a}."
                ),
                (
                    f"Multiplying {a} and {b} together produces "
                    f"{answer}. Verification: {answer} divided by "
                    f"{a} is {b}."
                ),
                (
                    f"{a} times {b} equals {answer}. We can check: "
                    f"{answer} divided by {b} returns {a}."
                ),
                (
                    f"Computing {a} times {b}, we obtain {answer}. "
                    f"Dividing {answer} by {b} confirms the result, "
                    f"giving {a}."
                ),
            ])

        # --- Style 2: Decomposition of a into round + remainder ---
        elif style == 2:
            a_round = round(a, -1)
            a_adj = a - a_round
            if a_adj == 0:
                return (
                    f"Since {a} is a round number, multiplying by {b} "
                    f"is direct: {a} times {b} equals {answer}. "
                    f"Check: {answer} divided by {b} is {a}."
                )
            p_round = a_round * b
            p_adj = abs(a_adj) * b
            if a_adj > 0:
                return random.choice([
                    (
                        f"To compute {a} times {b}, note that {a} is "
                        f"{a_round} plus {a_adj}. So {a_round} times "
                        f"{b} gives {p_round}, and {a_adj} times {b} "
                        f"gives {p_adj}. Adding these: {p_round} plus "
                        f"{p_adj} equals {answer}."
                    ),
                    (
                        f"{a} times {b}: we split {a} into {a_round} "
                        f"and {a_adj}. {a_round} times {b} is {p_round}. "
                        f"{a_adj} times {b} is {p_adj}. The sum is "
                        f"{answer}."
                    ),
                    (
                        f"Breaking {a} into {a_round} plus {a_adj} makes "
                        f"the multiplication easier. {a_round} times {b} "
                        f"equals {p_round}, plus {a_adj} times {b} equals "
                        f"{p_adj}. Combined: {answer}."
                    ),
                ])
            else:
                abs_adj = abs(a_adj)
                return random.choice([
                    (
                        f"To compute {a} times {b}, round {a} up to "
                        f"{a_round}. {a_round} times {b} is {p_round}. "
                        f"Since {a} is {abs_adj} less than {a_round}, "
                        f"subtract {abs_adj} times {b} equals {p_adj}. "
                        f"The result is {p_round} minus {p_adj} equals "
                        f"{answer}."
                    ),
                    (
                        f"{a} is {abs_adj} below {a_round}. Computing "
                        f"{a_round} times {b} gives {p_round}; subtracting "
                        f"{abs_adj} times {b} equals {p_adj} yields "
                        f"{answer}."
                    ),
                ])

        # --- Style 3: Factor-based reasoning ---
        elif style == 3:
            # Try to find a useful factorisation of b
            if b % 10 == 0 and b >= 20:
                f1 = b // 10
                mid = a * f1
                return random.choice([
                    (
                        f"To find {a} times {b}, note that {b} is "
                        f"{f1} times 10. First, {a} times {f1} gives "
                        f"{mid}. Multiplying {mid} by 10 gives {answer}."
                    ),
                    (
                        f"{a} times {b}: since {b} equals {f1} times 10, "
                        f"we compute {a} times {f1} to get {mid}, then "
                        f"multiply by 10 to reach {answer}."
                    ),
                ])
            elif b % 2 == 0 and b >= 4:
                half_b = b // 2
                mid = a * half_b
                return random.choice([
                    (
                        f"To compute {a} times {b}, we can first find "
                        f"{a} times {half_b}, which is {mid}. Doubling "
                        f"{mid} gives {answer}."
                    ),
                    (
                        f"Since {b} is twice {half_b}, we compute {a} "
                        f"times {half_b} to get {mid}, then double it "
                        f"to {answer}."
                    ),
                ])
            else:
                # Odd, not round — use verification
                return (
                    f"We wish to compute {a} times {b}. Carrying out "
                    f"the multiplication gives {answer}. To confirm, "
                    f"{answer} divided by {b} returns {a}."
                )

        # --- Style 4: Explicit scaling chain ---
        elif style == 4:
            if b <= 9:
                # Single-digit: show as (b-1) copies plus one more
                almost = a * (b - 1)
                return random.choice([
                    (
                        f"Multiplying {a} by {b}: we know {a} times "
                        f"{b - 1} is {almost}. Adding one more copy "
                        f"of {a} gives {almost} plus {a} equals "
                        f"{answer}."
                    ),
                    (
                        f"{a} times {b} can be found from {a} times "
                        f"{b - 1}. That product is {almost}. Adding "
                        f"{a} once more: {almost} plus {a} equals "
                        f"{answer}."
                    ),
                ])
            else:
                # Round multiplier > 9: break into factors
                if b % 10 == 0:
                    factor = b // 10
                    mid = a * factor
                    return (
                        f"{a} times {b}: since {b} is {factor} times "
                        f"10, compute {a} times {factor} to get {mid}, "
                        f"then multiply by 10 to reach {answer}."
                    )
                return (
                    f"Multiplying {a} by {b} gives {answer}. Check: "
                    f"{answer} divided by {a} returns {b}."
                )

        # --- Style 5: Interrogative with verification ---
        elif style == 5:
            return random.choice([
                (
                    f"What is {a} times {b}? The product is {answer}. "
                    f"We verify: {answer} divided by {b} equals {a}."
                ),
                (
                    f"How much is {a} multiplied by {b}? Computing, "
                    f"we get {answer}. As confirmation, {answer} "
                    f"divided by {a} is {b}."
                ),
                (
                    f"If we multiply {a} by {b}, what do we get? "
                    f"The result is {answer}. Dividing {answer} by "
                    f"{b} returns {a}, confirming the product."
                ),
            ])

        # --- Style 6: Repeated addition reasoning ---
        elif style == 6:
            if b <= 5:
                terms = " + ".join([str(a)] * b)
                return random.choice([
                    (
                        f"Multiplying {a} by {b} is the same as adding "
                        f"{a} to itself {b} times: {terms}. "
                        f"The total is {answer}."
                    ),
                    (
                        f"{a} times {b} means {b} copies of {a}. "
                        f"That is, {terms}, which sums to {answer}."
                    ),
                ])
            else:
                # Too many terms for explicit listing — use grouping
                half = b // 2
                half_product = a * half
                leftover = b - half * 2
                if leftover == 0:
                    return random.choice([
                        (
                            f"We can think of {a} times {b} as two "
                            f"groups of {a} times {half}. Each group "
                            f"totals {half_product}. Doubling gives "
                            f"{answer}."
                        ),
                        (
                            f"{a} times {b}: split into two halves of "
                            f"{half}. {a} times {half} is {half_product}. "
                            f"Two such halves: {half_product} plus "
                            f"{half_product} equals {answer}."
                        ),
                    ])
                else:
                    return (
                        f"We can think of {a} times {b} as {a} times "
                        f"{half} doubled, plus one more {a}. {a} times "
                        f"{half} is {half_product}. Doubled: "
                        f"{half_product * 2}. Plus {a}: {answer}."
                    )

        # --- Style 7: Result-first with verification by division ---
        elif style == 7:
            return random.choice([
                (
                    f"The product of {a} and {b} is {answer}. "
                    f"To confirm, {answer} divided by {b} gives "
                    f"back {a}."
                ),
                (
                    f"{a} times {b} equals {answer}. We verify: "
                    f"{answer} divided by {a} is {b}, so the product "
                    f"is correct."
                ),
                (
                    f"We claim {a} times {b} is {answer}. Indeed, "
                    f"dividing {answer} by {b} returns {a}, confirming "
                    f"the calculation."
                ),
            ])

        # --- Style 8: Contextual with explicit multiplication shown ---
        else:
            contexts = [
                (
                    f"A crate holds {a} items. With {b} such crates, "
                    f"the total number of items is {a} times {b}, "
                    f"which equals {answer}. Dividing {answer} by {b} "
                    f"confirms each crate holds {a}."
                ),
                (
                    f"Each row in a grid contains {a} cells. "
                    f"Across {b} rows, the grid has {a} times {b} "
                    f"equals {answer} cells in total."
                ),
                (
                    f"A machine produces {a} parts every hour. "
                    f"Over {b} hours it produces {a} times {b} "
                    f"equals {answer} parts."
                ),
                (
                    f"If one unit costs {a} dollars, then {b} units "
                    f"cost {a} times {b}, which is {answer} dollars. "
                    f"Check: {answer} divided by {b} gives the unit "
                    f"price of {a}."
                ),
                (
                    f"Travelling at {a} metres per minute for {b} "
                    f"minutes covers {a} times {b} equals {answer} "
                    f"metres."
                ),
            ]
            return random.choice(contexts)

    # ------------------------------------------------------------------
    # Partial-product multiplication (two-digit multiplier)
    # ------------------------------------------------------------------

    def _partial_product_prose(
        self, style: int, a: int, b: int, answer: int
    ) -> str:
        units = b % 10
        tens_digit = b // 10
        tens_value = tens_digit * 10
        p1 = a * units
        p2 = a * tens_value
        sep = "\n" if P.should_use_paragraph_break() else " "

        # --- Style 1: Classic partial product, step by step ---
        if style == 1:
            return random.choice([
                (
                    f"Consider the product of {a} and {b}. "
                    f"We begin by multiplying {a} by {units}, "
                    f"the units digit of {b}, which gives {p1}. "
                    f"Next, we multiply {a} by {tens_value}, "
                    f"producing {p2}."
                    f"{sep}"
                    f"Combining these partial products, {p1} and {p2} "
                    f"sum to {answer}."
                ),
                (
                    f"To compute {a} times {b}, we handle each digit "
                    f"of {b} separately. The units digit {units} times "
                    f"{a} gives {p1}. The tens digit {tens_digit}, "
                    f"representing {tens_value}, times {a} gives {p2}."
                    f"{sep}"
                    f"Adding {p1} and {p2} produces {answer}."
                ),
            ])

        # --- Style 2: Decomposition stated up front ---
        elif style == 2:
            return random.choice([
                (
                    f"To multiply {a} by {b}, we treat {b} as "
                    f"{tens_value} plus {units}. Multiplying {a} by "
                    f"{units} gives {p1}, and multiplying {a} by "
                    f"{tens_value} gives {p2}."
                    f"{sep}"
                    f"Adding the partial products {p1} and {p2} "
                    f"together, the result is {answer}."
                ),
                (
                    f"We write {b} as {tens_value} plus {units} and "
                    f"multiply each part by {a}. The first part: {a} "
                    f"times {tens_value} equals {p2}. The second part: "
                    f"{a} times {units} equals {p1}. Their sum "
                    f"is {answer}."
                ),
            ])

        # --- Style 3: Naming the components ---
        elif style == 3:
            return random.choice([
                (
                    f"Multiplying {a} by {b}: we split {b} into its "
                    f"tens component {tens_value} and its units "
                    f"component {units}. The first partial product is "
                    f"{a} times {units}, or {p1}. The second partial "
                    f"product is {a} times {tens_value}, or {p2}. "
                    f"Their sum, {p1} plus {p2}, is {answer}."
                ),
                (
                    f"Breaking {b} into tens and units: {tens_value} "
                    f"and {units}. Multiplying {a} by each in turn: "
                    f"{a} times {units} is {p1}; {a} times "
                    f"{tens_value} is {p2}. The product is {p1} plus "
                    f"{p2}, giving {answer}."
                ),
            ])

        # --- Style 4: Interrogative ---
        elif style == 4:
            return random.choice([
                (
                    f"What is {a} multiplied by {b}? We break the "
                    f"problem into two parts. First, {a} times {units} "
                    f"equals {p1}. Second, {a} times {tens_value} "
                    f"equals {p2}. The final product is {p1} plus "
                    f"{p2}, which is {answer}."
                ),
                (
                    f"How do we compute {a} times {b}? By splitting "
                    f"{b} into {tens_value} and {units}. {a} times "
                    f"{tens_value} is {p2}, and {a} times {units} is "
                    f"{p1}. Together, {p2} plus {p1} gives {answer}."
                ),
            ])

        # --- Style 5: Compact ---
        elif style == 5:
            return random.choice([
                (
                    f"{a} times {b}: {a} times {units} gives {p1}, "
                    f"and {a} times {tens_value} gives {p2}. "
                    f"Their sum is {answer}."
                ),
                (
                    f"For {a} times {b}, the partial products are "
                    f"{p1} (from the units) and {p2} (from the tens). "
                    f"Added together: {answer}."
                ),
            ])

        # --- Style 6: Distributive law, stated explicitly ---
        elif style == 6:
            return random.choice([
                (
                    f"By the distributive property, {a} times {b} "
                    f"equals {a} times {tens_value} plus {a} times "
                    f"{units}. That is {p2} plus {p1}, which equals "
                    f"{answer}."
                ),
                (
                    f"Applying the distributive law: {a} times "
                    f"({tens_value} plus {units}) equals {a} times "
                    f"{tens_value} plus {a} times {units}. Computing "
                    f"each term: {p2} and {p1}. The sum is {answer}."
                ),
                (
                    f"We use distribution to evaluate {a} times {b}. "
                    f"Rewriting {b} as {tens_value} plus {units}, the "
                    f"product becomes {p2} plus {p1}, totalling "
                    f"{answer}."
                ),
            ])

        # --- Style 7: Result-first, then justification ---
        elif style == 7:
            return random.choice([
                (
                    f"{a} times {b} is {answer}. We can see why: "
                    f"{a} times {units} is {p1}, and {a} times "
                    f"{tens_value} is {p2}. Since {p1} plus {p2} "
                    f"equals {answer}, the product is confirmed."
                ),
                (
                    f"The product of {a} and {b} is {answer}. "
                    f"To verify, note that {a} times {tens_value} "
                    f"gives {p2} and {a} times {units} gives {p1}. "
                    f"Adding these: {p2} plus {p1} equals {answer}."
                ),
            ])

        # --- Style 8: Estimation then exact ---
        elif style == 8:
            a_round = round(a, -1)
            estimate = a_round * b
            return random.choice([
                (
                    f"Before computing {a} times {b} exactly, a quick "
                    f"estimate: {a} is close to {a_round}, and "
                    f"{a_round} times {b} is {estimate}. Now "
                    f"precisely: {a} times {units} is {p1}, {a} times "
                    f"{tens_value} is {p2}, and {p1} plus {p2} gives "
                    f"{answer}."
                ),
                (
                    f"Roughly, {a} times {b} is near {estimate} (using "
                    f"{a_round} as an approximation for {a}). The exact "
                    f"calculation: {a} times {units} equals {p1}, "
                    f"{a} times {tens_value} equals {p2}. The precise "
                    f"product is {answer}."
                ),
            ])

        # --- Style 9: Contextual / word-problem framing ---
        elif style == 9:
            contexts = [
                (
                    f"A factory assembles {a} widgets per batch and "
                    f"runs {b} batches. The total output is computed "
                    f"as {a} times {units} (the units part of {b}), "
                    f"giving {p1}, plus {a} times {tens_value} (the "
                    f"tens part), giving {p2}. Altogether, {answer} "
                    f"widgets are produced."
                ),
                (
                    f"At {a} pages per chapter across {b} chapters, "
                    f"the total page count is {a} times {b}. Breaking "
                    f"this down: {a} times {units} is {p1}, and {a} "
                    f"times {tens_value} is {p2}. The book therefore "
                    f"has {answer} pages."
                ),
                (
                    f"If a journey of {a} kilometres is repeated {b} "
                    f"times, the total distance is {a} times {b}. "
                    f"Computing via partial products: {p1} plus {p2} "
                    f"equals {answer} kilometres."
                ),
            ]
            return random.choice(contexts)

        # --- Style 10: Cross-check with nearby round product ---
        else:
            b_round = round(b, -1)
            if b_round == 0:
                b_round = 10
            round_product = a * b_round
            diff_b = b - b_round
            adjustment = a * abs(diff_b)

            if diff_b > 0:
                return random.choice([
                    (
                        f"To multiply {a} by {b}, start with the easier "
                        f"product {a} times {b_round}, which is "
                        f"{round_product}. Since {b} is {abs(diff_b)} "
                        f"more than {b_round}, we add {a} times "
                        f"{abs(diff_b)}, which is {adjustment}. So "
                        f"{round_product} plus {adjustment} equals "
                        f"{answer}."
                    ),
                    (
                        f"A useful shortcut for {a} times {b}: first "
                        f"compute {a} times {b_round} to get "
                        f"{round_product}. {b} exceeds {b_round} by "
                        f"{abs(diff_b)}, so we add {abs(diff_b)} times "
                        f"{a}, that is {adjustment}. The total "
                        f"is {answer}."
                    ),
                ])
            elif diff_b < 0:
                return random.choice([
                    (
                        f"To multiply {a} by {b}, we note that {b} is "
                        f"{abs(diff_b)} less than {b_round}. Starting "
                        f"with {a} times {b_round} equals "
                        f"{round_product}, we subtract {a} times "
                        f"{abs(diff_b)} equals {adjustment}. This "
                        f"gives {round_product} minus {adjustment} "
                        f"equals {answer}."
                    ),
                    (
                        f"Rather than multiplying {a} by {b} directly, "
                        f"we compute {a} times {b_round}, which is "
                        f"{round_product}, and subtract {adjustment} "
                        f"(since {b} is {abs(diff_b)} below {b_round}). "
                        f"The result is {answer}."
                    ),
                ])
            else:
                return (
                    f"{a} times {b}: since {b} is a round number, "
                    f"the multiplication is direct. The product is "
                    f"{answer}. Check: {answer} divided by {b} "
                    f"gives {a}."
                )

