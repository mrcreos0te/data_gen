"""
BasicSubtraction operation.
"""

import random
from typing import Any

import templates.phrases as P
from operations.base import Operation


class BasicSubtraction(Operation):
    """Generates subtraction problems using two 2-to-4-digit numbers.

    Every style includes at least one intermediate reasoning step.
    No template simply states "X minus Y is Z" without showing
    some form of work, verification, or method.
    """

    difficulty = 1

    def generate(self) -> dict[str, Any]:
        a = random.randint(10, 9_999)
        b = random.randint(10, a)          # ensure non-negative result
        answer = a - b
        style = random.randint(1, 10)
        text = self._prose(style, a, b, answer)
        return {"text": text, "answer": answer, "params": {"a": a, "b": b}}

    def verify(self, result: dict[str, Any]) -> bool:
        p = result["params"]
        return p["a"] - p["b"] == result["answer"]

    def _prose(self, style: int, a: int, b: int, answer: int) -> str:

        # --- Style 1: Direct statement with verification by addition ---
        if style == 1:
            return random.choice([
                (
                    f"Subtracting {b} from {a} gives a difference of "
                    f"{answer}. To confirm, {answer} plus {b} equals "
                    f"{a}."
                ),
                (
                    f"We subtract {b} from {a}. The result is {answer}. "
                    f"Checking: {answer} plus {b} returns {a}."
                ),
                (
                    f"Taking {b} away from {a} leaves {answer}. "
                    f"Verification: adding {answer} and {b} recovers "
                    f"{a}."
                ),
                (
                    f"The subtraction {a} minus {b} produces {answer}. "
                    f"Indeed, {answer} plus {b} gives back {a}, "
                    f"confirming the calculation."
                ),
            ])

        # --- Style 2: Difference with explicit computation shown ---
        elif style == 2:
            return random.choice([
                (
                    f"The difference between {a} and {b} is computed as "
                    f"{a} minus {b}, which equals {answer}. As a check, "
                    f"{answer} plus {b} reconstructs {a}."
                ),
                (
                    f"How far apart are {a} and {b}? We compute {a} "
                    f"minus {b} and obtain {answer}. Adding {answer} "
                    f"back to {b} confirms: the result is {a}."
                ),
                (
                    f"{a} exceeds {b} by {answer}. We see this by "
                    f"computing {a} minus {b}, and verify by noting "
                    f"that {answer} plus {b} equals {a}."
                ),
                (
                    f"The gap between {a} and {b} is {answer}, found "
                    f"by subtracting: {a} minus {b} equals {answer}. "
                    f"Reversing: {answer} plus {b} gives {a}."
                ),
            ])

        # --- Style 3: Passive / formal with verification ---
        elif style == 3:
            return random.choice([
                (
                    f"When {b} is subtracted from {a}, the result is "
                    f"{answer}. This is verified by adding {answer} "
                    f"and {b}, which yields {a}."
                ),
                (
                    f"If {b} is removed from {a}, a remainder of "
                    f"{answer} is obtained. Confirmation: {answer} "
                    f"plus {b} equals {a}."
                ),
                (
                    f"{a}, diminished by {b}, leaves {answer}. "
                    f"Adding {answer} to {b} recovers the original "
                    f"value of {a}."
                ),
                (
                    f"Upon subtracting {b} from {a}, one arrives at "
                    f"{answer}. The reverse operation confirms: "
                    f"{answer} plus {b} is {a}."
                ),
            ])

        # --- Style 4: Interrogative with explicit work ---
        elif style == 4:
            return random.choice([
                (
                    f"How much does {a} exceed {b}? We compute {a} "
                    f"minus {b} and find the difference is {answer}. "
                    f"Check: {answer} plus {b} equals {a}."
                ),
                (
                    f"What remains when {b} is taken from {a}? "
                    f"Computing {a} minus {b} gives {answer}. "
                    f"Adding {answer} back to {b} confirms we "
                    f"reach {a}."
                ),
                (
                    f"By how much is {a} greater than {b}? "
                    f"Subtracting, {a} minus {b} equals {answer}. "
                    f"Verification: {answer} plus {b} is {a}."
                ),
                (
                    f"If we start with {a} and remove {b}, what is "
                    f"left? The subtraction gives {answer}. We "
                    f"confirm: {answer} plus {b} returns {a}."
                ),
            ])

        # --- Style 5: Narrative with decomposition ---
        elif style == 5:
            magnitude = 10 ** (len(str(b)) - 1)
            leading = (b // magnitude) * magnitude
            remainder = b - leading

            if remainder == 0:
                return random.choice([
                    (
                        f"Starting with {a} and removing {b}: since {b} "
                        f"is a round number, we subtract directly to "
                        f"get {answer}. Verification: {answer} plus "
                        f"{b} equals {a}."
                    ),
                    (
                        f"Suppose we have {a} and wish to reduce it by "
                        f"{b}. Because {b} is round, the subtraction is "
                        f"straightforward: {a} minus {b} gives {answer}. "
                        f"Check: {answer} plus {b} is {a}."
                    ),
                ])
            return random.choice([
                (
                    f"Starting with {a} and removing {b}: we break {b} "
                    f"into {leading} and {remainder}. First, {a} minus "
                    f"{leading} gives {a - leading}. Then, {a - leading} "
                    f"minus {remainder} leaves {answer}."
                ),
                (
                    f"Suppose we have {a} and wish to reduce it by {b}. "
                    f"Splitting {b} into {leading} and {remainder}: "
                    f"{a} minus {leading} is {a - leading}, minus "
                    f"{remainder} more is {answer}."
                ),
                (
                    f"Imagine a total of {a} from which {b} is deducted. "
                    f"Taking {b} as {leading} plus {remainder}: first "
                    f"remove {leading} to get {a - leading}, then remove "
                    f"{remainder} to reach {answer}."
                ),
                (
                    f"Given a starting value of {a}, we reduce by {b}. "
                    f"Decomposing {b} as {leading} plus {remainder}: "
                    f"{a} minus {leading} equals {a - leading}, and "
                    f"{a - leading} minus {remainder} gives {answer}."
                ),
            ])

        # --- Style 6: Decomposition / place-value reasoning ---
        elif style == 6:
            magnitude = 10 ** (len(str(b)) - 1)
            leading = (b // magnitude) * magnitude
            remainder = b - leading

            if remainder == 0:
                return (
                    f"To subtract {b} from {a}, note that {b} is a "
                    f"round number. Stepping back by {b} from {a} "
                    f"gives {answer}. Verification: {answer} plus "
                    f"{b} equals {a}."
                )
            return random.choice([
                (
                    f"To subtract {b} from {a}, we break {b} into "
                    f"{leading} and {remainder}. First, {a} minus "
                    f"{leading} gives {a - leading}. Then, "
                    f"{a - leading} minus {remainder} gives {answer}."
                ),
                (
                    f"We split the subtraction into easier parts. "
                    f"Taking {leading} from {a} leaves {a - leading}. "
                    f"Removing the remaining {remainder} brings us "
                    f"to {answer}."
                ),
                (
                    f"Subtracting {b} from {a} in stages: first "
                    f"subtract {leading} to get {a - leading}, then "
                    f"subtract {remainder} more to reach {answer}."
                ),
            ])

        # --- Style 7: Counting up (complementary addition) ---
        elif style == 7:
            magnitude = 10 ** (len(str(b)) - 1)
            next_round = ((b // magnitude) + 1) * magnitude
            gap_to_round = next_round - b
            gap_from_round = a - next_round

            if next_round > a or gap_from_round < 0:
                # Fallback: count up without rounding trick
                return (
                    f"To find {a} minus {b}, we count up from {b} to "
                    f"{a}. The distance between them is {answer}. "
                    f"Check: {b} plus {answer} equals {a}."
                )
            return random.choice([
                (
                    f"Instead of subtracting directly, we count up "
                    f"from {b} to {a}. From {b} to {next_round} is "
                    f"{gap_to_round}. From {next_round} to {a} is "
                    f"{gap_from_round}. The total distance is "
                    f"{gap_to_round} plus {gap_from_round}, which "
                    f"is {answer}."
                ),
                (
                    f"We find {a} minus {b} by counting upward. "
                    f"First, {b} plus {gap_to_round} reaches "
                    f"{next_round}. Then {next_round} plus "
                    f"{gap_from_round} reaches {a}. So the difference "
                    f"is {gap_to_round} plus {gap_from_round} equals "
                    f"{answer}."
                ),
            ])

        # --- Style 8: Result-first, then verification by addition ---
        elif style == 8:
            return random.choice([
                (
                    f"{a} minus {b} is {answer}. To verify, {answer} "
                    f"plus {b} equals {a}, confirming the result."
                ),
                (
                    f"The difference of {a} and {b} is {answer}. "
                    f"We can check: adding {answer} and {b} returns "
                    f"{a}."
                ),
                (
                    f"Subtracting {b} from {a} yields {answer}. "
                    f"As confirmation, {answer} plus {b} gives back "
                    f"{a}, so the subtraction is correct."
                ),
                (
                    f"The answer to {a} minus {b} is {answer}. Indeed, "
                    f"reversing the operation, {answer} added to {b} "
                    f"produces {a}."
                ),
            ])

        # --- Style 9: Contextual with explicit subtraction shown ---
        elif style == 9:
            contexts = [
                (
                    f"A store had {a} items in stock and sold {b} of "
                    f"them. The remaining inventory is {a} minus {b}, "
                    f"which is {answer} items. Check: {answer} plus "
                    f"{b} equals {a}."
                ),
                (
                    f"A tank contains {a} litres of water. After "
                    f"draining {b} litres, the tank holds {a} minus "
                    f"{b} equals {answer} litres."
                ),
                (
                    f"A distance of {a} metres must be covered. Having "
                    f"already travelled {b} metres, the remaining "
                    f"distance is {a} minus {b}, which is {answer} "
                    f"metres."
                ),
                (
                    f"Out of {a} registered participants, {b} did not "
                    f"attend. The number present is {a} minus {b}, "
                    f"giving {answer}."
                ),
                (
                    f"A budget of {a} dollars had {b} dollars allocated "
                    f"to expenses. The unspent portion is {a} minus "
                    f"{b}, which equals {answer} dollars."
                ),
            ]
            return random.choice(contexts)

        # --- Style 10: Column-by-column with borrowing ---
        else:
            # For numbers > 999, use decomposition instead of
            # claiming column-by-column without showing columns
            if a > 999 or b > 999:
                magnitude = 10 ** (len(str(b)) - 1)
                leading = (b // magnitude) * magnitude
                remainder = b - leading
                if remainder == 0:
                    return (
                        f"Subtracting {b} from {a}: since {b} is a "
                        f"round number, we subtract directly to get "
                        f"{answer}. Verification: {answer} plus {b} "
                        f"equals {a}."
                    )
                return (
                    f"To subtract {b} from {a}, we split {b} into "
                    f"{leading} and {remainder}. First, {a} minus "
                    f"{leading} gives {a - leading}. Then "
                    f"{a - leading} minus {remainder} gives {answer}."
                )

            ones_a, ones_b = a % 10, b % 10
            tens_a, tens_b = (a // 10) % 10, (b // 10) % 10

            if ones_a < ones_b:
                borrowed_ones_a = ones_a + 10
                adjusted_tens_a = tens_a - 1
                ones_diff = borrowed_ones_a - ones_b

                # Guard: if adjusted_tens_a < tens_b, we'd need a
                # second borrow which the prose doesn't handle.
                # Fall back to decomposition to avoid wrong reasoning.
                if adjusted_tens_a < 0 or (adjusted_tens_a < tens_b and len(str(a)) <= 2):
                    magnitude = 10 ** (len(str(b)) - 1)
                    leading = (b // magnitude) * magnitude
                    remainder = b - leading
                    if remainder == 0:
                        return (
                            f"Subtracting {b} from {a}: {b} is round, "
                            f"so we subtract directly to get {answer}. "
                            f"Check: {answer} plus {b} is {a}."
                        )
                    return (
                        f"To subtract {b} from {a}, we decompose {b} "
                        f"into {leading} and {remainder}. First, {a} "
                        f"minus {leading} gives {a - leading}. Then "
                        f"{a - leading} minus {remainder} gives "
                        f"{answer}."
                    )

                return random.choice([
                    (
                        f"Subtracting {b} from {a} column by column: "
                        f"in the ones place, {ones_a} is less than "
                        f"{ones_b}, so we borrow 1 from the tens "
                        f"column. This gives {borrowed_ones_a} minus "
                        f"{ones_b} equals {ones_diff} in the ones "
                        f"place. The tens column becomes "
                        f"{adjusted_tens_a} minus {tens_b}. Continuing "
                        f"through all columns, the result is {answer}."
                    ),
                    (
                        f"Working through {a} minus {b} digit by digit: "
                        f"{ones_a} cannot cover {ones_b} in the ones "
                        f"column, so we borrow, making it "
                        f"{borrowed_ones_a} minus {ones_b} equals "
                        f"{ones_diff}. The tens digit drops from "
                        f"{tens_a} to {adjusted_tens_a}. Proceeding "
                        f"leftward, the final difference is {answer}."
                    ),
                ])
            else:
                ones_diff = ones_a - ones_b
                tens_diff = tens_a - tens_b

                # Guard: if tens subtraction would go negative, the
                # hundreds column borrow isn't shown. Fall back.
                if tens_diff < 0:
                    magnitude = 10 ** (len(str(b)) - 1)
                    leading = (b // magnitude) * magnitude
                    remainder = b - leading
                    if remainder == 0:
                        return (
                            f"Subtracting {b} from {a}: {b} is round, "
                            f"so we subtract directly to get {answer}. "
                            f"Check: {answer} plus {b} is {a}."
                        )
                    return (
                        f"To subtract {b} from {a}, we split {b} into "
                        f"{leading} and {remainder}. First, {a} minus "
                        f"{leading} gives {a - leading}. Then "
                        f"{a - leading} minus {remainder} gives "
                        f"{answer}."
                    )

                return random.choice([
                    (
                        f"Subtracting {b} from {a} column by column: "
                        f"in the ones place, {ones_a} minus {ones_b} "
                        f"is {ones_diff}, no borrowing needed. In the "
                        f"tens place, {tens_a} minus {tens_b} is "
                        f"{tens_diff}. The full result is {answer}."
                    ),
                    (
                        f"We subtract {b} from {a} starting from the "
                        f"right. {ones_a} minus {ones_b} gives "
                        f"{ones_diff} in the ones column. {tens_a} "
                        f"minus {tens_b} gives {tens_diff} in the tens "
                        f"column. The answer is {answer}."
                    ),
                ])

