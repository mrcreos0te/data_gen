"""Abstract base class for all math operation generators."""

from abc import ABC, abstractmethod
from typing import Any


class Operation(ABC):
    """
    Base class for math problem generators.

    Each subclass generates a specific type of math problem as expository prose,
    suitable for inclusion in a pre-training corpus.  The generated text
    deliberately avoids Q/A labels, bullet points, or numbered steps — it reads
    like a paragraph from a mathematics textbook.
    """

    difficulty: int  # 1 = simple, 2 = moderate, 3 = complex

    @abstractmethod
    def generate(self) -> dict[str, Any]:
        """
        Generate a math problem with its solution as expository prose.

        Returns:
            dict with keys:
                'text'   : str  — the full prose explanation
                'answer' : Any  — the final answer (for verification comparison)
                'params' : dict — problem parameters for independent verification
        """

    @abstractmethod
    def verify(self, result: dict[str, Any]) -> bool:
        """
        Independently verify the answer embedded in the result.

        Args:
            result: dict returned by generate()

        Returns:
            True if the answer is correct, False otherwise.
        """
