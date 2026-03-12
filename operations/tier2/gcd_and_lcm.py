"""
GCDAndLCM operation.
"""

import math
import random
from typing import Any

from operations.base import Operation


class GCDAndLCM(Operation):
    """
    Greatest common divisor and least common multiple of two numbers.

    CRITICAL: The Euclidean algorithm must print ALL steps — never
    truncate.  The previous version sliced to steps[:3], which
    produced wrong reasoning whenever the algorithm needed 4+ steps
    (correct answer, incorrect chain).

    Every style shows the full algorithm and at least one
    verification or application step.
    """

    difficulty = 2

    def generate(self) -> dict[str, Any]:
        a = random.randint(6, 120)
        b = random.randint(6, 120)
        while a == b:
            b = random.randint(6, 120)
        gcd_val = math.gcd(a, b)
        lcm_val = a * b // gcd_val

        # Compute full Euclidean steps
        steps: list[tuple[int, int, int, int]] = []
        x, y = max(a, b), min(a, b)
        while y:
            q, r = divmod(x, y)
            steps.append((x, y, q, r))
            x, y = y, r

        problem_type = random.choice(["gcd", "lcm"])
        answer = gcd_val if problem_type == "gcd" else lcm_val

        if problem_type == "gcd":
            style = random.randint(1, 8)
        else:
            style = random.randint(1, 8)

        text = self._prose(
            style, problem_type, a, b, gcd_val, lcm_val, steps
        )
        return {
            "text": text,
            "answer": answer,
            "params": {
                "a": a, "b": b, "problem_type": problem_type,
                "gcd": gcd_val, "lcm": lcm_val,
            },
        }

    def verify(self, result: dict[str, Any]) -> bool:
        p = result["params"]
        expected = (
            math.gcd(p["a"], p["b"])
            if p["problem_type"] == "gcd"
            else p["a"] * p["b"] // math.gcd(p["a"], p["b"])
        )
        return expected == result["answer"]

    # ------------------------------------------------------------------
    # Helpers — build Euclidean step strings
    # ------------------------------------------------------------------

    @staticmethod
    def _eucl_semicolon(steps: list[tuple[int, int, int, int]]) -> str:
        """Full Euclidean chain as semicolon-separated phrases."""
        parts = []
        for x, y, q, r in steps:
            if r == 0:
                parts.append(
                    f"{x} divided by {y} gives {q} with remainder 0"
                )
            else:
                parts.append(
                    f"{x} divided by {y} gives {q} remainder {r}"
                )
        return "; ".join(parts)

    @staticmethod
    def _eucl_sentences(steps: list[tuple[int, int, int, int]]) -> str:
        """Full Euclidean chain as separate sentences."""
        parts = []
        for x, y, q, r in steps:
            if r == 0:
                parts.append(
                    f"{x} divided by {y} gives {q} with remainder 0."
                )
            else:
                parts.append(
                    f"{x} divided by {y} gives {q} remainder {r}."
                )
        return " ".join(parts)

    @staticmethod
    def _eucl_narrative(steps: list[tuple[int, int, int, int]]) -> str:
        """Full Euclidean chain as a flowing narrative."""
        if len(steps) == 1:
            x, y, q, r = steps[0]
            if r == 0:
                return (
                    f"{x} divided by {y} gives {q} with no remainder"
                )
            return f"{x} divided by {y} gives {q} remainder {r}"

        parts = []
        for i, (x, y, q, r) in enumerate(steps):
            if i == 0:
                prefix = "We begin:"
            elif i == len(steps) - 1:
                prefix = "Finally,"
            else:
                prefix = "Then,"
            if r == 0:
                parts.append(
                    f"{prefix} {x} divided by {y} gives {q} "
                    f"with remainder 0."
                )
            else:
                parts.append(
                    f"{prefix} {x} divided by {y} gives {q} "
                    f"remainder {r}."
                )
        return " ".join(parts)

    # ------------------------------------------------------------------
    # Router
    # ------------------------------------------------------------------

    def _prose(
        self, style: int, problem_type: str, a: int, b: int,
        gcd_val: int, lcm_val: int,
        steps: list[tuple[int, int, int, int]],
    ) -> str:
        if problem_type == "gcd":
            return self._prose_gcd(style, a, b, gcd_val, steps)
        return self._prose_lcm(style, a, b, gcd_val, lcm_val, steps)

    # ------------------------------------------------------------------
    # GCD prose
    # ------------------------------------------------------------------

    def _prose_gcd(
        self, style: int, a: int, b: int, gcd_val: int,
        steps: list[tuple[int, int, int, int]],
    ) -> str:
        eucl = self._eucl_semicolon(steps)
        eucl_sent = self._eucl_sentences(steps)
        eucl_narr = self._eucl_narrative(steps)

        # --- Style 1: Procedural with full chain ---
        if style == 1:
            return random.choice([
                (
                    f"To find the greatest common divisor of {a} and "
                    f"{b}, we apply the Euclidean algorithm. We "
                    f"repeatedly divide: {eucl}. The last non-zero "
                    f"remainder is {gcd_val}, which is therefore the "
                    f"greatest common divisor."
                ),
                (
                    f"We apply the Euclidean algorithm to {a} and "
                    f"{b}. {eucl_sent} The algorithm terminates when "
                    f"the remainder reaches zero. The last non-zero "
                    f"remainder, {gcd_val}, is the GCD."
                ),
            ])

        # --- Style 2: Narrative flow ---
        elif style == 2:
            return random.choice([
                (
                    f"The Euclidean algorithm finds the greatest "
                    f"common divisor of {a} and {b} as follows. "
                    f"{eucl_narr} The process terminates when the "
                    f"remainder reaches zero, leaving a greatest "
                    f"common divisor of {gcd_val}."
                ),
                (
                    f"To determine the GCD of {a} and {b}, we "
                    f"apply repeated division. {eucl_narr} The "
                    f"last non-zero remainder is {gcd_val}, so "
                    f"GCD({a}, {b}) = {gcd_val}."
                ),
            ])

        # --- Style 3: Interrogative ---
        elif style == 3:
            return random.choice([
                (
                    f"What is the greatest common divisor of {a} and "
                    f"{b}? Applying the Euclidean algorithm: {eucl}. "
                    f"The greatest common divisor is {gcd_val}."
                ),
                (
                    f"What is the GCD of {a} and {b}? We divide "
                    f"repeatedly: {eucl}. The answer is {gcd_val}."
                ),
            ])

        # --- Style 4: Passive / formal ---
        elif style == 4:
            return random.choice([
                (
                    f"The Euclidean algorithm is applied to {a} and "
                    f"{b}: {eucl}. The greatest common divisor is "
                    f"found to be {gcd_val}."
                ),
                (
                    f"When the Euclidean algorithm is applied to {a} "
                    f"and {b}, the sequence of divisions is: {eucl}. "
                    f"The GCD is {gcd_val}."
                ),
            ])

        # --- Style 5: Result-first with verification ---
        elif style == 5:
            return random.choice([
                (
                    f"The greatest common divisor of {a} and {b} is "
                    f"{gcd_val}. This is confirmed by the Euclidean "
                    f"algorithm: {eucl}."
                ),
                (
                    f"GCD({a}, {b}) = {gcd_val}. Verification via "
                    f"the Euclidean algorithm: {eucl}. The last "
                    f"non-zero remainder is indeed {gcd_val}."
                ),
            ])

        # --- Style 6: Verification by divisibility ---
        elif style == 6:
            quot_a = a // gcd_val
            quot_b = b // gcd_val
            return random.choice([
                (
                    f"The Euclidean algorithm applied to {a} and {b} "
                    f"gives: {eucl}. The GCD is {gcd_val}. We can "
                    f"verify: {a} divided by {gcd_val} is {quot_a}, "
                    f"and {b} divided by {gcd_val} is {quot_b}. Both "
                    f"divisions are exact, confirming {gcd_val} is a "
                    f"common divisor."
                ),
                (
                    f"Applying the Euclidean algorithm to {a} and "
                    f"{b}: {eucl}. The GCD is {gcd_val}. Check: "
                    f"{gcd_val} divides {a} (giving {quot_a}) and "
                    f"{gcd_val} divides {b} (giving {quot_b})."
                ),
            ])

        # --- Style 7: Step-counting ---
        elif style == 7:
            n_steps = len(steps)
            step_word = "step" if n_steps == 1 else "steps"
            return random.choice([
                (
                    f"Finding GCD({a}, {b}) by the Euclidean "
                    f"algorithm takes {n_steps} {step_word}: {eucl}. "
                    f"The greatest common divisor is {gcd_val}."
                ),
                (
                    f"The Euclidean algorithm for {a} and {b} "
                    f"proceeds in {n_steps} {step_word}. {eucl_sent} "
                    f"The GCD is {gcd_val}."
                ),
            ])

        # --- Style 8: Coprime shortcut or factor highlight ---
        else:
            if gcd_val == 1:
                return random.choice([
                    (
                        f"Are {a} and {b} coprime? The Euclidean "
                        f"algorithm confirms: {eucl}. Since the GCD "
                        f"is 1, the two numbers share no common "
                        f"factor other than 1."
                    ),
                    (
                        f"The GCD of {a} and {b}: applying the "
                        f"Euclidean algorithm gives {eucl}. The "
                        f"result is 1, meaning {a} and {b} are "
                        f"coprime."
                    ),
                ])
            else:
                quot_a = a // gcd_val
                quot_b = b // gcd_val
                return random.choice([
                    (
                        f"The Euclidean algorithm for {a} and {b}: "
                        f"{eucl}. The GCD is {gcd_val}. This means "
                        f"{a} = {gcd_val} times {quot_a} and "
                        f"{b} = {gcd_val} times {quot_b}."
                    ),
                    (
                        f"GCD({a}, {b}) is found via: {eucl}. The "
                        f"answer is {gcd_val}. Factoring this out: "
                        f"{a} is {gcd_val} times {quot_a}, and {b} "
                        f"is {gcd_val} times {quot_b}."
                    ),
                ])

    # ------------------------------------------------------------------
    # LCM prose
    # ------------------------------------------------------------------

    def _prose_lcm(
        self, style: int, a: int, b: int, gcd_val: int,
        lcm_val: int, steps: list[tuple[int, int, int, int]],
    ) -> str:
        eucl = self._eucl_semicolon(steps)
        eucl_sent = self._eucl_sentences(steps)
        eucl_narr = self._eucl_narrative(steps)
        product = a * b

        # --- Style 1: Full derivation ---
        if style == 1:
            return random.choice([
                (
                    f"To find the least common multiple of {a} and "
                    f"{b}, we first determine their greatest common "
                    f"divisor using the Euclidean algorithm: {eucl}. "
                    f"The greatest common divisor is {gcd_val}. The "
                    f"least common multiple is then {a} times {b} "
                    f"divided by {gcd_val}, which equals {product} "
                    f"divided by {gcd_val}, giving {lcm_val}."
                ),
                (
                    f"Finding LCM({a}, {b}): first compute the GCD. "
                    f"{eucl_sent} The GCD is {gcd_val}. Then "
                    f"LCM = {a} times {b} divided by {gcd_val} = "
                    f"{product} divided by {gcd_val} = {lcm_val}."
                ),
            ])

        # --- Style 2: Formula stated ---
        elif style == 2:
            return random.choice([
                (
                    f"The least common multiple of {a} and {b} is "
                    f"calculated via their greatest common divisor. "
                    f"Applying the Euclidean algorithm: {eucl}. The "
                    f"greatest common divisor is {gcd_val}. Using "
                    f"the formula LCM = a times b divided by GCD, "
                    f"we get {a} times {b} is {product}, and "
                    f"{product} divided by {gcd_val} is {lcm_val}."
                ),
                (
                    f"LCM({a}, {b}) uses the identity LCM = (a times "
                    f"b) / GCD. The Euclidean algorithm gives: "
                    f"{eucl}. So GCD = {gcd_val}, and LCM = "
                    f"{product} / {gcd_val} = {lcm_val}."
                ),
            ])

        # --- Style 3: GCD in parenthetical ---
        elif style == 3:
            return random.choice([
                (
                    f"Finding the least common multiple of {a} and "
                    f"{b}: their greatest common divisor is {gcd_val} "
                    f"(from the Euclidean algorithm: {eucl}). The "
                    f"least common multiple is therefore {a} times "
                    f"{b} over {gcd_val} equals {lcm_val}."
                ),
                (
                    f"The LCM of {a} and {b}: since GCD({a}, {b}) = "
                    f"{gcd_val} (via {eucl}), LCM = {a} times {b} / "
                    f"{gcd_val} = {product} / {gcd_val} = {lcm_val}."
                ),
            ])

        # --- Style 4: Result-first ---
        elif style == 4:
            return random.choice([
                (
                    f"The least common multiple of {a} and {b} is "
                    f"{lcm_val}. We derive this from their GCD: the "
                    f"Euclidean algorithm gives {eucl}, so "
                    f"GCD = {gcd_val}, and LCM = {a} times {b} "
                    f"divided by {gcd_val} = {lcm_val}."
                ),
                (
                    f"LCM({a}, {b}) = {lcm_val}. Derivation: the "
                    f"Euclidean algorithm ({eucl}) yields "
                    f"GCD = {gcd_val}. Then {product} divided by "
                    f"{gcd_val} gives {lcm_val}."
                ),
            ])

        # --- Style 5: Interrogative ---
        elif style == 5:
            return random.choice([
                (
                    f"What is the least common multiple of {a} and "
                    f"{b}? Their greatest common divisor is {gcd_val} "
                    f"({eucl}). The least common multiple is {a} "
                    f"times {b} divided by {gcd_val}, which "
                    f"is {lcm_val}."
                ),
                (
                    f"What is LCM({a}, {b})? First find the GCD: "
                    f"{eucl}. GCD = {gcd_val}. Then LCM = {product} "
                    f"/ {gcd_val} = {lcm_val}."
                ),
            ])

        # --- Style 6: Narrative flow ---
        elif style == 6:
            return random.choice([
                (
                    f"To compute LCM({a}, {b}), we begin with the "
                    f"Euclidean algorithm for the GCD. {eucl_narr} "
                    f"The GCD is {gcd_val}. Applying the formula "
                    f"LCM = a times b / GCD: {product} divided by "
                    f"{gcd_val} equals {lcm_val}."
                ),
                (
                    f"The least common multiple of {a} and {b} "
                    f"requires finding their GCD first. {eucl_narr} "
                    f"So GCD = {gcd_val}. The LCM is {a} times {b} "
                    f"over {gcd_val}, which is {lcm_val}."
                ),
            ])

        # --- Style 7: Verification by divisibility ---
        elif style == 7:
            quot_a = lcm_val // a
            quot_b = lcm_val // b
            return random.choice([
                (
                    f"The LCM of {a} and {b}: the Euclidean algorithm "
                    f"({eucl}) gives GCD = {gcd_val}. So LCM = "
                    f"{product} / {gcd_val} = {lcm_val}. "
                    f"Verification: {lcm_val} divided by {a} is "
                    f"{quot_a}, and {lcm_val} divided by {b} is "
                    f"{quot_b}. Both are whole numbers, confirming "
                    f"{lcm_val} is a common multiple."
                ),
                (
                    f"LCM({a}, {b}) = {lcm_val}. We confirm: "
                    f"{lcm_val} / {a} = {quot_a} and {lcm_val} / "
                    f"{b} = {quot_b}, both integers. The GCD was "
                    f"found via: {eucl}."
                ),
            ])

        # --- Style 8: Coprime shortcut or factor highlight ---
        else:
            if gcd_val == 1:
                return random.choice([
                    (
                        f"Since the Euclidean algorithm ({eucl}) shows "
                        f"that {a} and {b} are coprime (GCD = 1), "
                        f"their least common multiple is simply {a} "
                        f"times {b} = {lcm_val}."
                    ),
                    (
                        f"{a} and {b} are coprime — the Euclidean "
                        f"algorithm ({eucl}) gives GCD = 1. Therefore "
                        f"LCM({a}, {b}) = {a} times {b} = {lcm_val}."
                    ),
                ])
            else:
                quot_a = a // gcd_val
                quot_b = b // gcd_val
                return random.choice([
                    (
                        f"The Euclidean algorithm for {a} and {b}: "
                        f"{eucl}. GCD = {gcd_val}. Factoring: "
                        f"{a} = {gcd_val} times {quot_a}, "
                        f"{b} = {gcd_val} times {quot_b}. The LCM "
                        f"is {gcd_val} times {quot_a} times {quot_b} "
                        f"= {lcm_val}."
                    ),
                    (
                        f"Since {a} = {gcd_val} times {quot_a} and "
                        f"{b} = {gcd_val} times {quot_b} (confirmed "
                        f"by the Euclidean algorithm: {eucl}), their "
                        f"LCM is {gcd_val} times {quot_a} times "
                        f"{quot_b} = {lcm_val}."
                    ),
                ])

