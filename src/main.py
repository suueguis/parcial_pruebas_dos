from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, field_validator

from src.calculator import MobileRechargeCalculator

app = FastAPI(
    title="RecargaYa S.A.S. - API de Recargas",
    description="Calcula el valor final de recargas de celular con bonificaciones",
    version="1.0.0",
)

_calculator = MobileRechargeCalculator()


class RechargeRequest(BaseModel):
    amount: float
    is_premium: bool = False

    @field_validator("amount")
    @classmethod
    def amount_must_be_positive(cls, v: float) -> float:
        if v <= 0:
            raise ValueError("El monto debe ser un valor positivo")
        return v


class RechargeResponse(BaseModel):
    original_amount: float
    base_bonus_percentage: float
    premium_bonus_percentage: float
    total_bonus_percentage: float
    bonus_data: float
    final_value: float
    is_premium: bool


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/calculate-recharge", response_model=RechargeResponse)
def calculate_recharge(request: RechargeRequest):
    try:
        result = _calculator.calculate(request.amount, request.is_premium)
        return result
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
