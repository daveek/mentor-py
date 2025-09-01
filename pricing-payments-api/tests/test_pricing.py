# tests/test_pricing.py
from app.pricing.strategies import Pricer, SeasonalDiscount

def test_seasonal_discount():
    pricer = Pricer(SeasonalDiscount(0.2))
    assert pricer.quote(100) == 80.0
