"""
BasicDivision operation.
"""

import random
from typing import Any

from operations.base import Operation


class BasicDivision(Operation):
    """
    Generates division problems.

    About half the time the division is exact; the rest include a remainder.
    Three sub-paths: single-digit quotient (exact), multi-digit quotient
    (exact), and division with remainder — each with distinct style banks.

    Every style includes at least one intermediate reasoning step.
    """

    difficulty = 1

    def generate(self) -> dict[str, Any]:
        divisor = random.randint(2, 99)
        quotient = random.randint(2, 999)
        remainder = random.randint(0, divisor - 1) if random.random() < 0.5 else 0
        dividend = divisor * quotient + remainder
        if dividend > 999_999:
            quotient = random.randint(2, 100)
            remainder = 0
            dividend = divisor * quotient

        if remainder == 0 and quotient < 10:
            style = random.randint(1, 8)
        elif remainder == 0:
            style = random.randint(1, 10)
        else:
            style = random.randint(1, 10)

        text = self._prose(style, dividend, divisor, quotient, remainder)
        answer: Any = quotient if remainder == 0 else (quotient, remainder)
        return {
            "text": text,
            "answer": answer,
            "params": {
                "dividend": dividend,
                "divisor": divisor,
                "quotient": quotient,
                "remainder": remainder,
            },
        }

    def verify(self, result: dict[str, Any]) -> bool:
        p = result["params"]
        return (
            p["divisor"] * p["quotient"] + p["remainder"] == p["dividend"]
            and 0 <= p["remainder"] < p["divisor"]
        )

    # ------------------------------------------------------------------
    # Decomposition helpers
    # ------------------------------------------------------------------

    @staticmethod
    def _decompose_quotient(quotient: int) -> tuple[int, int]:
        """Split quotient into a round part and a residual."""
        if quotient >= 100:
            round_q = (quotient // 100) * 100
        elif quotient >= 10:
            round_q = (quotient // 10) * 10
        else:
            round_q = 0
        return round_q, quotient - round_q

    # ------------------------------------------------------------------
    # Router
    # ------------------------------------------------------------------

    def _prose(
        self, style: int, dividend: int, divisor: int, quotient: int, remainder: int
    ) -> str:
        if remainder == 0:
            if quotient < 10:
                return self._exact_small(style, dividend, divisor, quotient)
            return self._exact_large(style, dividend, divisor, quotient)
        return self._with_remainder(style, dividend, divisor, quotient, remainder)

    # ------------------------------------------------------------------
    # Exact division, single-digit quotient
    # ------------------------------------------------------------------

    def _exact_small(
        self, style: int, dividend: int, divisor: int, quotient: int
    ) -> str:

        # --- Style 1: Multiplication check ---
        if style == 1:
            return random.choice([
                (
                    f"To find how many times {divisor} fits into "
                    f"{dividend}: {divisor} times {quotient} equals "
                    f"{dividend}, so the quotient is {quotient} exactly."
                ),
                (
                    f"We ask how many times {divisor} enters {dividend}. "
                    f"Since {divisor} times {quotient} is {dividend}, "
                    f"the answer is {quotient}."
                ),
                (
                    f"How many groups of {divisor} make {dividend}? "
                    f"Exactly {quotient}, because {divisor} times "
                    f"{quotient} equals {dividend}."
                ),
            ])

        # --- Style 2: Direct statement with multiplication back ---
        elif style == 2:
            return random.choice([
                (
                    f"{dividend} divided by {divisor} is {quotient}, "
                    f"since {divisor} multiplied by {quotient} gives "
                    f"{dividend}."
                ),
                (
                    f"Dividing {dividend} by {divisor} yields {quotient}. "
                    f"This is confirmed by multiplying back: {divisor} "
                    f"times {quotient} is {dividend}."
                ),
                (
                    f"The quotient of {dividend} and {divisor} is "
                    f"{quotient}, as {quotient} copies of {divisor} "
                    f"sum to {dividend}."
                ),
            ])

        # --- Style 3: Verification-first ---
        elif style == 3:
            return random.choice([
                (
                    f"We check: {divisor} times {quotient} equals "
                    f"{dividend}. {divisor} goes into {dividend} "
                    f"exactly {quotient} times."
                ),
                (
                    f"Does {divisor} divide {dividend} evenly? Yes: "
                    f"{divisor} times {quotient} is {dividend}, with "
                    f"nothing left over."
                ),
                (
                    f"To verify that {dividend} divided by {divisor} "
                    f"is {quotient}, we multiply: {quotient} times "
                    f"{divisor} gives {dividend}. Confirmed."
                ),
            ])

        # --- Style 4: Grouping language with verification ---
        elif style == 4:
            return random.choice([
                (
                    f"Dividing {dividend} by {divisor}: {quotient} "
                    f"groups of {divisor} account for all {dividend} "
                    f"units, so the quotient is {quotient}. Check: "
                    f"{quotient} times {divisor} equals {dividend}."
                ),
                (
                    f"If {dividend} items are shared equally among "
                    f"groups of {divisor}, there are {quotient} groups "
                    f"with nothing remaining. We confirm: {quotient} "
                    f"times {divisor} is {dividend}."
                ),
                (
                    f"Distributing {dividend} into groups of {divisor} "
                    f"produces exactly {quotient} groups. Verification: "
                    f"{divisor} times {quotient} equals {dividend}, "
                    f"with no remainder."
                ),
            ])

        # --- Style 5: Result-first ---
        elif style == 5:
            return random.choice([
                (
                    f"The result of {dividend} divided by {divisor} is "
                    f"{quotient}. Verification: {quotient} times "
                    f"{divisor} is {dividend}."
                ),
                (
                    f"{quotient} is the quotient when {dividend} is "
                    f"divided by {divisor}. Indeed, {quotient} times "
                    f"{divisor} recovers {dividend}."
                ),
            ])

        # --- Style 6: Interrogative ---
        elif style == 6:
            return random.choice([
                (
                    f"What is {dividend} divided by {divisor}? "
                    f"The answer is {quotient}, because {divisor} fits "
                    f"into {dividend} exactly {quotient} times. "
                    f"Check: {divisor} times {quotient} is {dividend}."
                ),
                (
                    f"How many times does {divisor} go into {dividend}? "
                    f"It goes {quotient} times, since {divisor} times "
                    f"{quotient} equals {dividend}."
                ),
            ])

        # --- Style 7: Repeated subtraction / building up ---
        elif style == 7:
            if quotient <= 5:
                steps = []
                running = dividend
                for i in range(quotient):
                    running -= divisor
                    steps.append(f"{running}")
                chain = ", then ".join(
                    f"subtract {divisor} to get {s}" for s in steps
                )
                return (
                    f"We can find {dividend} divided by {divisor} by "
                    f"repeated subtraction. Starting from {dividend}: "
                    f"{chain}. After {quotient} subtractions we reach "
                    f"zero, so the quotient is {quotient}."
                )
            else:
                # Build up from multiplication instead of bare statement
                # Try to show a stepwise approach
                half_q = quotient // 2
                half_product = divisor * half_q
                leftover_q = quotient - half_q
                leftover_product = divisor * leftover_q
                return random.choice([
                    (
                        f"Dividing {dividend} by {divisor}: we know "
                        f"{divisor} times {half_q} is {half_product}, "
                        f"and {divisor} times {leftover_q} is "
                        f"{leftover_product}. Since {half_product} plus "
                        f"{leftover_product} equals {dividend}, the "
                        f"quotient is {half_q} plus {leftover_q}, "
                        f"which is {quotient}."
                    ),
                    (
                        f"How many times does {divisor} fit into "
                        f"{dividend}? We build up: {divisor} times "
                        f"{half_q} gives {half_product}. The remaining "
                        f"{leftover_product} holds {leftover_q} more "
                        f"copies of {divisor}. Total: {quotient} times."
                    ),
                ])

        # --- Style 8: Contextual with explicit division shown ---
        else:
            contexts = [
                (
                    f"If {dividend} sweets are shared equally among "
                    f"{divisor} children, each child receives {quotient} "
                    f"sweets with none left over. We confirm: {divisor} "
                    f"times {quotient} equals {dividend}."
                ),
                (
                    f"A rope of {dividend} centimetres is cut into "
                    f"pieces of {divisor} centimetres each. This "
                    f"produces exactly {quotient} pieces, since "
                    f"{divisor} times {quotient} is {dividend}."
                ),
                (
                    f"A shipment of {dividend} items is packed into "
                    f"boxes of {divisor}. The packing requires "
                    f"{quotient} boxes and every box is full. Check: "
                    f"{quotient} times {divisor} equals {dividend}."
                ),
                (
                    f"Splitting {dividend} hours of work equally "
                    f"across {divisor} days gives {quotient} hours "
                    f"per day. Verification: {divisor} times "
                    f"{quotient} is {dividend}."
                ),
            ]
            return random.choice(contexts)

    # ------------------------------------------------------------------
    # Exact division, multi-digit quotient (show decomposition)
    # ------------------------------------------------------------------

    def _exact_large(
        self, style: int, dividend: int, divisor: int, quotient: int
    ) -> str:
        round_q, adj_q = self._decompose_quotient(quotient)
        p1 = divisor * round_q
        p2 = divisor * adj_q

        # --- Style 1: Split the work ---
        if style == 1:
            return random.choice([
                (
                    f"To divide {dividend} by {divisor}, we split the "
                    f"work. {divisor} times {round_q} equals {p1}. "
                    f"The remaining {p2} divided by {divisor} is "
                    f"{adj_q}. Adding the parts, the quotient is "
                    f"{round_q} plus {adj_q}, which is {quotient}."
                ),
                (
                    f"We approach {dividend} divided by {divisor} in "
                    f"stages. First, {divisor} times {round_q} accounts "
                    f"for {p1}. That leaves {p2}, and {p2} divided by "
                    f"{divisor} is {adj_q}. The full quotient "
                    f"is {quotient}."
                ),
            ])

        # --- Style 2: Gap-closing ---
        elif style == 2:
            return random.choice([
                (
                    f"Dividing {dividend} by {divisor}: starting with "
                    f"{divisor} times {round_q} = {p1} accounts for "
                    f"most of {dividend}. The remaining gap is {p2}. "
                    f"Since {divisor} times {adj_q} = {p2}, the "
                    f"complete quotient is {round_q} plus {adj_q} "
                    f"= {quotient}."
                ),
                (
                    f"We estimate {dividend} divided by {divisor} as "
                    f"roughly {round_q}. That covers {p1} of the "
                    f"{dividend}. The shortfall is {p2}, which is "
                    f"{adj_q} more groups of {divisor}. So the "
                    f"quotient is {quotient}."
                ),
            ])

        # --- Style 3: Verification by partial products ---
        elif style == 3:
            return random.choice([
                (
                    f"{dividend} divided by {divisor}: {divisor} times "
                    f"{round_q} is {p1}; {divisor} times {adj_q} is "
                    f"{p2}. Together these sum to {p1} plus {p2} = "
                    f"{dividend}, confirming the quotient is {quotient}."
                ),
                (
                    f"To check that {dividend} divided by {divisor} "
                    f"equals {quotient}, we compute: {divisor} times "
                    f"{round_q} gives {p1}, and {divisor} times "
                    f"{adj_q} gives {p2}. Since {p1} plus {p2} is "
                    f"{dividend}, the division is confirmed."
                ),
            ])

        # --- Style 4: State then verify ---
        elif style == 4:
            return random.choice([
                (
                    f"We verify that {dividend} divided by {divisor} "
                    f"is {quotient}. {divisor} times {round_q} is "
                    f"{p1}, and {divisor} times {adj_q} is {p2}. "
                    f"Adding {p1} and {p2} gives {dividend}. The "
                    f"quotient is therefore {quotient}."
                ),
                (
                    f"The quotient of {dividend} and {divisor} is "
                    f"{quotient}. Verification: {round_q} times "
                    f"{divisor} is {p1}, plus {adj_q} times {divisor} "
                    f"is {p2}, and {p1} plus {p2} equals {dividend}."
                ),
            ])

        # --- Style 5: Estimation then refinement ---
        elif style == 5:
            return random.choice([
                (
                    f"To compute {dividend} divided by {divisor}: an "
                    f"estimate of {round_q} gives {divisor} times "
                    f"{round_q} = {p1}. Dividing the shortfall {p2} "
                    f"by {divisor} yields {adj_q} more. The total "
                    f"quotient is {round_q} plus {adj_q} = {quotient}."
                ),
                (
                    f"A reasonable first guess for {dividend} divided "
                    f"by {divisor} is {round_q}. This accounts for "
                    f"{p1}, leaving {p2}. Since {divisor} goes into "
                    f"{p2} exactly {adj_q} times, the precise answer "
                    f"is {quotient}."
                ),
            ])

        # --- Style 6: Interrogative ---
        elif style == 6:
            return random.choice([
                (
                    f"What is {dividend} divided by {divisor}? We find "
                    f"that {divisor} times {round_q} gives {p1}, and "
                    f"the leftover {p2} is {adj_q} more groups of "
                    f"{divisor}. The answer is {quotient}."
                ),
                (
                    f"How many times does {divisor} fit into {dividend}? "
                    f"At least {round_q} times, which accounts for "
                    f"{p1}. The remaining {p2} fits {adj_q} more "
                    f"times. Total: {quotient}."
                ),
            ])

        # --- Style 7: Bracketing ---
        elif style == 7:
            over = divisor * (quotient + 1)
            return random.choice([
                (
                    f"We know {divisor} times {quotient} is {dividend} "
                    f"and {divisor} times {quotient + 1} would be "
                    f"{over}. Since {dividend} equals the first product "
                    f"exactly, the quotient is {quotient} with no "
                    f"remainder."
                ),
                (
                    f"Bracketing {dividend}: {divisor} times {quotient} "
                    f"equals {dividend} precisely, while {divisor} "
                    f"times {quotient + 1} equals {over}, which "
                    f"overshoots. So {dividend} divided by {divisor} "
                    f"is exactly {quotient}."
                ),
            ])

        # --- Style 8: Result-first, reverse multiplication ---
        elif style == 8:
            return random.choice([
                (
                    f"{dividend} divided by {divisor} is {quotient}. "
                    f"To confirm: {quotient} times {divisor} equals "
                    f"{dividend}, so the division is exact."
                ),
                (
                    f"The answer to {dividend} divided by {divisor} is "
                    f"{quotient}. Multiplying {quotient} back by "
                    f"{divisor} recovers {dividend}, verifying the "
                    f"result."
                ),
            ])

        # --- Style 9: Contextual with decomposition shown ---
        elif style == 9:
            contexts = [
                (
                    f"A shipment of {dividend} units must be packed "
                    f"into crates of {divisor}. We need {dividend} "
                    f"divided by {divisor} crates. Working it out: "
                    f"{divisor} times {round_q} is {p1}, leaving "
                    f"{p2}, which fills {adj_q} more crates. Total "
                    f"crates needed: {quotient}."
                ),
                (
                    f"Distributing {dividend} pages equally across "
                    f"{divisor} chapters: each chapter gets {quotient} "
                    f"pages. Verification: {divisor} times {quotient} "
                    f"equals {dividend}."
                ),
                (
                    f"If {dividend} kilometres are covered over "
                    f"{divisor} equal legs, each leg is {quotient} "
                    f"kilometres. Check: {divisor} times {quotient} "
                    f"gives {dividend}."
                ),
            ]
            return random.choice(contexts)

        # --- Style 10: Halving / doubling shortcut ---
        else:
            if divisor % 2 == 0:
                half_divisor = divisor // 2
                double_quotient = quotient * 2
                return random.choice([
                    (
                        f"To divide {dividend} by {divisor}, note that "
                        f"{divisor} is twice {half_divisor}. First "
                        f"divide {dividend} by {half_divisor} to get "
                        f"{double_quotient}, then halve the result: "
                        f"{double_quotient} divided by 2 is {quotient}."
                    ),
                    (
                        f"Since {divisor} equals 2 times {half_divisor}, "
                        f"we can divide {dividend} by {half_divisor} "
                        f"first, obtaining {double_quotient}, and then "
                        f"divide by 2 to reach {quotient}."
                    ),
                ])
            else:
                return (
                    f"Dividing {dividend} by {divisor} step by step: "
                    f"{divisor} times {round_q} is {p1}. The remainder "
                    f"{dividend} minus {p1} is {p2}. Since {divisor} "
                    f"times {adj_q} equals {p2}, the quotient is "
                    f"{round_q} plus {adj_q}, giving {quotient}."
                )

    # ------------------------------------------------------------------
    # Division with remainder
    # ------------------------------------------------------------------

    def _with_remainder(
        self, style: int, dividend: int, divisor: int,
        quotient: int, remainder: int
    ) -> str:
        dtq = divisor * quotient
        over = divisor * (quotient + 1)

        # --- Style 1: Bracketing approach ---
        if style == 1:
            return random.choice([
                (
                    f"Dividing {dividend} by {divisor}: {divisor} times "
                    f"{quotient} is {dtq}, which is less than "
                    f"{dividend}, while {divisor} times {quotient + 1} "
                    f"would be {over}, which exceeds {dividend}. "
                    f"Therefore the quotient is {quotient}, with a "
                    f"remainder of {remainder}."
                ),
                (
                    f"We look for the largest multiple of {divisor} "
                    f"that does not exceed {dividend}. {divisor} times "
                    f"{quotient} is {dtq}, and {divisor} times "
                    f"{quotient + 1} is {over}. Since {dtq} is below "
                    f"{dividend} but {over} is above it, the quotient "
                    f"is {quotient} with remainder {remainder}."
                ),
            ])

        # --- Style 2: Subtract to find remainder ---
        elif style == 2:
            return random.choice([
                (
                    f"{dividend} divided by {divisor}: {divisor} times "
                    f"{quotient} = {dtq}. Subtracting, {dividend} "
                    f"minus {dtq} leaves {remainder}, which is less "
                    f"than {divisor}. The quotient is {quotient} "
                    f"remainder {remainder}."
                ),
                (
                    f"First, {divisor} times {quotient} gives {dtq}. "
                    f"The difference {dividend} minus {dtq} is "
                    f"{remainder}. Since {remainder} is smaller than "
                    f"the divisor {divisor}, we are done: quotient "
                    f"{quotient}, remainder {remainder}."
                ),
            ])

        # --- Style 3: Result-first, then check ---
        elif style == 3:
            return random.choice([
                (
                    f"When {dividend} is divided by {divisor}, the "
                    f"quotient is {quotient} and the remainder is "
                    f"{remainder}. Check: {divisor} times {quotient} "
                    f"is {dtq}, and {dtq} plus {remainder} equals "
                    f"{dividend}."
                ),
                (
                    f"{dividend} divided by {divisor} gives {quotient} "
                    f"remainder {remainder}. To verify: {quotient} "
                    f"times {divisor} is {dtq}, plus {remainder} "
                    f"recovers {dividend}."
                ),
            ])

        # --- Style 4: Explicit stopping condition ---
        elif style == 4:
            return random.choice([
                (
                    f"To divide {dividend} by {divisor}: {divisor} "
                    f"times {quotient} = {dtq}. The remainder is "
                    f"{dividend} minus {dtq} = {remainder}. Since "
                    f"{remainder} is smaller than {divisor}, the "
                    f"division is complete: quotient {quotient}, "
                    f"remainder {remainder}."
                ),
                (
                    f"We compute {divisor} times {quotient} and get "
                    f"{dtq}. Subtracting from {dividend} leaves "
                    f"{remainder}. Because {remainder} is less than "
                    f"{divisor}, no further division is possible. "
                    f"Result: {quotient} remainder {remainder}."
                ),
            ])

        # --- Style 5: Interrogative ---
        elif style == 5:
            return random.choice([
                (
                    f"How many times does {divisor} go into {dividend}? "
                    f"{divisor} times {quotient} = {dtq} fits, but "
                    f"{divisor} times {quotient + 1} = {over} is too "
                    f"large. The answer is {quotient} with {remainder} "
                    f"remaining."
                ),
                (
                    f"What is {dividend} divided by {divisor}? The "
                    f"largest whole number of times {divisor} fits is "
                    f"{quotient}, accounting for {dtq}. The leftover "
                    f"is {remainder}."
                ),
                (
                    f"If we divide {dividend} by {divisor}, how many "
                    f"full groups do we get? {quotient} full groups "
                    f"use up {dtq}, leaving {remainder} behind."
                ),
            ])

        # --- Style 6: Estimation then correction ---
        elif style == 6:
            round_q, adj_q = self._decompose_quotient(quotient)
            if round_q > 0:
                p1 = divisor * round_q
                return random.choice([
                    (
                        f"Estimating {dividend} divided by {divisor}: "
                        f"{divisor} times {round_q} is {p1}. The gap "
                        f"from {p1} to {dividend} is {dividend - p1}. "
                        f"{divisor} fits into {dividend - p1} another "
                        f"{adj_q} times with {remainder} left over. "
                        f"Quotient: {quotient}, remainder: {remainder}."
                    ),
                    (
                        f"A rough estimate: {round_q} times {divisor} "
                        f"gives {p1}. That leaves {dividend - p1} "
                        f"still to account for. Dividing "
                        f"{dividend - p1} by {divisor} gives {adj_q} "
                        f"more, plus a remainder of {remainder}. The "
                        f"full result is {quotient} remainder "
                        f"{remainder}."
                    ),
                ])
            else:
                return (
                    f"Dividing {dividend} by {divisor}: {divisor} "
                    f"goes in {quotient} times, producing {dtq}. "
                    f"The remainder is {dividend} minus {dtq}, "
                    f"which is {remainder}. Since {remainder} is "
                    f"less than {divisor}, the division is complete."
                )

        # --- Style 7: Euclidean division statement ---
        elif style == 7:
            return random.choice([
                (
                    f"By the division algorithm, {dividend} equals "
                    f"{divisor} times {quotient} plus {remainder}. "
                    f"That is, {dtq} plus {remainder} equals "
                    f"{dividend}. The quotient is {quotient} and "
                    f"the remainder is {remainder}."
                ),
                (
                    f"Applying the division algorithm to {dividend} "
                    f"and {divisor}: we write {dividend} = {divisor} "
                    f"times {quotient} + {remainder}. Since 0 is at "
                    f"most {remainder} which is less than {divisor}, "
                    f"the representation is valid."
                ),
            ])

        # --- Style 8: Contextual with verification ---
        elif style == 8:
            contexts = [
                (
                    f"If {dividend} sweets are shared among {divisor} "
                    f"children, each child gets {quotient} sweets and "
                    f"{remainder} sweets are left undistributed. "
                    f"Check: {divisor} times {quotient} is {dtq}, "
                    f"plus {remainder} gives {dividend}."
                ),
                (
                    f"Packing {dividend} items into boxes of {divisor}: "
                    f"{quotient} boxes are filled completely, and "
                    f"{remainder} items remain for a partial box. "
                    f"Verification: {divisor} times {quotient} is "
                    f"{dtq}, plus {remainder} equals {dividend}."
                ),
                (
                    f"A ribbon of {dividend} centimetres is cut into "
                    f"strips of {divisor} centimetres. This yields "
                    f"{quotient} full strips with {remainder} "
                    f"centimetres unused. Check: {quotient} times "
                    f"{divisor} is {dtq}, plus {remainder} is "
                    f"{dividend}."
                ),
                (
                    f"Splitting {dividend} tasks across {divisor} "
                    f"workers: each worker handles {quotient} tasks, "
                    f"and {remainder} tasks are assigned to an extra "
                    f"worker. Verification: {divisor} times {quotient} "
                    f"plus {remainder} equals {dividend}."
                ),
            ]
            return random.choice(contexts)

        # --- Style 9: Two-step verification ---
        elif style == 9:
            return random.choice([
                (
                    f"We claim {dividend} divided by {divisor} is "
                    f"{quotient} remainder {remainder}. Two checks "
                    f"confirm this. First, {divisor} times {quotient} "
                    f"plus {remainder} equals {dtq} plus {remainder} "
                    f"equals {dividend}. Second, {remainder} is less "
                    f"than {divisor}. Both conditions hold, so the "
                    f"result is correct."
                ),
                (
                    f"The division of {dividend} by {divisor} gives "
                    f"quotient {quotient} and remainder {remainder}. "
                    f"We verify two things: that {divisor} times "
                    f"{quotient} plus {remainder} reconstructs "
                    f"{dividend} (it does: {dtq} plus {remainder} is "
                    f"{dividend}), and that the remainder {remainder} "
                    f"is less than the divisor {divisor} (it is). "
                    f"The division is correct."
                ),
            ])

        # --- Style 10: Nearest multiple approach ---
        else:
            lower = dtq
            upper = over
            return random.choice([
                (
                    f"The nearest multiples of {divisor} around "
                    f"{dividend} are {lower} (which is {divisor} times "
                    f"{quotient}) and {upper} (which is {divisor} "
                    f"times {quotient + 1}). Since {dividend} sits "
                    f"{remainder} above {lower} and {upper - dividend} "
                    f"below {upper}, the quotient is {quotient} with "
                    f"remainder {remainder}."
                ),
                (
                    f"Where does {dividend} fall among multiples of "
                    f"{divisor}? The multiple just below is {lower} "
                    f"({divisor} times {quotient}), and the one just "
                    f"above is {upper} ({divisor} times "
                    f"{quotient + 1}). The distance from {lower} to "
                    f"{dividend} is {remainder}, which is the "
                    f"remainder."
                ),
            ])

