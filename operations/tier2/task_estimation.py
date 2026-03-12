"""
TaskEstimation operation.
"""

import random
from fractions import Fraction
from typing import Any

from operations.base import Operation

class TaskEstimation(Operation):
    """
    Capacity and time estimation logic, e.g.
    'If a worker paints 3 walls in 2 hours, how long for 10 walls?'
    """
    difficulty = 2

    # (Task, Unit of Time, Singular Task)
    _ACTIVITIES = [
        ("walls painted", "hours", "wall"),
        ("pages translated", "minutes", "page"),
        ("widgets assembled", "hours", "widget"),
        ("rows of crops planted", "days", "row"),
        ("lines of code audited", "minutes", "line of code"),
    ]

    def _prose(self, style, task, time_unit, task_sg, qty1, t1, qty2, t2, rate):
        # Similar to your code, but focusing on time/efficiency logic
        if style == 1:
            return random.choice([
                (
                    f"At a constant rate, completing {qty1} {task} takes {t1} {time_unit}. "
                    f"This implies an efficiency of {rate} {time_unit} per {task_sg}. "
                    f"To complete {qty2} {task}, we multiply the unit time by {qty2}, "
                    f"resulting in a total of {t2} {time_unit}."
                ),
                (
                    f"If {qty1} {task} require {t1} {time_unit} of labor, the time "
                    f"allotted for a single {task_sg} is {rate} {time_unit}. "
                    f"Scaling this to a project of {qty2} {task} yields a "
                    f"requirement of {t2} {time_unit}."
                )
            ])
        # ... additional styles follow your existing structure