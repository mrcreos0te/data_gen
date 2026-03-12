"""
MultiOpArithmetic operation.
"""

import random
from typing import Any

import templates.phrases as P
from operations.base import Operation


class MultiOpArithmetic(Operation):
    """
    Two sequential arithmetic operations, e.g.
    'compute 45 + 32, then multiply the result by 3'.
    """

    difficulty = 2

    _OPS = [
        ("add", "+", lambda x, y: x + y),
        ("subtract", "-", lambda x, y: x - y),
        ("multiply", "*", lambda x, y: x * y),
    ]

    def generate(self) -> dict[str, Any]:
        op1_name, op1_sym, op1_fn = random.choice(self._OPS[:2])  # add or sub first
        op2_name, op2_sym, op2_fn = random.choice(self._OPS)

        a = random.randint(10, 999)
        b = random.randint(10, 999)
        if op1_name == "subtract" and b > a:
            a, b = b, a
        intermediate = op1_fn(a, b)

        # Fix 3: second operand must be at least 10% of intermediate (significance floor)
        inter_abs = max(1, abs(intermediate))
        if op2_name == "add":
            min_c = max(2, inter_abs // 10)
            c = random.randint(min_c, min(999, inter_abs))
        elif op2_name == "subtract":
            min_c = max(2, inter_abs // 10)
            c = random.randint(min_c, max(min_c, inter_abs - 1))
        else:  # multiply
            max_mult = min(99, 999_999 // inter_abs)
            c = random.randint(2, max(2, max_mult))

        answer = op2_fn(intermediate, c)
        if answer < 0 or abs(answer) > 999_999:
            # Fallback to a safe, non-trivial example
            a, b, c = 120, 80, 5
            intermediate = a + b
            answer = intermediate * c
            op1_name, op1_sym = "add", "+"
            op2_name, op2_sym = "multiply", "*"

        style = random.randint(1, 5)
        text = self._prose(style, a, b, c, op1_name, op1_sym,
                           op2_name, op2_sym, intermediate, answer)
        return {
            "text": text,
            "answer": answer,
            "params": {
                "a": a, "b": b, "c": c,
                "op1": op1_name, "op2": op2_name,
                "intermediate": intermediate,
            },
        }

    def verify(self, result: dict[str, Any]) -> bool:
        p = result["params"]
        ops = {n: f for n, _, f in self._OPS}
        inter = ops[p["op1"]](p["a"], p["b"])
        final = ops[p["op2"]](inter, p["c"])
        return final == result["answer"]

    def _prose(
        self, style: int, a: int, b: int, c: int,
        op1: str, sym1: str, op2: str, sym2: str,
        intermediate: int, answer: int,
    ) -> str:
        # Fix 4: no meta-language about "first/second operation" or "N-step problem"
        op1_past = {"add": "added", "subtract": "subtracted", "multiply": "multiplied"}[op1]
        op1_ing  = {"add": "adding", "subtract": "subtracting", "multiply": "multiplying"}[op1]
        op2_ing  = {"add": "adding", "subtract": "subtracting", "multiply": "multiplying"}[op2]
        op2_past_passive = {
            "add":      f"increased by {c}",
            "subtract": f"reduced by {c}",
            "multiply": f"multiplied by {c}",
        }[op2]
        step2_verb = {"add": f"add {c}", "subtract": f"subtract {c}", "multiply": f"multiply by {c}"}[op2]
        natural_desc = {
            "add":      f"{intermediate} plus {c}",
            "subtract": f"{intermediate} minus {c}",
            "multiply": f"{intermediate} times {c}",
        }[op2]

        if style == 1:
            # Concise chain with semicolon
            return random.choice([
                (
                    f"{a} {sym1} {b} gives {intermediate}; "
                    f"{op2_ing} {c} then gives {answer}."
                ),
            ])
        elif style == 2:
            # "We compute … then …" narrative
            next_s = P.random_next_step()
            return random.choice([
                (
                    f"We compute {a} {sym1} {b} to obtain {intermediate}. "
                    f"{next_s} {step2_verb} to reach {answer}."
                ),
            ])
        elif style == 3:
            # Passive voice throughout
            return random.choice([
                (
                    f"{a} and {b} are {op1_past}, yielding {intermediate}. "
                    f"This result is then {op2_past_passive}, giving {answer}."
                ),
            ])
        elif style == 4:
            # "Having found …" participial construction
            return random.choice([
                (
                    f"Having found that {a} {sym1} {b} equals {intermediate}, "
                    f"we {step2_verb} to arrive at {answer}."
                ),
            ])
        else:
            # Short declarative pair — no conjunctions
            return random.choice([
                (
                    f"{a} {sym1} {b} is {intermediate}. "
                    f"{P.cap(natural_desc)} gives {answer}."
                ),
            ])

