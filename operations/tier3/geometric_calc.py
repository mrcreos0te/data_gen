"""
GeometricCalc operation.
"""

import random
from decimal import Decimal, ROUND_HALF_UP
from typing import Any

import templates.phrases as P
from operations.base import Operation


class GeometricCalc(Operation):
    """
    Area, perimeter, and volume calculations with explicit formulas.

    Shapes: rectangle, triangle, circle (approximated), cube, rectangular prism.
    """

    difficulty = 3

    _PI_APPROX = Decimal("3.14159")

    def generate(self) -> dict[str, Any]:
        shape = random.choice(["rectangle", "triangle", "circle",
                               "cube", "rect_prism"])
        if shape == "rectangle":
            return self._rectangle()
        elif shape == "triangle":
            return self._triangle()
        elif shape == "circle":
            return self._circle()
        elif shape == "cube":
            return self._cube()
        else:
            return self._rect_prism()

    def verify(self, result: dict[str, Any]) -> bool:
        return result["params"]["expected"] == result["answer"]

    def _rectangle(self) -> dict[str, Any]:
        l = random.randint(3, 200)
        w = random.randint(3, 200)
        metric = random.choice(["area", "perimeter"])
        if metric == "area":
            answer: Any = l * w
            ans_str = str(answer)
            style = random.randint(1, 3)
            if style == 1:
                text = (
                    f"The area of a rectangle with length {l} and width {w} "
                    f"is found using the formula: area equals length times width. "
                    f"Substituting the values, {l} times {w} equals {answer} "
                    f"square units."
                )
            elif style == 2:
                text = (
                    f"A rectangle measures {l} units in length and {w} units "
                    f"in width. "
                    f"Its area is the product of these dimensions: "
                    f"{l} times {w} equals {answer} square units."
                )
            else:
                text = (
                    f"To find the area enclosed by a {l}-by-{w} rectangle, "
                    f"we multiply length by width: {l} times {w} gives {answer} "
                    f"square units."
                )
        else:
            answer = 2 * (l + w)
            ans_str = str(answer)
            style = random.randint(1, 2)
            if style == 1:
                text = (
                    f"The perimeter of a rectangle with length {l} and width {w} "
                    f"is given by the formula: perimeter equals 2 times "
                    f"(length plus width). "
                    f"This gives 2 times ({l} plus {w}), "
                    f"which is 2 times {l + w}, equalling {answer} units."
                )
            else:
                text = (
                    f"A rectangle has sides of {l} and {w} units. "
                    f"Its perimeter — the total distance around — is calculated "
                    f"as 2 times the sum of length and width. "
                    f"That is 2 times ({l} plus {w}) equals 2 times {l + w} "
                    f"equals {answer} units."
                )
        return {
            "text": text, "answer": answer,
            "params": {"expected": answer},
        }

    def _triangle(self) -> dict[str, Any]:
        b = random.randint(4, 100)
        h = random.randint(4, 100)
        # Ensure integer area
        if (b * h) % 2 != 0:
            h += 1
        area = b * h // 2
        style = random.randint(1, 3)
        if style == 1:
            text = (
                f"The area of a triangle with base {b} and height {h} "
                f"is calculated as one half of base times height. "
                f"One half of {b} times {h} is one half of {b * h}, "
                f"which equals {area} square units."
            )
        elif style == 2:
            text = (
                f"A triangle has a base of {b} units and a perpendicular height "
                f"of {h} units. "
                f"Using the area formula — one half times base times height — "
                f"we compute one half times {b} times {h} to get {area} square units."
            )
        else:
            text = (
                f"Given a triangle whose base is {b} and whose height is {h}, "
                f"the enclosed area is half the product of base and height. "
                f"Half of {b * h} is {area} square units."
            )
        return {
            "text": text, "answer": area,
            "params": {"expected": area},
        }

    def _circle(self) -> dict[str, Any]:
        r = random.randint(2, 30)
        r_sq = r * r
        area_dec = (self._PI_APPROX * Decimal(str(r_sq))).quantize(
            Decimal("0.01"), ROUND_HALF_UP
        )
        area_str = f"{float(area_dec):.2f}"
        style = random.randint(1, 2)
        break_ = "\n" if P.should_use_paragraph_break() else " "
        if style == 1:
            text = (
                f"The area of a circle with radius {r} is given by the formula "
                f"pi times radius squared."
                f"{break_}"
                f"The radius squared is {r} times {r}, which is {r_sq}. "
                f"Multiplying by pi, approximated as 3.14159, "
                f"we get 3.14159 times {r_sq}, which equals {area_str} "
                f"square units (to two decimal places)."
            )
        else:
            text = (
                f"A circle has radius {r}. "
                f"Its area, given by pi times the radius squared, "
                f"is pi times {r_sq}. "
                f"Using pi approximately equal to 3.14159, "
                f"the area is 3.14159 times {r_sq} equals {area_str} square units."
            )
        return {
            "text": text, "answer": area_str,
            "params": {"expected": area_str},
        }

    def _cube(self) -> dict[str, Any]:
        s = random.randint(2, 50)
        metric = random.choice(["volume", "surface"])
        if metric == "volume":
            answer: Any = s ** 3
            text = (
                f"A cube has a side length of {s} units. "
                f"Its volume is found using the formula: "
                f"volume equals side length cubed. "
                f"{s} cubed is {s} times {s} times {s}. "
                f"First, {s} times {s} is {s * s}. "
                f"Then {s * s} times {s} equals {answer} cubic units."
            )
        else:
            answer = 6 * s * s
            text = (
                f"A cube with side length {s} has six identical square faces. "
                f"The area of one face is {s} times {s}, which is {s * s} square units. "
                f"The total surface area is 6 times {s * s}, giving {answer} square units."
            )
        return {
            "text": text, "answer": answer,
            "params": {"expected": answer},
        }

    def _rect_prism(self) -> dict[str, Any]:
        l = random.randint(2, 50)
        w = random.randint(2, 50)
        h = random.randint(2, 50)
        volume = l * w * h
        if volume > 999_999:
            l, w, h = random.randint(2, 20), random.randint(2, 20), random.randint(2, 20)
            volume = l * w * h
        lw = l * w
        style = random.randint(1, 2)
        break_ = "\n" if P.should_use_paragraph_break() else " "
        if style == 1:
            text = (
                f"A rectangular prism has length {l}, width {w}, and height {h}. "
                f"Its volume is calculated as length times width times height."
                f"{break_}"
                f"Multiplying length by width: {l} times {w} equals {lw}. "
                f"Then {lw} times the height {h} gives a volume of {volume} cubic units."
            )
        else:
            text = (
                f"To find the volume of a rectangular prism with dimensions "
                f"{l} by {w} by {h}, we multiply all three: "
                f"{l} times {w} is {lw}, and {lw} times {h} is {volume} cubic units."
            )
        return {
            "text": text, "answer": volume,
            "params": {"expected": volume},
        }

