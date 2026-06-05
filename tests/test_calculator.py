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


class TestBaseBonusMedium:
    def test_amount_at_10000_gets_10_percent_base_bonus(self, calculator):
        result = calculator.calculate(10000)
        assert result["base_bonus_percentage"] == 10

    def test_amount_at_10000_final_value_includes_bonus(self, calculator):
        result = calculator.calculate(10000)
        assert result["final_value"] == pytest.approx(11000.0)

    def test_amount_below_10000_gets_no_bonus(self, calculator):
        result = calculator.calculate(9999)
        assert result["base_bonus_percentage"] == 0

    def test_minimum_valid_amount_gets_no_bonus(self, calculator):
        result = calculator.calculate(1000)
        assert result["base_bonus_percentage"] == 0
        assert result["final_value"] == pytest.approx(1000.0)

    def test_bonus_data_calculated_correctly_for_10_percent(self, calculator):
        result = calculator.calculate(20000)
        assert result["bonus_data"] == pytest.approx(2000.0)
        assert result["final_value"] == pytest.approx(22000.0)


class TestBaseBonusHigh:
    def test_amount_at_30000_gets_25_percent_base_bonus(self, calculator):
        result = calculator.calculate(30000)
        assert result["base_bonus_percentage"] == 25

    def test_amount_at_30000_final_value_includes_25_percent_bonus(self, calculator):
        result = calculator.calculate(30000)
        assert result["final_value"] == pytest.approx(37500.0)

    def test_amount_just_below_30000_still_gets_10_percent(self, calculator):
        result = calculator.calculate(29999)
        assert result["base_bonus_percentage"] == 10

    def test_maximum_valid_amount_gets_25_percent_bonus(self, calculator):
        result = calculator.calculate(50000)
        assert result["base_bonus_percentage"] == 25

    def test_bonus_data_calculated_correctly_for_25_percent(self, calculator):
        result = calculator.calculate(40000)
        assert result["bonus_data"] == pytest.approx(10000.0)
        assert result["final_value"] == pytest.approx(50000.0)


class TestPremiumBonus:
    def test_premium_user_gets_5_percent_additional_bonus(self, calculator):
        result = calculator.calculate(10000, is_premium=True)
        assert result["premium_bonus_percentage"] == 5
        assert result["total_bonus_percentage"] == 15

    def test_premium_user_final_value_with_10_percent_base(self, calculator):
        result = calculator.calculate(10000, is_premium=True)
        assert result["final_value"] == pytest.approx(11500.0)

    def test_premium_user_with_25_percent_base_gets_30_total(self, calculator):
        result = calculator.calculate(30000, is_premium=True)
        assert result["total_bonus_percentage"] == 30
        assert result["final_value"] == pytest.approx(39000.0)

    def test_premium_user_without_base_bonus_gets_5_percent(self, calculator):
        result = calculator.calculate(5000, is_premium=True)
        assert result["premium_bonus_percentage"] == 5
        assert result["total_bonus_percentage"] == 5
        assert result["final_value"] == pytest.approx(5250.0)

    def test_standard_user_gets_no_premium_bonus(self, calculator):
        result = calculator.calculate(10000, is_premium=False)
        assert result["premium_bonus_percentage"] == 0
