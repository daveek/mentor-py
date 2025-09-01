from src.app.validation.validators import AmountValidator

def test_amount_validator():
    validator = AmountValidator()
    assert validator.validate({"amount": 10}) is True
    assert validator.validate({"amount": 0}) is False
