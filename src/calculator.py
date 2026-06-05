from typing import TypedDict


class RechargeResult(TypedDict):
    original_amount: float
    base_bonus_percentage: float
    premium_bonus_percentage: float
    total_bonus_percentage: float
    bonus_data: float
    final_value: float
    is_premium: bool


class MobileRechargeCalculator:
    """Calcula el valor final de recargas de celular para RecargaYa S.A.S."""

    MIN_AMOUNT = 1000
    MAX_AMOUNT = 50000
    BONUS_THRESHOLD_MEDIUM = 10000
    BONUS_THRESHOLD_HIGH = 30000
    BONUS_MEDIUM = 10
    BONUS_HIGH = 25
    PREMIUM_BONUS = 5

    def calculate(self, amount: float, is_premium: bool = False) -> RechargeResult:
        self._validate_amount(amount)
        base_bonus = self._get_base_bonus(amount)
        premium_bonus = self.PREMIUM_BONUS if is_premium else 0
        total_bonus = base_bonus + premium_bonus
        bonus_data = round(amount * total_bonus / 100, 2)
        return RechargeResult(
            original_amount=amount,
            base_bonus_percentage=base_bonus,
            premium_bonus_percentage=premium_bonus,
            total_bonus_percentage=total_bonus,
            bonus_data=bonus_data,
            final_value=round(amount + bonus_data, 2),
            is_premium=is_premium,
        )

    def _validate_amount(self, amount: float) -> None:
        if not (self.MIN_AMOUNT <= amount <= self.MAX_AMOUNT):
            raise ValueError(
                f"El monto debe estar entre ${self.MIN_AMOUNT:,} y ${self.MAX_AMOUNT:,}"
            )

    def _get_base_bonus(self, amount: float) -> float:
        if amount >= self.BONUS_THRESHOLD_HIGH:
            return self.BONUS_HIGH
        if amount >= self.BONUS_THRESHOLD_MEDIUM:
            return self.BONUS_MEDIUM
        return 0
