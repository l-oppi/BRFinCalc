from dataclasses import dataclass
from core.calculator_base import Calculator
from core.types import InvestmentResult, TimelineEntrty


@dataclass
class CDICalculator(Calculator):
    def calculate(
        self,
        initial_amount: float,
        monthly_contribution: float,
        months: int,
        cdi_annual_rate: float,
        cdi_percentage: float,
    ) -> InvestmentResult:
        investment_annual_rate = cdi_annual_rate * cdi_percentage
        monthly_rate = (1 + investment_annual_rate) ** (1 / 12) - 1
        balance = initial_amount
        timeline: list[TimelineEntrty] = []

        for month in range(1, months + 1):
            current_balance = balance
            interest = current_balance * monthly_rate
            balance = current_balance + interest + monthly_contribution

            timeline.append(
                TimelineEntrty(
                    period_index=month,
                    stating_balance=current_balance,
                    contribution=monthly_contribution,
                    interest=interest,
                    ending_balance=balance,
                )
            )
        total_invested = initial_amount + monthly_contribution * months
        total_interest = balance - total_invested

        return InvestmentResult(
            total_invested=total_invested,
            total_interest=total_interest,
            final_balance=balance,
            timeline=timeline,
        )
