"""
Common datatypes shared across multiple modules.
"""

from dataclasses import dataclass
from typing import List, Optional


@dataclass
class TimelineEntrty:
    """
    Reperesnts a single time period of an investment simulation.
    Typically corresponds to one month.
    """

    period_index: int
    starting_balance: float
    contribution: float
    interest: float
    ending_balance: float


@dataclass
class InvestmentResult:
    """
    Final result of an investment simulation.
    Includes month-by-month timeline as wll as aggregated values.
    """

    total_invested: float
    total_interest: float
    final_balance: float
    timeline: List[TimelineEntrty]
    net_final_balance: Optional[float] = None
    tax_paid: Optional[float] = None
