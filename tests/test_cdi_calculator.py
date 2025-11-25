import math

from ..calculators.fixed_income.cdi import CDICalculator


def test_cdi_basic_growth():
    calc = CDICalculator()

    result = calc.calculate(
        initial_amount=1000.0,
        monthly_contribution=0,
        months=12,
        cdi_annual_rate=0.12,
        cdi_percentage=1.0,
    )

    assert result.final_balance > 1000.0
    assert result.total_invested == 1000.0
    assert result.total_interest > 0.0
    assert len(result.timeline) == 12


def test_cdi_with_monthly_contributions():
    calc = CDICalculator()

    result = calc.calculate(
        initial_amount=0,
        monthly_contribution=500,
        months=6,
        cdi_annual_rate=0.10,
        cdi_percentage=1.0,
    )

    assert result.total_invested == 3000
    assert result.final_balance > 3000
    assert result.total_interest > 0
    assert len(result.timeline) == 6


def test_zero_months():
    calc = CDICalculator()

    result = calc.calculate(
        initial_amount=1500,
        monthly_contribution=500,
        months=0,
        cdi_annual_rate=0.12,
        cdi_percentage=0.5,
    )

    assert result.final_balance == 1500
    assert result.total_invested == 1500
    assert result.total_interest == 0
    assert len(result.timeline) == 0


def test_low_cdi_percentage():
    calc = CDICalculator()

    result = calc.calculate(
        initial_amount=1000,
        monthly_contribution=0,
        months=12,
        cdi_annual_rate=0.12,
        cdi_percentage=0.5,
    )

    full = calc.calculate(
        initial_amount=1000,
        monthly_contribution=0,
        months=12,
        cdi_annual_rate=0.12,
        cdi_percentage=1.0,
    )

    assert result.final_balance < full.final_balance


def test_cdi_monthly_rate_correctness():
    """
    Verifies the mathematical transformation:
    monthly_rate = (1 + annual_rate) ** (1 / 12) - 1
    """
    calc = CDICalculator()

    annual_cdi = 0.12
    months = 1

    result = calc.calculate(
        initial_amount=1000,
        monthly_contribution=0,
        months=months,
        cdi_annual_rate=annual_cdi,
        cdi_percentage=1.0,
    )

    expected_monthly_rate = (1 + annual_cdi) ** (1 / 12) - 1
    expected_balance = 1000 * (1 + expected_monthly_rate)

    assert math.isclose(result.final_balance, round(expected_balance, 2), rel_tol=1e-6)
