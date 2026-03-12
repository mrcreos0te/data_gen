"""
BasicAddition operation.
"""

import random
from typing import Any

import templates.phrases as P
from operations.base import Operation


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
                # --- New Variations ---
                (
                    f"Combining {a} and {b} results in {answer}. We can "
                    f"verify this by observing that the difference between "
                    f"{answer} and {a} is exactly {b}."
                ),
                (
                    f"The total of {a} plus {b} is {answer}. A quick consistency "
                    f"check shows that {answer} less {b} leaves {a}."
                ),
                (
                    f"An evaluation of {a} plus {b} yields {answer}. Proof of "
                    f"correctness is found in the inverse operation: "
                    f"{answer} minus {a} equals {b}."
                ),
                (
                    f"Starting with {a} and increasing it by {b} brings us to "
                    f"{answer}. Subtracting the original {b} from this total "
                    f"returns {a}, as expected."
                ),
                (
                    f"The aggregate of {a} and {b} is {answer}. To ensure "
                    f"accuracy, note that subtracting {a} from {answer} "
                    f"perfectly recovers {b}."
                ),
                (
                    f"The operation {a} + {b} produces {answer}. This is "
                    f"logically consistent with the subtraction "
                    f"{answer} - {b} = {a}."
                ),
            ])

        # --- Style 2: Opening phrase with mini-decomposition ---
        elif style == 2:
            # Instead of a generic opening + bare result, show a quick split
            a_round = round(a, -1)
            a_adj = a - a_round
            if a_adj == 0:
                return random.choice([
                    (
                        f"Since {a} is a round number, adding it to {b} is "
                        f"direct: {a} plus {b} equals {answer}. Verification: "
                        f"{answer} minus {a} is {b}."
                    ),
                    (
                        f"Because {a} ends in zero, the addition to {b} is "
                        f"straightforward, yielding {answer}. We can check "
                        f"this by noting that {answer} less {a} returns {b}."
                    ),
                    (
                        f"The value {a} is a multiple of ten, making the sum "
                        f"with {b} simple to calculate as {answer}. As a "
                        f"test, subtracting {a} from {answer} gives {b}."
                    )
                ])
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
                    (
                        f"Consider {a} as {a_round} and {a_adj} separately. "
                        f"Summing {a_round} with {b} yields {a_round + b}, "
                        f"and appending the extra {a_adj} completes the "
                        f"calculation at {answer}."
                    ),
                    (
                        f"Breaking {a} into {a_round} and {a_adj} simplifies "
                        f"the process. {a_round} added to {b} is {a_round + b}; "
                        f"the final step of adding {a_adj} results in {answer}."
                    )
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
                    (
                        f"Notice that {a} is just {abs_adj} shy of {a_round}. "
                        f"Adding {a_round} to {b} results in {a_round + b}, "
                        f"and decreasing this by {abs_adj} yields {answer}."
                    ),
                    (
                        f"We can estimate {a} plus {b} using {a_round}. "
                        f"The sum {a_round} + {b} is {a_round + b}. Adjusting "
                        f"downward by {abs_adj} to account for the rounding "
                        f"leads to the final result of {answer}."
                    ),
                    (
                        f"It is easier to add {a_round} to {b}, which totals "
                        f"{a_round + b}. Since {a} is {abs_adj} less than "
                        f"{a_round}, we subtract that difference to reach {answer}."
                    )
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
                # --- New Variations ---
                (
                    f"An aggregate sum of {answer} is reached when {a} and {b} "
                    f"are added. This result is substantiated by the fact "
                    f"that {answer} less {a} is {b}."
                ),
                (
                    f"The summation of {a} and {b} yields a final value of "
                    f"{answer}. To validate, observe that subtracting {b} "
                    f"from {answer} results in {a}."
                ),
                (
                    f"Upon adding {a} to {b}, the resulting total is {answer}. "
                    f"Accuracy is demonstrated by reversing the calculation: "
                    f"{answer} minus {a} returns {b}."
                ),
                (
                    f"The total derived from {a} and {b} via addition is "
                    f"{answer}. This is corroborated by the inverse "
                    f"relationship, where {answer} minus {b} equals {a}."
                ),
                (
                    f"A result of {answer} is produced when {a} and {b} are "
                    f"summed. We may verify this outcome by noting that the "
                    f"difference between {answer} and {a} is {b}."
                ),
                (
                    f"The operation of adding {a} and {b} results in {answer}. "
                    f"Verification is achieved by acknowledging that "
                    f"{answer} minus {b} successfully recovers {a}."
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
                # --- New Variations ---
                (
                    f"Suppose we add {a} to {b}; what is the result? The "
                    f"two values sum to {answer}. We can prove this by "
                    f"showing that {answer} minus {a} equals {b}."
                ),
                (
                    f"How do {a} and {b} combine through addition? The "
                    f"process yields {answer}. Starting with the larger "
                    f"value {big} and adding {small} confirms the total."
                ),
                (
                    f"Can we determine the sum of {a} and {b}? By "
                    f"aggregating the two, we arrive at {answer}. A check "
                    f"via subtraction: {answer} - {b} = {a}."
                ),
                (
                    f"If {a} is increased by {b}, what is the new value? "
                    f"The addition produces {answer}. Reversing this, "
                    f"{answer} less {a} returns the original {b}."
                ),
                (
                    f"What is the outcome of adding {a} and {b}? The "
                    f"calculation results in {answer}. This is verified by "
                    f"the fact that {answer} and {b} have a difference of {a}."
                ),
                (
                    f"If we sum {a} and {b}, what is the final amount? "
                    f"The total is {answer}. We can substantiate this "
                    f"by noting that {answer} minus {small} leaves {big}."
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
                # --- New Variations ---
                (
                    f"If we are tasked with summing {a} and {b}, we might "
                    f"partition {small} into {leading} and {remainder}. "
                    f"Increasing {big} by {leading} gives {big + leading}, "
                    f"and further increasing by {remainder} results in {answer}."
                ),
                (
                    f"Consider the addition of {a} and {b}. By treating {small} "
                    f"as the sum of {leading} and {remainder}, we can calculate "
                    f"{big} + {leading} = {big + leading}. The final "
                    f"addition of {remainder} brings the total to {answer}."
                ),
                (
                    f"To find the aggregate of {a} and {b}, let us view {small} "
                    f"as {leading} combined with {remainder}. Adding {leading} "
                    f"to {big} produces {big + leading}, and the remaining "
                    f"{remainder} pushes the sum to {answer}."
                ),
                (
                    f"Let's assume we need the total of {a} and {b}. We can "
                    f"simplify this by breaking {small} into {leading} and "
                    f"{remainder}. {big} plus {leading} yields {big + leading}, "
                    f"which, when added to {remainder}, totals {answer}."
                ),
                (
                    f"When faced with {a} + {b}, we can decompose the smaller "
                    f"value {small} into {leading} and {remainder}. Summing "
                    f"{big} and {leading} gives {big + leading}; adding the "
                    f"rest ({remainder}) completes the result at {answer}."
                )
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

