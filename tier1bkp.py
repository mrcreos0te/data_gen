"""
Tier 1 operations — single-step reasoning.

Classes:
    BasicAddition      : 2-4 digit addition
    BasicSubtraction   : 2-4 digit subtraction
    BasicMultiplication: 2-3 digit multiplication (with partial-product prose)
    BasicDivision      : integer division, both exact and with remainder
    SimpleComparison   : identify the greater of two numbers
"""

import random
from typing import Any

import templates.phrases as P
from operations.base import Operation


# ─────────────────────────────────────────────────────────────────────────────
class BasicAddition(Operation):
    """Generates addition problems using two 2-to-4-digit numbers.

    Every style includes at least one intermediate reasoning step.
    No template simply states "X plus Y is Z" without showing
    some form of work, verification, or method.
    """

    difficulty = 1

    def generate(self) -> dict[str, Any]:
        a = random.randint(10, 9_999)
        b = random.randint(10, 9_999)
        answer = a + b
        style = random.randint(1, 10)
        text = self._prose(style, a, b, answer)
        return {"text": text, "answer": answer, "params": {"a": a, "b": b}}

    def verify(self, result: dict[str, Any]) -> bool:
        p = result["params"]
        return p["a"] + p["b"] == result["answer"]

    def _prose(self, style: int, a: int, b: int, answer: int) -> str:

        # Useful for several styles
        if b >= a:
            big, small = b, a
        else:
            big, small = a, b

        # --- Style 1: Direct statement with verification step ---
        if style == 1:
            return random.choice([
                (
                    f"The sum of {a} and {b} is found by straightforward "
                    f"addition. Adding {a} and {b} together gives {answer}. "
                    f"We can confirm: {answer} minus {a} returns {b}."
                ),
                (
                    f"Adding {a} to {b}: the two values combine to give "
                    f"{answer}. As a check, {answer} minus {b} gives "
                    f"back {a}."
                ),
                (
                    f"The result of adding {a} and {b} is {answer}. "
                    f"This follows from summing their digits column by "
                    f"column, carrying where necessary."
                ),
                (
                    f"We are asked to find the sum of {a} and {b}. "
                    f"Carrying out the addition, we obtain {answer}. "
                    f"Subtracting {b} from {answer} returns {a}, "
                    f"confirming the result."
                ),
            ])

        # --- Style 2: Opening phrase with mini-decomposition ---
        elif style == 2:
            # Instead of a generic opening + bare result, show a quick split
            a_round = round(a, -1)
            a_adj = a - a_round
            if a_adj == 0:
                return (
                    f"Since {a} is a round number, adding it to {b} is "
                    f"direct: {a} plus {b} equals {answer}. Verification: "
                    f"{answer} minus {a} is {b}."
                )
            if a_adj > 0:
                return random.choice([
                    (
                        f"To add {a} and {b}, note that {a} is close to "
                        f"{a_round}. Adding {a_round} to {b} gives "
                        f"{a_round + b}, then adding the remaining "
                        f"{a_adj} brings us to {answer}."
                    ),
                    (
                        f"A convenient approach: {a} is {a_round} plus "
                        f"{a_adj}. First, {a_round} plus {b} equals "
                        f"{a_round + b}. Then {a_round + b} plus {a_adj} "
                        f"gives {answer}."
                    ),
                    (
                        f"We compute {a} plus {b} by rounding {a} to "
                        f"{a_round} first. {a_round} plus {b} is "
                        f"{a_round + b}. Adding back the {a_adj} we "
                        f"set aside, the total is {answer}."
                    ),
                ])
            else:
                # a_adj < 0 means a rounded up
                abs_adj = abs(a_adj)
                return random.choice([
                    (
                        f"To add {a} and {b}, round {a} up to {a_round}. "
                        f"{a_round} plus {b} is {a_round + b}. Since we "
                        f"added {abs_adj} too many, subtract {abs_adj} to "
                        f"get the exact sum: {answer}."
                    ),
                    (
                        f"Rounding {a} up to {a_round} gives {a_round} "
                        f"plus {b} equals {a_round + b}. Correcting by "
                        f"subtracting the overshoot of {abs_adj}, the "
                        f"true sum is {answer}."
                    ),
                ])

        # --- Style 3: Passive / formal with verification ---
        elif style == 3:
            return random.choice([
                (
                    f"When {a} and {b} are combined by addition, the "
                    f"total comes to {answer}. This can be verified: "
                    f"{answer} minus {b} equals {a}."
                ),
                (
                    f"{a} and {b}, taken together, amount to {answer}. "
                    f"Reversing the operation, {answer} minus {a} "
                    f"returns {b}, as expected."
                ),
                (
                    f"If {a} is combined with {b} through addition, a "
                    f"sum of {answer} is obtained. Confirmation: "
                    f"{answer} minus {a} yields {b}."
                ),
                (
                    f"The addition of {a} to {b} produces {answer}. "
                    f"We confirm by noting that {answer} minus {b} "
                    f"recovers {a}."
                ),
            ])

        # --- Style 4: Interrogative with explicit work ---
        elif style == 4:
            return random.choice([
                (
                    f"What is {a} plus {b}? We add the two numbers "
                    f"and obtain {answer}. Check: {answer} minus {a} "
                    f"is {b}."
                ),
                (
                    f"How much is {a} added to {b}? Performing the "
                    f"calculation column by column, the answer is "
                    f"{answer}. Indeed, {answer} minus {b} gives {a}."
                ),
                (
                    f"If we add {a} and {b}, what do we get? Starting "
                    f"from {big} and increasing by {small}, we reach "
                    f"{answer}."
                ),
                (
                    f"What total do we reach by combining {a} and {b}? "
                    f"Adding them gives {answer}. To verify, {answer} "
                    f"minus {b} returns {a}."
                ),
            ])

        # --- Style 5: Hypothetical with decomposition ---
        elif style == 5:
            magnitude = 10 ** (len(str(small)) - 1)
            leading = (small // magnitude) * magnitude
            remainder = small - leading

            if remainder == 0:
                return random.choice([
                    (
                        f"Suppose we are given {a} and {b} and asked for "
                        f"their sum. Since {small} is a round number, we "
                        f"add it to {big} directly: {big} plus {small} "
                        f"equals {answer}."
                    ),
                    (
                        f"Given two numbers, {a} and {b}, we wish to know "
                        f"their total. {small} is conveniently round, so "
                        f"{big} plus {small} gives {answer} at once."
                    ),
                ])
            return random.choice([
                (
                    f"Suppose we are given {a} and {b} and asked for "
                    f"their sum. Breaking {small} into {leading} and "
                    f"{remainder}: {big} plus {leading} is {big + leading}, "
                    f"plus {remainder} more gives {answer}."
                ),
                (
                    f"Imagine two quantities, {a} and {b}, that must be "
                    f"combined. We split {small} into {leading} and "
                    f"{remainder}. First, {big} plus {leading} equals "
                    f"{big + leading}. Adding {remainder} yields {answer}."
                ),
                (
                    f"Given two numbers, {a} and {b}, we wish to know "
                    f"their total. Decomposing {small} as {leading} plus "
                    f"{remainder}, we compute {big} plus {leading} equals "
                    f"{big + leading}, then add {remainder} to get {answer}."
                ),
                (
                    f"Suppose a first value of {a} and a second of {b} "
                    f"must be added. Taking {small} as {leading} plus "
                    f"{remainder}: {big} plus {leading} is {big + leading}, "
                    f"and {big + leading} plus {remainder} is {answer}."
                ),
            ])

        # --- Style 6: Decomposition / place-value reasoning ---
        elif style == 6:
            magnitude = 10 ** (len(str(small)) - 1)
            leading = (small // magnitude) * magnitude
            remainder = small - leading

            if remainder == 0:
                return (
                    f"To add {a} and {b}, note that {small} is a round "
                    f"number. Starting from {big} and advancing by "
                    f"{small} gives {answer}. Verification: {answer} "
                    f"minus {small} returns {big}."
                )
            return random.choice([
                (
                    f"To add {a} and {b}, we can break {small} into "
                    f"{leading} and {remainder}. First, {big} plus "
                    f"{leading} equals {big + leading}. Then, "
                    f"{big + leading} plus {remainder} gives {answer}."
                ),
                (
                    f"We split the addition of {a} and {b} into easier "
                    f"parts. Taking {small} as {leading} plus {remainder}, "
                    f"we first add {leading} to {big} to get "
                    f"{big + leading}, then add the remaining {remainder} "
                    f"to reach {answer}."
                ),
                (
                    f"Adding {a} and {b} step by step: we decompose "
                    f"{small} into {leading} and {remainder}. Adding "
                    f"{leading} to {big} gives {big + leading}. Adding "
                    f"{remainder} more brings the total to {answer}."
                ),
                (
                    f"We can view {small} as a combination of {leading} "
                    f"and {remainder}. First, we increase {big} by "
                    f"{leading} to reach {big + leading}, then we "
                    f"incorporate the last {remainder} to arrive "
                    f"at {answer}."
                ),
                (
                    f"To simplify the sum of {a} and {b}, we first "
                    f"bridge the gap using the largest part of {small}, "
                    f"which is {leading}. {big} plus {leading} is "
                    f"{big + leading}. Adding the left-over {remainder} "
                    f"completes the calculation at {answer}."
                ),
                (
                    f"Instead of adding {small} all at once, we use "
                    f"{leading} as an intermediate step. Starting at "
                    f"{big}, we add {leading} to get {big + leading}, "
                    f"then we add the final {remainder} to find the "
                    f"total of {answer}."
                ),
                (
                    f"A quick way to find {a} + {b} is to split {small} "
                    f"into {leading} and {remainder}. Adding {leading} "
                    f"to {big} is a simple step to {big + leading}, "
                    f"and adding {remainder} more leads directly "
                    f"to {answer}."
                ),
            ])

        # --- Style 7: Rounding / estimation then exact ---
        elif style == 7:
            a_round = round(a, -1)
            b_round = round(b, -1)
            estimate = a_round + b_round

            return random.choice([
                (
                    f"A rough estimate of {a} plus {b}: rounding to the "
                    f"nearest ten gives {a_round} and {b_round}, whose "
                    f"sum is {estimate}. The exact sum is {answer}, "
                    f"which is "
                    f"{'close to' if abs(answer - estimate) <= 10 else 'near'} "
                    f"our estimate."
                ),
                (
                    f"Before computing {a} plus {b} exactly, we can "
                    f"estimate. {a} is approximately {a_round}, and {b} "
                    f"is approximately {b_round}, giving a rough total "
                    f"of {estimate}. The precise answer is {answer}."
                ),
                (
                    f"Estimating first: {a} rounds to {a_round} and {b} "
                    f"rounds to {b_round}, so the sum is roughly "
                    f"{estimate}. Computing exactly, {a} plus {b} "
                    f"equals {answer}."
                ),
            ])

        # --- Style 8: Result-first, then verification by subtraction ---
        elif style == 8:
            return random.choice([
                (
                    f"The sum of {a} and {b} is {answer}. This is "
                    f"confirmed by subtracting {a} from {answer}, "
                    f"which gives {b}."
                ),
                (
                    f"{a} plus {b} equals {answer}. We can verify: "
                    f"subtracting {a} from {answer} gives {b}, "
                    f"confirming the result."
                ),
                (
                    f"The answer to {a} plus {b} is {answer}. To check, "
                    f"note that {answer} minus {b} returns us to {a}."
                ),
                (
                    f"{answer} is the total when {a} and {b} are added. "
                    f"Indeed, {answer} minus {a} gives back {b}, "
                    f"as expected."
                ),
            ])

        # --- Style 9: Contextual with explicit addition shown ---
        elif style == 9:
            contexts = [
                (
                    f"A shelf holds {a} books on one side and {b} on the "
                    f"other. The total is {a} plus {b}, which gives "
                    f"{answer} books. Check: {answer} minus {a} is {b}."
                ),
                (
                    f"A warehouse receives two shipments: one containing "
                    f"{a} units and another containing {b} units. The "
                    f"combined inventory is {a} plus {b}, which equals "
                    f"{answer} units."
                ),
                (
                    f"Two measured distances of {a} metres and {b} metres "
                    f"are laid end to end. Adding them: {a} plus {b} "
                    f"equals {answer} metres in total."
                ),
                (
                    f"In a collection, {a} items were counted on the "
                    f"first day and {b} on the second. The total across "
                    f"both days is {a} plus {b}, giving {answer} items."
                ),
                (
                    f"One container holds {a} litres and another holds "
                    f"{b} litres. Pouring both into a single vessel: "
                    f"{a} plus {b} gives {answer} litres. Subtracting "
                    f"{a} from {answer} confirms the second amount, {b}."
                ),
            ]
            return random.choice(contexts)

        # --- Style 10: Column-by-column (ones, tens, hundreds) ---
        else:
            # For numbers > 999, use decomposition instead of claiming
            # column-by-column without showing columns
            if a > 999 or b > 999:
                magnitude = 10 ** (len(str(small)) - 1)
                leading = (small // magnitude) * magnitude
                remainder = small - leading
                if remainder == 0:
                    return (
                        f"Adding {a} and {b}: since {small} is a round "
                        f"number, we add it to {big} directly to get "
                        f"{answer}. Verification: {answer} minus {big} "
                        f"equals {small}."
                    )
                return (
                    f"To add {a} and {b}, we split {small} into "
                    f"{leading} and {remainder}. First, {big} plus "
                    f"{leading} gives {big + leading}. Then "
                    f"{big + leading} plus {remainder} gives {answer}."
                )

            ones_a, ones_b = a % 10, b % 10
            ones_sum = ones_a + ones_b
            carry = ones_sum // 10
            ones_digit = ones_sum % 10

            tens_a, tens_b = (a // 10) % 10, (b // 10) % 10
            tens_sum = tens_a + tens_b + carry

            if carry > 0:
                return random.choice([
                    (
                        f"Adding {a} and {b} column by column: in the "
                        f"ones column, {ones_a} plus {ones_b} is "
                        f"{ones_sum}, so we write {ones_digit} and carry "
                        f"{carry}. In the tens column, {tens_a} plus "
                        f"{tens_b} plus the carried {carry} gives "
                        f"{tens_sum}. Continuing leftward as needed, "
                        f"the final result is {answer}."
                    ),
                    (
                        f"Working through {a} plus {b} digit by digit: "
                        f"the ones place gives {ones_a} plus {ones_b} "
                        f"equals {ones_sum}, writing {ones_digit} and "
                        f"carrying {carry}. Moving to the tens, {tens_a} "
                        f"plus {tens_b} plus {carry} equals {tens_sum}. "
                        f"Proceeding through any remaining columns, "
                        f"we arrive at {answer}."
                    ),
                ])
            else:
                return random.choice([
                    (
                        f"Adding {a} and {b} column by column: in the "
                        f"ones column, {ones_a} plus {ones_b} is "
                        f"{ones_sum} with nothing to carry. In the tens "
                        f"column, {tens_a} plus {tens_b} gives {tens_sum}. "
                        f"The complete sum is {answer}."
                    ),
                    (
                        f"We add {a} to {b} starting from the rightmost "
                        f"digit. {ones_a} and {ones_b} make {ones_sum}, "
                        f"no carry needed. In the tens place, {tens_a} "
                        f"and {tens_b} make {tens_sum}. The total "
                        f"is {answer}."
                    ),
                ])


# ─────────────────────────────────────────────────────────────────────────────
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


# ─────────────────────────────────────────────────────────────────────────────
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


# ─────────────────────────────────────────────────────────────────────────────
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


# ─────────────────────────────────────────────────────────────────────────────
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
