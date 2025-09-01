from abc import ABC, abstractmethod

class PricingStrategy(ABC):
    @abstractmethod
    def calculate(self, amount: float) -> float:
        pass

class DefaultPricingStrategy(PricingStrategy):
    def calculate(self, amount: float) -> float:
        return amount
