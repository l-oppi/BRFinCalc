from abc import ABC, abstractmethod
from typing import Any
from .types import InvestmentResult


class Calculator(ABC):
    """
    Abstract base class for all calculators.
    Each calculator must implement the 'calculate' method.
    """

    @abstractmethod
    def calculate(self, **kwargs: Any) -> InvestmentResult:
        """
        Run the financial simulation with flexible parameters.
        """
        pass
