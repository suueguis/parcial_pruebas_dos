from behave import given, when, then
from src.calculator import MobileRechargeCalculator


@given('que el monto de recarga es {amount:d}')
def step_set_amount(context, amount):
    context.amount = amount


@given('el usuario tiene plan {plan}')
def step_set_plan(context, plan):
    context.is_premium = (plan.strip().lower() == 'premium')


@when('calculo el valor final de la recarga')
def step_calculate_recharge(context):
    calc = MobileRechargeCalculator()
    try:
        context.result = calc.calculate(context.amount, context.is_premium)
        context.error = None
    except ValueError as e:
        context.result = None
        context.error = str(e)


@then('la recarga debe ser rechazada')
def step_recharge_rejected(context):
    assert context.error is not None, (
        "Se esperaba un ValueError pero el calculo fue exitoso"
    )


@then('el porcentaje de bonificacion total es {percentage:d}')
def step_check_total_bonus_percentage(context, percentage):
    assert context.result is not None, f"El calculo fallo con error: {context.error}"
    actual = context.result["total_bonus_percentage"]
    assert actual == percentage, (
        f"Porcentaje esperado: {percentage}%, obtenido: {actual}%"
    )


@then('el valor final es {value:d}')
def step_check_final_value(context, value):
    assert context.result is not None, f"El calculo fallo con error: {context.error}"
    actual = context.result["final_value"]
    expected = float(value)
    assert abs(actual - expected) < 0.01, (
        f"Valor final esperado: {expected}, obtenido: {actual}"
    )
