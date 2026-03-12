"""
TimeArithmetic operation.
"""

import random
from typing import Any

from operations.base import Operation


class TimeArithmetic(Operation):
    """
    Addition or subtraction of two durations expressed in hours and minutes.
    """

    difficulty = 2

    def generate(self) -> dict[str, Any]:
        op = random.choice(["add", "sub"])
        h1 = random.randint(0, 11)
        m1 = random.randint(0, 59)
        h2 = random.randint(0, 11)
        m2 = random.randint(0, 59)
        t1 = h1 * 60 + m1
        t2 = h2 * 60 + m2
        if op == "sub" and t2 > t1:
            t1, t2 = t2, t1
            h1, m1, h2, m2 = t1 // 60, t1 % 60, t2 // 60, t2 % 60

        total = t1 + t2 if op == "add" else t1 - t2
        rh = total // 60
        rm = total % 60
        answer = (rh, rm)

        style = random.randint(1, 5)
        text = self._prose(style, op, h1, m1, h2, m2, t1, t2, total, rh, rm)
        return {
            "text": text,
            "answer": answer,
            "params": {"h1": h1, "m1": m1, "h2": h2, "m2": m2, "op": op,
                       "rh": rh, "rm": rm},
        }

    def verify(self, result: dict[str, Any]) -> bool:
        p = result["params"]
        t1 = p["h1"] * 60 + p["m1"]
        t2 = p["h2"] * 60 + p["m2"]
        total = t1 + t2 if p["op"] == "add" else t1 - t2
        return (total // 60 == p["rh"]) and (total % 60 == p["rm"])

    @staticmethod
    def _dur_str(h: int, m: int) -> str:
        parts = []
        if h:
            parts.append(f"{h} hour{'s' if h != 1 else ''}")
        if m:
            parts.append(f"{m} minute{'s' if m != 1 else ''}")
        return " and ".join(parts) if parts else "0 minutes"

    def _prose(
        self, style: int, op: str,
        h1: int, m1: int, h2: int, m2: int,
        t1: int, t2: int, total: int, rh: int, rm: int,
    ) -> str:
        d1 = self._dur_str(h1, m1)
        d2 = self._dur_str(h2, m2)
        dr = self._dur_str(rh, rm)
        verb = "adding" if op == "add" else "subtracting"
        op_word = "plus" if op == "add" else "minus"

        action = "sum" if op == "add" else "difference"
        if style == 1:
            return random.choice([
                (
                    f"We are {verb} two durations: {d1} and {d2}. "
                    f"Converting to minutes: {d1} is {t1} minutes "
                    f"and {d2} is {t2} minutes. "
                    f"{t1} {op_word} {t2} equals {total} minutes. "
                    f"Converting back, {total} minutes is {dr}."
                ),
            ])
        elif style == 2:
            return random.choice([
                (
                    f"Consider the two time intervals {d1} and {d2}. "
                    f"To {op} them, we work in minutes. "
                    f"{d1} is {t1} minutes; {d2} is {t2} minutes. "
                    f"The {verb} gives {total} minutes, "
                    f"which corresponds to {dr}."
                ),
            ])
        elif style == 3:
            return random.choice([
                (
                    f"To find {d1} {op_word} {d2}, "
                    f"we convert each duration to minutes and {op} directly. "
                    f"{t1} {op_word} {t2} gives {total} minutes, "
                    f"equivalent to {dr}."
                ),
            ])
        elif style == 4:
            # Outcome-first
            return random.choice([
                (
                    f"The {action} of {d1} and {d2} is {dr}. "
                    f"Working in minutes: {t1} {op_word} {t2} = {total}, "
                    f"and {total} minutes converts to {dr}."
                ),
            ])
        else:
            # Passive, no subject "we"
            return random.choice([
                (
                    f"Two durations, {d1} and {d2}, are {verb[:-3]}ed. "
                    f"In minutes: {t1} {op_word} {t2} = {total}. "
                    f"Converted back to hours and minutes, the result is {dr}."
                ),
            ])

