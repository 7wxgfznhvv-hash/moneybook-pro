"""
Validation functions for MoneyBook Pro.
"""
from decimal import Decimal, InvalidOperation
from datetime import datetime
from typing import Optional


class ValidationError(Exception):
    """Custom validation error."""

    pass


def validate_amount(amount: str) -> Decimal:
    """
    Validate and convert amount string to Decimal.

    Args:
        amount: String representation of amount

    Returns:
        Decimal amount

    Raises:
        ValidationError: If amount is invalid
    """
    try:
        decimal_amount = Decimal(amount)
        if decimal_amount < 0:
            raise ValidationError("Amount cannot be negative")
        return decimal_amount
    except (InvalidOperation, ValueError) as e:
        raise ValidationError(f"Invalid amount format: {amount}") from e


def validate_date(date_string: str) -> datetime:
    """
    Validate and parse date string.

    Args:
        date_string: String representation of date

    Returns:
        Parsed datetime object

    Raises:
        ValidationError: If date is invalid
    """
    try:
        # Support common date formats
        for fmt in ["%Y-%m-%d", "%m/%d/%Y", "%d/%m/%Y"]:
            try:
                return datetime.strptime(date_string, fmt)
            except ValueError:
                continue
        raise ValidationError(f"Invalid date format: {date_string}")
    except Exception as e:
        raise ValidationError(f"Date validation failed: {date_string}") from e


def validate_transaction_type(transaction_type: str) -> str:
    """
    Validate transaction type.

    Args:
        transaction_type: Type of transaction

    Returns:
        Validated transaction type

    Raises:
        ValidationError: If type is invalid
    """
    valid_types = ["income", "expense"]
    if transaction_type.lower() not in valid_types:
        raise ValidationError(
            f"Invalid transaction type: {transaction_type}. Must be one of {valid_types}"
        )
    return transaction_type.lower()


def validate_budget_period(period: str) -> str:
    """
    Validate budget period.

    Args:
        period: Budget period string

    Returns:
        Validated period

    Raises:
        ValidationError: If period is invalid
    """
    valid_periods = ["daily", "weekly", "monthly", "yearly"]
    if period.lower() not in valid_periods:
        raise ValidationError(
            f"Invalid budget period: {period}. Must be one of {valid_periods}"
        )
    return period.lower()


def validate_not_empty(value: str, field_name: str) -> str:
    """
    Validate that a string value is not empty.

    Args:
        value: String value to validate
        field_name: Name of the field for error messages

    Returns:
        Validated string

    Raises:
        ValidationError: If value is empty
    """
    if not value or not value.strip():
        raise ValidationError(f"{field_name} cannot be empty")
    return value.strip()

