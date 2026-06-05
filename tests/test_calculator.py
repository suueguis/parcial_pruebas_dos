import pytest
from src.calculator import MobileRechargeCalculator


@pytest.fixture
def calculator():
    return MobileRechargeCalculator()


class TestRangeValidation:
    def test_reject_amount_below_minimum(self, calculator):
        with pytest.raises(ValueError):
            calculator.calculate(999)

    def test_reject_amount_above_maximum(self, calculator):
        with pytest.raises(ValueError):
            calculator.calculate(50001)

    def test_reject_amount_of_zero(self, calculator):
        with pytest.raises(ValueError):
            calculator.calculate(0)

    def test_reject_negative_amount(self, calculator):
        with pytest.raises(ValueError):
            calculator.calculate(-500)
