"""
Utility functions for validation and common operations.
"""

from typing import Union

Number = Union[int, float]


class ValidationError(Exception):
    """Custom exception for invalid finantcial inputs.."""

    pass


def ensure_non_negative(value: Number, field_name: str) -> Number:
    """
    Ensure the provided value is non-negative.
    Raises ValidationError otherwise.
    """
    if value < 0:
        raise ValidationError(f"{field_name} must be non-negative. Received {value}.")
    return float(value)


def ensure_positive(value: Number, field_name: str) -> Number:
    """
    Ensure the provided value is strictly positive.
    Raises ValidationError otherwise.
    """
    if value <= 0:
        raise ValidationError(f"{field_name} must be positive. Received {value}.")
    return float(value)


def ensure_between_0_and_1(value: Number, field_name: str) -> Number:
    """
    Ensure the provided value is between 0 and 1 (inclusive).
    Useful for rates expressed as decimails.
    """
    if not (0 <= value <= 1):
        raise ValidationError(
            f"{field_name} must be between 0 and 1. Received {value}."
        )
    return float(value)
