from abc import ABC, abstractmethod


class Calculator(ABC):
    @abstractmethod
    def calcule(self, **kwargs):
        pass
