"""
Common datatypes shared across multiple modules.
"""

from dataclasses import dataclass
from typing import List


@dataclass
class InvestmentResult:
    total_invested: float
    total_interest: float
    final_balance: float
    timeline: List


@dataclass
class TimelineEntrty:
    period_index: int
    stating_balance: float
    contribution: float
    interest: float
    ending_balance: float
