from dataclasses import dataclass
from ...core.calculator_base import Calculator
from ...core.types import InvestmentResult, TimelineEntrty
from typing import List


@dataclass
class CDICalculator(Calculator):
    """
    Simulates an investmands that yields a fixed percentage of the annual CDI rate.
    CDI rate shoulde be provided as a decimal (e.g., 0.13 for 13% annual CDI).
    """

    def calculate(
        self,
        initial_amount: float,
        monthly_contribution: float,
        months: int,
        cdi_annual_rate: float,
        cdi_percentage: float,
    ) -> InvestmentResult:
        effective_annual_rate = cdi_annual_rate * cdi_percentage
        monthly_rate = (1 + effective_annual_rate) ** (1 / 12) - 1

        timeline: List[TimelineEntrty] = []
        balance = initial_amount

        total_invested = initial_amount
        total_interest = 0.0

        for period in range(1, months + 1):
            starting = balance
            interest = starting * monthly_rate
            ending = starting + interest + monthly_contribution

            timeline.append(
                TimelineEntrty(
                    period_index=period,
                    stating_balance=round(starting, 2),
                    contribution=round(monthly_contribution, 2),
                    interest=round(interest, 2),
                    ending_balance=round(ending, 2),
                )
            )

            balance = ending
            total_invested += monthly_contribution
            total_interest += interest

        return InvestmentResult(
            timeline=timeline,
            total_invested=round(total_invested, 2),
            total_interest=round(total_interest, 2),
            final_balance=round(balance, 2),
        )
