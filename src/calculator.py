class MobileRechargeCalculator:
    """Calcula el valor final de recargas de celular para RecargaYa S.A.S."""

    MIN_AMOUNT = 1000
    MAX_AMOUNT = 50000

    def calculate(self, amount: float, is_premium: bool = False) -> dict:
        self._validate_amount(amount)
        return {
            "original_amount": amount,
            "base_bonus_percentage": 0,
            "premium_bonus_percentage": 0,
            "total_bonus_percentage": 0,
            "bonus_data": 0,
            "final_value": amount,
            "is_premium": is_premium,
        }

    def _validate_amount(self, amount: float) -> None:
        if not (self.MIN_AMOUNT <= amount <= self.MAX_AMOUNT):
            raise ValueError(
                f"El monto debe estar entre ${self.MIN_AMOUNT:,} y ${self.MAX_AMOUNT:,}"
            )
