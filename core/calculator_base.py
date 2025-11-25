from abc import ABC, abstractmethod


class Calculator(ABC):
    """
    Abstract base class for all calculators.
    Each calculator must implement the 'calculate' method.
    """

    @abstractmethod
    def calculate(self, **kwargs):
        pass
