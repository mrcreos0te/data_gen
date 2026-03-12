"""
FractionArithmetic operation.
"""

import math
import random
from fractions import Fraction
from typing import Any

from operations.base import Operation


class FractionArithmetic(Operation):
    """
    Simple fraction arithmetic using fractions.Fraction for exact results.

    Operations: addition, subtraction, multiplication.
    Denominators are kept in the range 2-12.

    Every style shows intermediate reasoning. The "simplifies to X/Y"
    clause is suppressed when the fraction is already in simplest form.
    """

    difficulty = 2

    _DENOMS = [2, 3, 4, 5, 6, 8, 9, 10, 12]

    def generate(self) -> dict[str, Any]:
        op = random.choice(["add", "sub", "mul"])
        d1 = random.choice(self._DENOMS)
        d2 = random.choice(self._DENOMS)
        n1 = random.randint(1, d1 - 1)
        n2 = random.randint(1, d2 - 1)

        f1 = Fraction(n1, d1)
        f2 = Fraction(n2, d2)

        if op == "add":
            result_frac = f1 + f2
        elif op == "sub":
            if f1 < f2:
                f1, f2 = f2, f1
                n1, d1 = f1.numerator, f1.denominator
                n2, d2 = f2.numerator, f2.denominator
            result_frac = f1 - f2
        else:
            result_frac = f1 * f2

        answer_str = self._frac_str(result_frac)

        if op == "mul":
            style = random.randint(1, 8)
        else:
            style = random.randint(1, 8)

        text = self._prose(style, op, n1, d1, n2, d2, f1, f2, result_frac)
        return {
            "text": text,
            "answer": answer_str,
            "params": {
                "n1": n1, "d1": d1, "n2": n2, "d2": d2, "op": op,
                "result_num": result_frac.numerator,
                "result_den": result_frac.denominator,
            },
        }

    def verify(self, result: dict[str, Any]) -> bool:
        p = result["params"]
        f1 = Fraction(p["n1"], p["d1"])
        f2 = Fraction(p["n2"], p["d2"])
        ops = {"add": f1 + f2, "sub": f1 - f2, "mul": f1 * f2}
        expected = ops[p["op"]]
        return (
            expected.numerator == p["result_num"]
            and expected.denominator == p["result_den"]
        )

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    @staticmethod
    def _frac_str(f: Fraction) -> str:
        if f.denominator == 1:
            return str(f.numerator)
        return f"{f.numerator}/{f.denominator}"

    @staticmethod
    def _simplify_clause(raw_num: int, raw_den: int, ans: str) -> str:
        """Return a simplification phrase, or empty string if already simplified."""
        simplified = Fraction(raw_num, raw_den)
        if simplified.numerator == raw_num and simplified.denominator == raw_den:
            # Already in simplest form — no redundant "simplifies to itself"
            return ""
        if simplified.denominator == 1:
            return f", which simplifies to {simplified.numerator}"
        return f", which simplifies to {ans}"

    @staticmethod
    def _simplify_sentence(raw_num: int, raw_den: int, ans: str) -> str:
        """Return a full simplification sentence, or verification instead."""
        simplified = Fraction(raw_num, raw_den)
        if simplified.numerator == raw_num and simplified.denominator == raw_den:
            # Already simplified — offer verification instead
            g = math.gcd(raw_num, raw_den)
            return (
                f" Since the greatest common divisor of {raw_num} "
                f"and {raw_den} is {g}, the fraction is already "
                f"in simplest form."
            )
        g = math.gcd(raw_num, raw_den)
        return (
            f" Dividing numerator and denominator by their greatest "
            f"common divisor {g}: {raw_num} divided by {g} is "
            f"{simplified.numerator}, and {raw_den} divided by {g} "
            f"is {simplified.denominator}. The simplified result "
            f"is {ans}."
        )

    # ------------------------------------------------------------------
    # Router
    # ------------------------------------------------------------------

    def _prose(
        self, style: int, op: str, n1: int, d1: int, n2: int, d2: int,
        f1: Fraction, f2: Fraction, result: Fraction,
    ) -> str:
        if op == "add":
            return self._prose_add(style, n1, d1, n2, d2, result)
        elif op == "sub":
            return self._prose_sub(style, n1, d1, n2, d2, result)
        else:
            return self._prose_mul(style, n1, d1, n2, d2, result)

    # ------------------------------------------------------------------
    # Addition
    # ------------------------------------------------------------------

    def _prose_add(
        self, style: int, n1: int, d1: int, n2: int, d2: int,
        result: Fraction,
    ) -> str:
        s1 = f"{n1}/{d1}"
        s2 = f"{n2}/{d2}"
        ans = self._frac_str(result)
        lcd = math.lcm(d1, d2)
        m1 = lcd // d1
        m2 = lcd // d2
        en1 = n1 * m1
        en2 = n2 * m2
        raw_n = en1 + en2
        simp = self._simplify_clause(raw_n, lcd, ans)
        simp_sent = self._simplify_sentence(raw_n, lcd, ans)

        # --- Style 1: Full LCD method ---
        if style == 1:
            return random.choice([
                (
                    f"To add {s1} and {s2}, we first find a common "
                    f"denominator. The least common denominator of "
                    f"{d1} and {d2} is {lcd}. Converting: {s1} becomes "
                    f"{en1}/{lcd}, and {s2} becomes {en2}/{lcd}. "
                    f"Adding the numerators, {en1} plus {en2} gives "
                    f"{raw_n}/{lcd}{simp}."
                ),
                (
                    f"Adding {s1} and {s2}: the LCD of {d1} and {d2} "
                    f"is {lcd}. Rewriting: {en1}/{lcd} plus "
                    f"{en2}/{lcd}. The sum of the numerators is "
                    f"{raw_n}, giving {raw_n}/{lcd}{simp}."
                ),
            ])

        # --- Style 2: Step-by-step rewriting ---
        elif style == 2:
            return random.choice([
                (
                    f"The sum {s1} plus {s2} is computed as follows. "
                    f"We rewrite both fractions with denominator {lcd}: "
                    f"{en1}/{lcd} plus {en2}/{lcd}. The combined "
                    f"numerator is {raw_n}, so the sum is "
                    f"{raw_n}/{lcd}{simp}."
                ),
                (
                    f"To compute {s1} plus {s2}, convert to a shared "
                    f"denominator of {lcd}. {s1} becomes {en1}/{lcd} "
                    f"(multiply numerator and denominator by {m1}). "
                    f"{s2} becomes {en2}/{lcd} (multiply by {m2}). "
                    f"Adding: {en1} plus {en2} equals {raw_n}, over "
                    f"{lcd}{simp}."
                ),
            ])

        # --- Style 3: Interrogative ---
        elif style == 3:
            return random.choice([
                (
                    f"What is {s1} plus {s2}? Both fractions are "
                    f"expressed with a common denominator of {lcd}: "
                    f"{en1}/{lcd} and {en2}/{lcd}. Adding gives "
                    f"{raw_n}/{lcd}{simp}."
                ),
                (
                    f"How much is {s1} added to {s2}? Converting to "
                    f"denominator {lcd}: {en1}/{lcd} plus {en2}/{lcd} "
                    f"equals {raw_n}/{lcd}{simp}."
                ),
            ])

        # --- Style 4: Passive / formal ---
        elif style == 4:
            return random.choice([
                (
                    f"The fractions {s1} and {s2} are added by "
                    f"converting to denominator {lcd}, giving "
                    f"{en1}/{lcd} plus {en2}/{lcd}. The result "
                    f"{raw_n}/{lcd}{simp}."
                ),
                (
                    f"When {s1} and {s2} are combined, a common "
                    f"denominator of {lcd} is used. {en1}/{lcd} plus "
                    f"{en2}/{lcd} produces {raw_n}/{lcd}{simp}."
                ),
            ])

        # --- Style 5: Same denominator shortcut (when d1 == d2) ---
        elif style == 5:
            if d1 == d2:
                return random.choice([
                    (
                        f"Since {s1} and {s2} already share the "
                        f"denominator {d1}, we simply add the "
                        f"numerators: {n1} plus {n2} equals {raw_n}. "
                        f"The sum is {raw_n}/{d1}{simp}."
                    ),
                    (
                        f"{s1} and {s2} have the same denominator, "
                        f"{d1}. Adding numerators: {n1} plus {n2} "
                        f"gives {raw_n}. The result is "
                        f"{raw_n}/{d1}{simp}."
                    ),
                ])
            # Different denominators — fall through to LCD
            return (
                f"Adding {s1} and {s2} requires a common denominator. "
                f"The LCD of {d1} and {d2} is {lcd}. Converting gives "
                f"{en1}/{lcd} plus {en2}/{lcd} equals "
                f"{raw_n}/{lcd}{simp}."
            )

        # --- Style 6: Explicit simplification step ---
        elif style == 6:
            return (
                f"The sum {s1} plus {s2}: converting to denominator "
                f"{lcd} gives {en1}/{lcd} plus {en2}/{lcd} equals "
                f"{raw_n}/{lcd}.{simp_sent}"
            )

        # --- Style 7: Result-first with verification ---
        elif style == 7:
            return random.choice([
                (
                    f"The sum of {s1} and {s2} is {ans}. To verify: "
                    f"converting to denominator {lcd} gives "
                    f"{en1}/{lcd} plus {en2}/{lcd} equals "
                    f"{raw_n}/{lcd}{simp}."
                ),
                (
                    f"{s1} plus {s2} equals {ans}. Confirmation: "
                    f"with LCD {lcd}, the numerators {en1} and {en2} "
                    f"sum to {raw_n}, and {raw_n}/{lcd}{simp}."
                ),
            ])

        # --- Style 8: Cross-multiplication method ---
        else:
            cross_n = n1 * d2 + n2 * d1
            cross_d = d1 * d2
            return random.choice([
                (
                    f"To add {s1} and {s2}, we cross-multiply: the "
                    f"numerator is {n1} times {d2} plus {n2} times "
                    f"{d1}, which is {n1 * d2} plus {n2 * d1} equals "
                    f"{cross_n}. The denominator is {d1} times {d2} "
                    f"equals {cross_d}. So the sum is "
                    f"{cross_n}/{cross_d}"
                    f"{self._simplify_clause(cross_n, cross_d, ans)}."
                ),
                (
                    f"Using cross-multiplication for {s1} plus {s2}: "
                    f"({n1} times {d2} + {n2} times {d1}) over "
                    f"({d1} times {d2}) gives {cross_n}/{cross_d}"
                    f"{self._simplify_clause(cross_n, cross_d, ans)}."
                ),
            ])

    # ------------------------------------------------------------------
    # Subtraction
    # ------------------------------------------------------------------

    def _prose_sub(
        self, style: int, n1: int, d1: int, n2: int, d2: int,
        result: Fraction,
    ) -> str:
        s1 = f"{n1}/{d1}"
        s2 = f"{n2}/{d2}"
        ans = self._frac_str(result)
        lcd = math.lcm(d1, d2)
        m1 = lcd // d1
        m2 = lcd // d2
        en1 = n1 * m1
        en2 = n2 * m2
        raw_n = en1 - en2
        simp = self._simplify_clause(raw_n, lcd, ans)
        simp_sent = self._simplify_sentence(raw_n, lcd, ans)

        # --- Style 1: Full LCD method ---
        if style == 1:
            return random.choice([
                (
                    f"To subtract {s2} from {s1}, we use the common "
                    f"denominator {lcd}. {s1} becomes {en1}/{lcd}, "
                    f"and {s2} becomes {en2}/{lcd}. The difference "
                    f"is {en1} minus {en2} over {lcd}, giving "
                    f"{raw_n}/{lcd}{simp}."
                ),
                (
                    f"Subtracting {s2} from {s1}: the LCD of {d1} "
                    f"and {d2} is {lcd}. Rewriting: {en1}/{lcd} "
                    f"minus {en2}/{lcd}. The numerator difference is "
                    f"{raw_n}, so the result is {raw_n}/{lcd}{simp}."
                ),
            ])

        # --- Style 2: Shared denominator stated ---
        elif style == 2:
            return random.choice([
                (
                    f"The difference {s1} minus {s2} is found by "
                    f"converting to a shared denominator of {lcd}. "
                    f"This yields {en1}/{lcd} minus {en2}/{lcd}, "
                    f"which equals {raw_n}/{lcd}{simp}."
                ),
                (
                    f"To compute {s1} minus {s2}, convert both to "
                    f"denominator {lcd}: {en1}/{lcd} minus "
                    f"{en2}/{lcd}. Subtracting numerators: {en1} "
                    f"minus {en2} is {raw_n}. The result is "
                    f"{raw_n}/{lcd}{simp}."
                ),
            ])

        # --- Style 3: With common denominator shorthand ---
        elif style == 3:
            return random.choice([
                (
                    f"Subtracting {s2} from {s1}: with common "
                    f"denominator {lcd}, we compute ({en1} minus "
                    f"{en2}) over {lcd}, which gives "
                    f"{raw_n}/{lcd}{simp}."
                ),
                (
                    f"{s1} minus {s2}: using denominator {lcd}, the "
                    f"numerators become {en1} and {en2}. Their "
                    f"difference is {raw_n}, giving "
                    f"{raw_n}/{lcd}{simp}."
                ),
            ])

        # --- Style 4: Interrogative ---
        elif style == 4:
            return random.choice([
                (
                    f"What is {s1} minus {s2}? Converting both to "
                    f"denominator {lcd}: {en1}/{lcd} minus "
                    f"{en2}/{lcd}. The numerator difference is "
                    f"{raw_n}, giving {raw_n}/{lcd}{simp}."
                ),
                (
                    f"How much is {s1} reduced by {s2}? With LCD "
                    f"{lcd}: {en1}/{lcd} minus {en2}/{lcd} equals "
                    f"{raw_n}/{lcd}{simp}."
                ),
            ])

        # --- Style 5: Same denominator shortcut ---
        elif style == 5:
            if d1 == d2:
                return random.choice([
                    (
                        f"Since {s1} and {s2} share the denominator "
                        f"{d1}, we subtract numerators directly: "
                        f"{n1} minus {n2} equals {raw_n}. The "
                        f"difference is {raw_n}/{d1}{simp}."
                    ),
                    (
                        f"{s1} and {s2} already have denominator "
                        f"{d1}. Subtracting: {n1} minus {n2} is "
                        f"{raw_n}. The result is "
                        f"{raw_n}/{d1}{simp}."
                    ),
                ])
            return (
                f"Subtracting {s2} from {s1} requires a common "
                f"denominator. The LCD of {d1} and {d2} is {lcd}. "
                f"Converting: {en1}/{lcd} minus {en2}/{lcd} equals "
                f"{raw_n}/{lcd}{simp}."
            )

        # --- Style 6: Explicit simplification step ---
        elif style == 6:
            return (
                f"The difference {s1} minus {s2}: converting to "
                f"denominator {lcd} gives {en1}/{lcd} minus "
                f"{en2}/{lcd} equals {raw_n}/{lcd}.{simp_sent}"
            )

        # --- Style 7: Result-first with verification ---
        elif style == 7:
            return random.choice([
                (
                    f"The difference of {s1} and {s2} is {ans}. "
                    f"To verify: with LCD {lcd}, {en1}/{lcd} minus "
                    f"{en2}/{lcd} gives {raw_n}/{lcd}{simp}."
                ),
                (
                    f"{s1} minus {s2} equals {ans}. Confirmation: "
                    f"converting to denominator {lcd} and subtracting "
                    f"numerators gives {en1} minus {en2} = {raw_n}, "
                    f"over {lcd}{simp}."
                ),
            ])

        # --- Style 8: Verify by adding back ---
        else:
            return random.choice([
                (
                    f"To subtract {s2} from {s1}, convert to "
                    f"denominator {lcd}: {en1}/{lcd} minus "
                    f"{en2}/{lcd} equals {raw_n}/{lcd}{simp}. "
                    f"Check: {ans} plus {s2} should return {s1}."
                ),
                (
                    f"{s1} minus {s2}: with denominator {lcd}, "
                    f"{en1} minus {en2} is {raw_n}, giving "
                    f"{raw_n}/{lcd}{simp}. We can verify by "
                    f"adding {ans} and {s2}, which recovers {s1}."
                ),
            ])

    # ------------------------------------------------------------------
    # Multiplication
    # ------------------------------------------------------------------

    def _prose_mul(
        self, style: int, n1: int, d1: int, n2: int, d2: int,
        result: Fraction,
    ) -> str:
        s1 = f"{n1}/{d1}"
        s2 = f"{n2}/{d2}"
        ans = self._frac_str(result)
        raw_num = n1 * n2
        raw_den = d1 * d2
        simp = self._simplify_clause(raw_num, raw_den, ans)
        simp_sent = self._simplify_sentence(raw_num, raw_den, ans)

        # --- Style 1: Standard method ---
        if style == 1:
            return random.choice([
                (
                    f"To multiply {s1} by {s2}, we multiply the "
                    f"numerators and multiply the denominators "
                    f"separately. {n1} times {n2} is {raw_num}, and "
                    f"{d1} times {d2} is {raw_den}. The product is "
                    f"therefore {raw_num}/{raw_den}{simp}."
                ),
                (
                    f"Multiplying {s1} by {s2}: numerators give "
                    f"{n1} times {n2} equals {raw_num}; denominators "
                    f"give {d1} times {d2} equals {raw_den}. The "
                    f"result is {raw_num}/{raw_den}{simp}."
                ),
            ])

        # --- Style 2: Parenthesised notation ---
        elif style == 2:
            return random.choice([
                (
                    f"The product of {s1} and {s2} is computed by "
                    f"multiplying numerator by numerator and "
                    f"denominator by denominator: ({n1} times {n2}) "
                    f"over ({d1} times {d2}), which is "
                    f"{raw_num}/{raw_den}{simp}."
                ),
                (
                    f"({n1} times {n2}) over ({d1} times {d2}) gives "
                    f"{raw_num}/{raw_den}. This is the product of "
                    f"{s1} and {s2}{simp}."
                ),
            ])

        # --- Style 3: Compact ---
        elif style == 3:
            return random.choice([
                (
                    f"Fraction multiplication: {n1} times {n2} for "
                    f"the numerator gives {raw_num}; {d1} times {d2} "
                    f"for the denominator gives {raw_den}. The "
                    f"fraction {raw_num}/{raw_den}{simp}."
                ),
                (
                    f"Multiplying {s1} and {s2}: top times top is "
                    f"{raw_num}, bottom times bottom is {raw_den}. "
                    f"So the product is {raw_num}/{raw_den}{simp}."
                ),
            ])

        # --- Style 4: Result-first ---
        elif style == 4:
            return random.choice([
                (
                    f"The product of {s1} and {s2} is {ans}. This "
                    f"comes from ({n1} times {n2}) over ({d1} times "
                    f"{d2}), which is {raw_num}/{raw_den}{simp}."
                ),
                (
                    f"{s1} times {s2} equals {ans}. Verification: "
                    f"{n1} times {n2} is {raw_num}, {d1} times {d2} "
                    f"is {raw_den}, and {raw_num}/{raw_den}{simp}."
                ),
            ])

        # --- Style 5: Explicit simplification step ---
        elif style == 5:
            return (
                f"Multiplying {s1} by {s2}: {n1} times {n2} gives "
                f"{raw_num} for the numerator, and {d1} times {d2} "
                f"gives {raw_den} for the denominator. The raw "
                f"product is {raw_num}/{raw_den}.{simp_sent}"
            )

        # --- Style 6: Cross-cancellation (when possible) ---
        elif style == 6:
            g1 = math.gcd(n1, d2)
            g2 = math.gcd(n2, d1)
            if g1 > 1 or g2 > 1:
                cn1 = n1 // g1
                cd2 = d2 // g1
                cn2 = n2 // g2
                cd1 = d1 // g2
                return random.choice([
                    (
                        f"Before multiplying {s1} by {s2}, we "
                        f"cross-cancel. {n1} and {d2} share a factor "
                        f"of {g1}, reducing to {cn1} and {cd2}. "
                        + (
                            f"{n2} and {d1} share a factor of {g2}, "
                            f"reducing to {cn2} and {cd1}. "
                            if g2 > 1 else ""
                        )
                        + f"Now multiply: {cn1} times {cn2} is "
                        f"{cn1 * cn2}, over {cd1} times {cd2} is "
                        f"{cd1 * cd2}. The product is {ans}."
                    ),
                    (
                        f"Multiplying {s1} by {s2} with "
                        f"cross-cancellation: "
                        + (
                            f"divide {n1} and {d2} by {g1} to get "
                            f"{cn1} and {cd2}; "
                        )
                        + (
                            f"divide {n2} and {d1} by {g2} to get "
                            f"{cn2} and {cd1}. "
                            if g2 > 1
                            else ""
                        )
                        + f"The simplified multiplication is "
                        f"{cn1} times {cn2} over {cd1} times {cd2}, "
                        f"giving {ans}."
                    ),
                ])
            # No cross-cancellation possible — standard method
            return (
                f"Multiplying {s1} by {s2}: {n1} times {n2} is "
                f"{raw_num}, and {d1} times {d2} is {raw_den}. "
                f"The product {raw_num}/{raw_den}{simp}."
            )

        # --- Style 7: Interrogative ---
        elif style == 7:
            return random.choice([
                (
                    f"What is {s1} times {s2}? Multiply numerators: "
                    f"{n1} times {n2} is {raw_num}. Multiply "
                    f"denominators: {d1} times {d2} is {raw_den}. "
                    f"The product is {raw_num}/{raw_den}{simp}."
                ),
                (
                    f"How much is {s1} multiplied by {s2}? "
                    f"Numerator: {n1} times {n2} = {raw_num}. "
                    f"Denominator: {d1} times {d2} = {raw_den}. "
                    f"Result: {raw_num}/{raw_den}{simp}."
                ),
            ])

        # --- Style 8: Decimal conversion check ---
        else:
            dec_val = float(result)
            dec_str = f"{dec_val:.4f}".rstrip("0").rstrip(".")
            return random.choice([
                (
                    f"The product of {s1} and {s2}: {n1} times {n2} "
                    f"over {d1} times {d2} gives {raw_num}/{raw_den}"
                    f"{simp}. As a decimal, this is approximately "
                    f"{dec_str}."
                ),
                (
                    f"Multiplying {s1} by {s2} yields "
                    f"{raw_num}/{raw_den}{simp}. Converting to a "
                    f"decimal: {ans} is approximately {dec_str}."
                ),
            ])

