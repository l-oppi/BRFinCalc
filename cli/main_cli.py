from calculators.fixed_income import CDICalculator


def main() -> int:
    calculator = CDICalculator()
    result = calculator.calculate(
        initial_amount=1000.0,
        monthly_contribution=500.0,
        months=120,
        cdi_annual_rate=0.13,
        cdi_percentage=0.8,
    )
    print("Total Invested: ", result.total_invested)
    print("Total Interest: ", result.total_interest)
    print("Final Balance: ", result.final_balance)

    return 0


if __name__ == "__main__":
    SystemExit(main())
