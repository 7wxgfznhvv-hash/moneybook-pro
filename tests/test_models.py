"""
Tests for domain models.
"""
import pytest
from datetime import datetime
from decimal import Decimal

from src.core.models import Transaction, Budget, Goal, Account


class TestTransaction:
    """Tests for Transaction model."""

    def test_create_transaction(self):
        """Test creating a transaction."""
        transaction = Transaction(
            id=None,
            amount=Decimal("100.50"),
            description="Test transaction",
            category="Food",
            date=datetime.now(),
            transaction_type="expense",
        )
        assert transaction.amount == Decimal("100.50")
        assert transaction.description == "Test transaction"
        assert transaction.category == "Food"
        assert transaction.transaction_type == "expense"


class TestBudget:
    """Tests for Budget model."""

    def test_create_budget(self):
        """Test creating a budget."""
        budget = Budget(
            id=None,
            category="Food",
            amount=Decimal("500.00"),
            period="monthly",
            start_date=datetime.now(),
        )
        assert budget.category == "Food"
        assert budget.amount == Decimal("500.00")
        assert budget.period == "monthly"


class TestGoal:
    """Tests for Goal model."""

    def test_create_goal(self):
        """Test creating a goal."""
        goal = Goal(
            id=None,
            name="Emergency Fund",
            target_amount=Decimal("10000.00"),
            current_amount=Decimal("5000.00"),
            target_date=datetime.now(),
        )
        assert goal.name == "Emergency Fund"
        assert goal.target_amount == Decimal("10000.00")
        assert goal.current_amount == Decimal("5000.00")


class TestAccount:
    """Tests for Account model."""

    def test_create_account(self):
        """Test creating an account."""
        account = Account(
            id=None,
            name="Checking Account",
            account_type="checking",
            balance=Decimal("1500.00"),
        )
        assert account.name == "Checking Account"
        assert account.account_type == "checking"
        assert account.balance == Decimal("1500.00")

