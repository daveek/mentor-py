from abc import ABC, abstractmethod

class Validator(ABC):
    def __init__(self, next_validator=None):
        self.next = next_validator

    @abstractmethod
    def validate(self, data):
        if self.next:
            return self.next.validate(data)
        return True

class AmountValidator(Validator):
    def validate(self, data):
        if data.get("amount", 0) <= 0:
            return False
        return super().validate(data)
