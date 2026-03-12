"""
ExponentiationRoots operation.
"""

import math
import random
from typing import Any

from operations.base import Operation


class ExponentiationRoots(Operation):
    """
    Integer exponentiation and perfect-square roots.

    Problem types:
        0 — compute base to the power exponent
        1 — find the square root of a perfect square

    Every style shows intermediate reasoning — no bare statements.
    Higher-power exponentiation shows step-by-step intermediate
    products rather than just listing factors.
    """

    difficulty = 2

    _PERFECT_SQUARES = [n * n for n in range(2, 31)]  # 4 to 900

    def generate(self) -> dict[str, Any]:
        ptype = random.randint(0, 1)
        if ptype == 0:
            base = random.randint(2, 30)
            exp = random.randint(2, 4)
            result = base ** exp
            while result > 999_999:
                base = random.randint(2, 15)
                exp = random.randint(2, 3)
                result = base ** exp
            answer: Any = result
            if exp == 2:
                style = random.randint(1, 8)
            else:
                style = random.randint(1, 8)
            text = self._prose_exp(style, base, exp, result)
            return {
                "text": text,
                "answer": answer,
                "params": {"ptype": 0, "base": base, "exp": exp, "result": result},
            }
        else:
            sq = random.choice(self._PERFECT_SQUARES)
            root = int(math.isqrt(sq))
            answer = root
            style = random.randint(1, 8)
            text = self._prose_sqrt(style, sq, root)
            return {
                "text": text,
                "answer": answer,
                "params": {"ptype": 1, "sq": sq, "root": root},
            }

    def verify(self, result: dict[str, Any]) -> bool:
        p = result["params"]
        if p["ptype"] == 0:
            return p["base"] ** p["exp"] == result["answer"]
        return p["root"] * p["root"] == p["sq"] and p["root"] == result["answer"]

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    @staticmethod
    def _exp_word(exp: int) -> str:
        return {2: "squared", 3: "cubed", 4: "to the fourth power"}.get(
            exp, f"to the power {exp}"
        )

    @staticmethod
    def _exp_desc(exp: int) -> str:
        return {2: "twice", 3: "three times", 4: "four times"}.get(
            exp, f"{exp} times"
        )

    @staticmethod
    def _ordinal(n: int) -> str:
        return {1: "first", 2: "second", 3: "third", 4: "fourth"}.get(
            n, f"{n}th"
        )

    # ------------------------------------------------------------------
    # Exponentiation prose
    # ------------------------------------------------------------------

    def _prose_exp(self, style: int, base: int, exp: int, result: int) -> str:
        if exp == 2:
            return self._prose_square(style, base, result)
        return self._prose_higher(style, base, exp, result)

    def _prose_square(self, style: int, base: int, result: int) -> str:
        root = base  # for verification language

        # --- Style 1: Direct with verification ---
        if style == 1:
            return random.choice([
                (
                    f"{base} squared is {base} times {base}, which "
                    f"equals {result}. To verify, the square root of "
                    f"{result} is {base}."
                ),
                (
                    f"Computing {base} squared: {base} times {base} "
                    f"gives {result}. Check: {result} divided by {base} "
                    f"returns {base}."
                ),
                (
                    f"The product of {base} and {base} is {result}. "
                    f"This confirms that {base} squared equals {result}."
                ),
            ])

        # --- Style 2: Procedural ---
        elif style == 2:
            return random.choice([
                (
                    f"To compute {base} to the second power, we "
                    f"multiply {base} by itself: {base} times {base} "
                    f"is {result}. Verification: the square root of "
                    f"{result} is {base}."
                ),
                (
                    f"We wish to find {base} squared. Multiplying {base} "
                    f"by itself gives {result}. Indeed, {result} divided "
                    f"by {base} returns {base}."
                ),
            ])

        # --- Style 3: Result-first ---
        elif style == 3:
            return random.choice([
                (
                    f"The square of {base} is {result}. This is found "
                    f"by multiplying {base} by itself: {base} times "
                    f"{base} equals {result}."
                ),
                (
                    f"{base} squared equals {result}. We confirm: "
                    f"{base} times {base} is indeed {result}."
                ),
            ])

        # --- Style 4: Interrogative ---
        elif style == 4:
            return random.choice([
                (
                    f"What is {base} raised to the power 2? Squaring "
                    f"{base} gives {base} times {base}, which is "
                    f"{result}."
                ),
                (
                    f"How much is {base} squared? We compute {base} "
                    f"times {base} and obtain {result}."
                ),
            ])

        # --- Style 5: Decomposition (a+b)^2 or (a*b)^2 ---
        elif style == 5:
            # Try to decompose base into a round part + remainder
            if base >= 10:
                a = (base // 10) * 10
                b = base - a
                if b > 0:
                    # (a+b)^2 = a^2 + 2ab + b^2
                    a2 = a * a
                    ab2 = 2 * a * b
                    b2 = b * b
                    return random.choice([
                        (
                            f"To square {base}, write it as {a} plus {b}. "
                            f"Then {base} squared equals {a} squared plus "
                            f"2 times {a} times {b} plus {b} squared. "
                            f"That is {a2} plus {ab2} plus {b2}, which "
                            f"sums to {result}."
                        ),
                        (
                            f"Using the identity (a + b) squared = a squared "
                            f"+ 2ab + b squared: {base} = {a} + {b}, so "
                            f"{base} squared = {a2} + {ab2} + {b2} = "
                            f"{result}."
                        ),
                    ])
            # Fallback for small or round bases
            return (
                f"{base} squared: {base} times {base} equals {result}. "
                f"We can verify by noting that the square root of "
                f"{result} is {base}."
            )

        # --- Style 6: Doubling approach for squaring ---
        elif style == 6:
            half = base * (base // 2)
            if base % 2 == 0:
                half_b = base // 2
                return random.choice([
                    (
                        f"To compute {base} squared, note that {base} "
                        f"is twice {half_b}. So {base} squared equals "
                        f"4 times {half_b} squared. {half_b} squared is "
                        f"{half_b * half_b}, and 4 times "
                        f"{half_b * half_b} is {result}."
                    ),
                    (
                        f"{base} squared: since {base} = 2 times "
                        f"{half_b}, we get {base} squared = 4 times "
                        f"{half_b} squared = 4 times {half_b * half_b} "
                        f"= {result}."
                    ),
                ])
            else:
                # Odd base: use (n-1)*n + n = n^2 via n*(n-1) + n
                prev = base - 1
                prev_prod = prev * base
                return (
                    f"To compute {base} squared, note that {base} "
                    f"times {prev} is {prev_prod}. Adding one more "
                    f"copy of {base} gives {prev_prod} plus {base} "
                    f"equals {result}."
                )

        # --- Style 7: Contextual ---
        elif style == 7:
            contexts = [
                (
                    f"A square garden has sides of {base} metres. Its "
                    f"area is {base} times {base}, which equals "
                    f"{result} square metres."
                ),
                (
                    f"A grid of {base} rows and {base} columns contains "
                    f"{base} times {base} equals {result} cells."
                ),
                (
                    f"If {base} teams each play {base} matches, the "
                    f"total number of matches is {base} times {base}, "
                    f"giving {result}."
                ),
            ]
            return random.choice(contexts)

        # --- Style 8: Nearby square comparison ---
        else:
            prev = base - 1
            prev_sq = prev * prev
            diff = result - prev_sq
            return random.choice([
                (
                    f"We know {prev} squared is {prev_sq}. To find "
                    f"{base} squared, add {prev} plus {base} to "
                    f"{prev_sq}: {prev_sq} plus {diff} equals {result}. "
                    f"This uses the identity n squared = (n-1) squared "
                    f"+ 2n - 1."
                ),
                (
                    f"Since {prev} squared is {prev_sq}, and the "
                    f"difference between consecutive squares is "
                    f"{prev} plus {base} = {diff}, we get {base} "
                    f"squared = {prev_sq} plus {diff} = {result}."
                ),
            ])

    def _prose_higher(self, style: int, base: int, exp: int, result: int) -> str:
        word = self._exp_word(exp)
        desc = self._exp_desc(exp)

        # Pre-compute intermediate products for step-by-step styles
        intermediates = []
        running = base
        for i in range(1, exp):
            running *= base
            intermediates.append(running)
        # intermediates[0] = base^2, intermediates[1] = base^3, etc.

        factors = [str(base)] * exp
        prod_str = " times ".join(factors)

        # --- Style 1: Step-by-step intermediate products ---
        if style == 1:
            steps = []
            prev = base
            for i, inter in enumerate(intermediates):
                steps.append(
                    f"{prev} times {base} gives {inter}"
                )
                prev = inter
            chain = ". ".join(steps)
            return random.choice([
                (
                    f"Computing {base} {word} step by step: {chain}. "
                    f"The final result is {result}."
                ),
                (
                    f"To find {base} raised to the power {exp}, we "
                    f"multiply repeatedly. {chain}. Therefore {base} "
                    f"to the power {exp} is {result}."
                ),
            ])

        # --- Style 2: Factors listed, then step chain ---
        elif style == 2:
            steps = []
            prev = base
            for inter in intermediates:
                steps.append(f"{prev} times {base} is {inter}")
                prev = inter
            chain = "; ".join(steps)
            return random.choice([
                (
                    f"{base} {word} means {prod_str}. Working through: "
                    f"{chain}. The result is {result}."
                ),
                (
                    f"We evaluate {prod_str}. Step by step: {chain}. "
                    f"So {base} to the power {exp} equals {result}."
                ),
            ])

        # --- Style 3: Building up from the square ---
        elif style == 3:
            sq = base * base
            if exp == 3:
                return random.choice([
                    (
                        f"First, {base} squared is {sq}. Then {base} "
                        f"cubed is {sq} times {base}, which gives "
                        f"{result}."
                    ),
                    (
                        f"We know {base} times {base} is {sq}. "
                        f"Multiplying once more by {base}: {sq} times "
                        f"{base} equals {result}. So {base} cubed "
                        f"is {result}."
                    ),
                ])
            else:  # exp == 4
                cube = base * base * base
                return random.choice([
                    (
                        f"Starting from {base} squared = {sq}, we "
                        f"compute {base} cubed = {sq} times {base} = "
                        f"{cube}. Finally, {base} to the fourth = "
                        f"{cube} times {base} = {result}."
                    ),
                    (
                        f"{base} to the fourth can be seen as ({base} "
                        f"squared) squared. {base} squared is {sq}, and "
                        f"{sq} squared is {sq} times {sq} equals "
                        f"{result}."
                    ),
                ])

        # --- Style 4: Interrogative with steps ---
        elif style == 4:
            steps = []
            prev = base
            for inter in intermediates:
                steps.append(f"{prev} times {base} = {inter}")
                prev = inter
            chain = ", then ".join(steps)
            return random.choice([
                (
                    f"What is {base} to the power {exp}? We compute: "
                    f"{chain}. The answer is {result}."
                ),
                (
                    f"How much is {base} raised to the {exp}th power? "
                    f"Multiplying step by step: {chain}. The result "
                    f"is {result}."
                ),
            ])

        # --- Style 5: Result-first with step verification ---
        elif style == 5:
            steps = []
            prev = base
            for inter in intermediates:
                steps.append(f"{prev} times {base} is {inter}")
                prev = inter
            chain = "; ".join(steps)
            return random.choice([
                (
                    f"The value of {base} {word} is {result}. To "
                    f"confirm: {chain}. The final product matches."
                ),
                (
                    f"{base} to the power {exp} equals {result}. "
                    f"Verification: {chain}, reaching {result}."
                ),
            ])

        # --- Style 6: Factored approach (for exp=4 use square-of-square) ---
        elif style == 6:
            if exp == 4:
                sq = base * base
                return random.choice([
                    (
                        f"{base} to the fourth power equals ({base} "
                        f"squared) squared. {base} squared is {sq}. "
                        f"{sq} squared is {sq} times {sq}, which "
                        f"equals {result}."
                    ),
                    (
                        f"A shortcut for {base} to the fourth: first "
                        f"square {base} to get {sq}, then square "
                        f"that result. {sq} times {sq} equals {result}."
                    ),
                ])
            elif exp == 3:
                sq = base * base
                return random.choice([
                    (
                        f"To compute {base} cubed, first find {base} "
                        f"squared, which is {sq}. Then multiply by "
                        f"{base} once more: {sq} times {base} equals "
                        f"{result}."
                    ),
                    (
                        f"{base} cubed = {base} squared times {base} = "
                        f"{sq} times {base} = {result}."
                    ),
                ])
            else:
                steps = []
                prev = base
                for inter in intermediates:
                    steps.append(f"{prev} times {base} = {inter}")
                    prev = inter
                chain = "; ".join(steps)
                return (
                    f"Computing {base} to the power {exp}: {chain}. "
                    f"The result is {result}."
                )

        # --- Style 7: Contextual ---
        elif style == 7:
            if exp == 3:
                contexts = [
                    (
                        f"A cube with sides of {base} centimetres has a "
                        f"volume of {base} times {base} times {base}. "
                        f"That is {base * base} times {base}, which "
                        f"equals {result} cubic centimetres."
                    ),
                    (
                        f"Imagine a box measuring {base} by {base} by "
                        f"{base}. Its volume is {base} cubed. First, "
                        f"{base} times {base} is {base * base}. Then "
                        f"{base * base} times {base} gives {result}."
                    ),
                ]
                return random.choice(contexts)
            elif exp == 4:
                sq = base * base
                return (
                    f"If a process doubles {exp} times starting from "
                    f"{base}, we compute {base} to the power {exp}. "
                    f"Step by step: {base} squared is {sq}, and {sq} "
                    f"squared is {result}."
                )
            else:
                return (
                    f"Raising {base} to the power {exp}: {prod_str} "
                    f"equals {result}. Check: starting from {base}, "
                    f"each multiplication by {base} gives "
                    f"{', '.join(str(i) for i in intermediates)}."
                )

        # --- Style 8: Comparison with nearby power ---
        else:
            prev_base = base - 1
            prev_result = prev_base ** exp
            diff = result - prev_result
            if exp == 3:
                sq = base * base
                return random.choice([
                    (
                        f"We know {prev_base} cubed is {prev_result}. "
                        f"{base} cubed is larger: {base} times {base} "
                        f"is {sq}, times {base} again is {result}. "
                        f"The difference is {diff}."
                    ),
                    (
                        f"For reference, {prev_base} cubed is "
                        f"{prev_result}. Computing {base} cubed: "
                        f"{base} times {base} gives {sq}, and {sq} "
                        f"times {base} gives {result}, which is "
                        f"{diff} more."
                    ),
                ])
            elif exp == 4:
                sq = base * base
                cube = base * base * base
                return random.choice([
                    (
                        f"For comparison, {prev_base} to the fourth is "
                        f"{prev_result}. Computing {base} to the fourth: "
                        f"{base} squared is {sq}, {sq} times {base} is "
                        f"{cube}, {cube} times {base} is {result}. "
                        f"That is {diff} more than {prev_result}."
                    ),
                    (
                        f"{prev_base} to the fourth is {prev_result}. "
                        f"{base} to the fourth is computed as "
                        f"({base} squared) squared = {sq} squared = "
                        f"{result}, exceeding {prev_result} by {diff}."
                    ),
                ])
            else:
                return (
                    f"Computing {base} to the power {exp}: "
                    f"{prod_str} equals {result}. For comparison, "
                    f"{prev_base} to the power {exp} is {prev_result}, "
                    f"a difference of {diff}."
                )

    # ------------------------------------------------------------------
    # Square root prose
    # ------------------------------------------------------------------

    def _prose_sqrt(self, style: int, sq: int, root: int) -> str:

        # --- Style 1: Recognition ---
        if style == 1:
            return random.choice([
                (
                    f"We wish to find the square root of {sq}. "
                    f"Since {root} times {root} equals {sq}, the "
                    f"square root of {sq} is {root}."
                ),
                (
                    f"The square root of {sq}: {root} times {root} "
                    f"is {sq}, so the answer is {root}."
                ),
                (
                    f"To find the square root of {sq}, we note that "
                    f"{root} multiplied by itself gives {sq}. "
                    f"Therefore the square root is {root}."
                ),
            ])

        # --- Style 2: Question framing ---
        elif style == 2:
            return random.choice([
                (
                    f"The square root of {sq}: we ask which number, "
                    f"when multiplied by itself, gives {sq}. The "
                    f"answer is {root}, because {root} squared "
                    f"is {sq}."
                ),
                (
                    f"What number times itself equals {sq}? Testing "
                    f"{root}: {root} times {root} is {sq}. So the "
                    f"square root of {sq} is {root}."
                ),
            ])

        # --- Style 3: Perfect square recognition ---
        elif style == 3:
            return random.choice([
                (
                    f"To find the square root of {sq}, we recognise "
                    f"that {sq} is a perfect square. {root} times "
                    f"{root} is {sq}, so the square root is {root}."
                ),
                (
                    f"{sq} is a perfect square because {root} times "
                    f"{root} equals {sq}. The square root of {sq} "
                    f"is therefore {root}."
                ),
            ])

        # --- Style 4: Bracketing / estimation ---
        elif style == 4:
            lo = root - 1
            hi = root + 1
            lo_sq = lo * lo
            hi_sq = hi * hi
            return random.choice([
                (
                    f"Estimating the square root of {sq}: {lo} squared "
                    f"is {lo_sq} (too small) and {hi} squared is "
                    f"{hi_sq} (too large). Testing {root}: {root} "
                    f"times {root} is {sq}. The square root is {root}."
                ),
                (
                    f"The square root of {sq} lies between {lo} and "
                    f"{hi}, since {lo} squared is {lo_sq} and {hi} "
                    f"squared is {hi_sq}. Checking {root}: {root} "
                    f"times {root} equals {sq} exactly. The answer "
                    f"is {root}."
                ),
            ])

        # --- Style 5: Factoring approach ---
        elif style == 5:
            # Try to factor sq in a useful way
            if root % 2 == 0:
                half_root = root // 2
                quarter_sq = half_root * half_root
                return random.choice([
                    (
                        f"To find the square root of {sq}, observe that "
                        f"{sq} equals 4 times {quarter_sq}. The square "
                        f"root of 4 is 2, and the square root of "
                        f"{quarter_sq} is {half_root}. So the square "
                        f"root of {sq} is 2 times {half_root}, which "
                        f"is {root}."
                    ),
                    (
                        f"{sq} can be written as 4 times {quarter_sq}. "
                        f"Taking square roots: the square root of 4 is "
                        f"2, and the square root of {quarter_sq} is "
                        f"{half_root}. Multiplying: 2 times {half_root} "
                        f"= {root}. The square root of {sq} is {root}."
                    ),
                ])
            elif root % 3 == 0:
                third_root = root // 3
                ninth_sq = third_root * third_root
                return (
                    f"To find the square root of {sq}, note that "
                    f"{sq} = 9 times {ninth_sq}. The square root of "
                    f"9 is 3 and the square root of {ninth_sq} is "
                    f"{third_root}. So the square root of {sq} is "
                    f"3 times {third_root} = {root}."
                )
            elif root % 5 == 0:
                fifth_root = root // 5
                twentyfifth_sq = fifth_root * fifth_root
                return (
                    f"Noting that {sq} = 25 times {twentyfifth_sq}: "
                    f"the square root of 25 is 5 and the square root "
                    f"of {twentyfifth_sq} is {fifth_root}. So the "
                    f"square root of {sq} is 5 times {fifth_root} "
                    f"= {root}."
                )
            else:
                return (
                    f"We test whether {root} is the square root of "
                    f"{sq}. Computing {root} times {root} gives {sq}. "
                    f"Confirmed: the square root of {sq} is {root}."
                )

        # --- Style 6: Result-first with verification ---
        elif style == 6:
            return random.choice([
                (
                    f"The square root of {sq} is {root}. Verification: "
                    f"{root} times {root} equals {sq}."
                ),
                (
                    f"The answer to the square root of {sq} is {root}. "
                    f"We confirm: {root} squared is {root} times "
                    f"{root}, which gives {sq}."
                ),
                (
                    f"We claim the square root of {sq} is {root}. "
                    f"Indeed, {root} times {root} = {sq}, so the "
                    f"claim holds."
                ),
            ])

        # --- Style 7: Contextual ---
        elif style == 7:
            contexts = [
                (
                    f"A square has an area of {sq} square metres. "
                    f"What is the length of each side? Since {root} "
                    f"times {root} equals {sq}, each side measures "
                    f"{root} metres."
                ),
                (
                    f"If {sq} tiles are arranged in a perfect square "
                    f"grid, how many tiles are on each side? The "
                    f"square root of {sq} is {root}, since {root} "
                    f"times {root} equals {sq}. So each side has "
                    f"{root} tiles."
                ),
                (
                    f"A square plot of land covers {sq} square metres. "
                    f"To find the side length, we need the square root "
                    f"of {sq}. Testing {root}: {root} times {root} is "
                    f"{sq}. Each side is {root} metres."
                ),
            ]
            return random.choice(contexts)

        # --- Style 8: Consecutive squares comparison ---
        else:
            prev = root - 1
            prev_sq = prev * prev
            nxt = root + 1
            nxt_sq = nxt * nxt
            return random.choice([
                (
                    f"We know {prev} squared is {prev_sq} and {nxt} "
                    f"squared is {nxt_sq}. Since {sq} falls exactly "
                    f"at {root} squared ({root} times {root} = {sq}), "
                    f"the square root of {sq} is {root}."
                ),
                (
                    f"The perfect squares near {sq} are {prev_sq} "
                    f"({prev} squared) and {nxt_sq} ({nxt} squared). "
                    f"{sq} itself is {root} squared, since {root} "
                    f"times {root} = {sq}. The square root is {root}."
                ),
            ])

