import argparse
from typing import Optional

from ..calculators.fixed_income.cdi import CDICalculator
from ..core.utils import (
    ensure_non_negative,
    ensure_positive,
    ensure_between_0_and_1,
    ValidationError,
)


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Finance Calculator CLI")

    parser.add_argument(
        "--initial-amount",
        type=float,
        help="Initial amount invested.",
    )

    parser.add_argument(
        "--monthly-contribution",
        type=float,
        help="Monthly contribution to be added at the end of each period.",
    )

    parser.add_argument(
        "--months",
        type=int,
        help="Number of months to simulate.",
    )

    parser.add_argument(
        "--cdi-annual-rate",
        type=float,
        help="Annual CDI rate as a decimal (e.g., 0.105 for 10.5%).",
    )

    parser.add_argument(
        "--cdi-percentage",
        type=float,
        help="Percentage of CDI the product yields (e.g., 1.0 for 100%).",
    )

    return parser.parse_args()


def _prompt_float(prompt: str) -> float:
    while True:
        raw = input(prompt).strip().replace(",", ".")
        try:
            value = float(raw)
            return value
        except ValueError:
            print(f"Invalid numeric value. Please try again. Received: {raw}")


def _prompt_int(prompt: str) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
            return value
        except ValueError:
            print(f"Invalid integer value. Please try again. Received: {raw}")


def _resolve_input_value(
    cli_value: Optional[float],
    prompt_text: str,
    is_int: bool = False,
) -> float:
    if cli_value is not None:
        return cli_value
    if is_int:
        return float(_prompt_int(prompt_text))
    return _prompt_float(prompt_text)


def main():
    args = _parse_args()

    try:
        initial_amount = ensure_non_negative(
            _resolve_input_value(
                args.initial_amount,
                "Initial amount invested (e.g.1000.00)",
            ),
            "Initial amount",
        )

        monthly_contribution = ensure_non_negative(
            _resolve_input_value(
                args.monthly_contribution,
                "Monthly contribution (e.g., 100.00): ",
            ),
            "Monthly contribution",
        )

        months_raw = _resolve_input_value(
            args.months,
            "Number of months to simulate (e.g., 12): ",
            is_int=True,
        )
        months_int = int(months_raw)
        if months_int < 0:
            raise ValidationError("Number of months must be non-negative.")
        months = months_int

        cdi_annual_rate = ensure_between_0_and_1(
            _resolve_input_value(
                args.cdi_annual_rate,
                "CDI annual rate as decimal (e.g., 0.105 for 10.5%): ",
            ),
            "CDI annual rate",
        )

        cdi_percentage = ensure_positive(
            _resolve_input_value(
                args.cdi_percentage,
                "Percentage of CDI the product yields (e.g., 1.0 for 100%): ",
            ),
            "CDI percentage",
        )

    except ValidationError as ve:
        print(f"[INPUT VALIDATION ERROR] {ve}")
        return

    calculator = CDICalculator()
    result = calculator.calculate(
        initial_amount=initial_amount,
        monthly_contribution=monthly_contribution,
        months=months,
        cdi_annual_rate=cdi_annual_rate,
        cdi_percentage=cdi_percentage,
    )

    print("\n=== CDI Simulation Result ===")
    print(f"Initial amount:        R$ {initial_amount:,.2f}")
    print(f"Monthly contribution:  RS {monthly_contribution:,.2f}")
    print(f"Months:                RS {months}")
    print(f"CDI annual rate:       RS {cdi_annual_rate * 100:.2f}%")
    print(f"Product CDI percent:   RS {cdi_percentage * 100:.2f}%")
    print("-" * 40)
    print(f"Total invested:        RS {result.total_invested:,.2f}")
    print(f"Total interest:        RS {result.total_interest:,.2f}")
    print(f"Final balance:         RS {result.final_balance:,.2f}")

    if result.net_final_balance is not None:
        print(f"Net final balance:     R$ {result.net_final_balance:,.2f}")
    if result.tax_paid is not None:
        print(f"Tax paid:              R$ {result.tax_paid:,.2f}")

    if result.timeline:
        print("\nLast periods snapshot:")
        for entry in result.timeline[-3:]:
            print(
                f"  Month {entry.period_index:2d} | "
                f"Start: {entry.starting_balance:,.2f} | "
                f"Contr.: {entry.contribution:,.2f} | "
                f"Interest: {entry.interest:,.2f} | "
                f"End: {entry.ending_balance:,.2f}"
            )


if __name__ == "__main__":
    main()
