"""
Business logic services for MoneyBook Pro.
"""
from typing import List, Optional
from datetime import datetime
from decimal import Decimal
from sqlalchemy.orm import joinedload

from core.models import Transaction, Account, Category, Subcategory
from data.database import SessionLocal


class TransactionService:
    """Service for managing transactions."""

    def __init__(self, database):
        """Initialize with database connection."""
        self.db = database

    def _get_or_create_account(self, account_name: str) -> Account:
        """Get existing account by name or create a new one."""
        account = self.db.query(Account).filter(Account.name == account_name).first()
        if not account:
            account = Account(
                name=account_name,
                type="checking",  # Default type
                starting_balance=0,
                current_balance=0,
                is_active=True
            )
            self.db.add(account)
            self.db.flush()
        return account

    def create_transaction(
        self,
        date: datetime,
        account_name: str,
        amount: Decimal,
        payee: Optional[str] = None,
        category_id: Optional[int] = None,
        subcategory_id: Optional[int] = None,
        tags: Optional[str] = None,
        notes: Optional[str] = None
    ) -> Transaction:
        """Create a new transaction."""
        # Get or create account
        account = self._get_or_create_account(account_name)
        
        # Create transaction
        transaction = Transaction(
            date=date,
            account_id=account.id,
            amount=amount,
            payee=payee,
            category_id=category_id,
            subcategory_id=subcategory_id,
            tags=tags,
            notes=notes
        )
        self.db.add(transaction)
        
        # Update account balance
        account.current_balance += amount
        if account.current_balance < 0:
            account.current_balance = Decimal('0')
        
        self.db.commit()
        self.db.refresh(transaction)
        return transaction

    def get_all_transactions(self) -> List[Transaction]:
        """Retrieve all transactions with relationships loaded."""
        return self.db.query(Transaction).options(
            joinedload(Transaction.account),
            joinedload(Transaction.category),
            joinedload(Transaction.subcategory)
        ).order_by(Transaction.date.desc()).all()

    def get_transactions(
        self, start_date: Optional[datetime] = None, end_date: Optional[datetime] = None
    ) -> List[Transaction]:
        """Retrieve transactions within a date range."""
        query = self.db.query(Transaction).options(
            joinedload(Transaction.account),
            joinedload(Transaction.category),
            joinedload(Transaction.subcategory)
        )
        if start_date:
            query = query.filter(Transaction.date >= start_date)
        if end_date:
            query = query.filter(Transaction.date <= end_date)
        return query.order_by(Transaction.date.desc()).all()

    def update_transaction(self, transaction: Transaction) -> Transaction:
        """Update an existing transaction."""
        # Implementation here
        pass

    def delete_transaction(self, transaction_id: int) -> bool:
        """Delete a transaction."""
        # Implementation here
        pass


class BudgetService:
    """Service for managing budgets."""

    def __init__(self, database):
        """Initialize with database connection."""
        self.db = database

    def create_budget(self, budget: "Budget") -> "Budget":
        """Create a new budget."""
        # Implementation here
        pass

    def get_budgets(self) -> List["Budget"]:
        """Retrieve all budgets."""
        # Implementation here
        pass

    def update_budget(self, budget: "Budget") -> "Budget":
        """Update an existing budget."""
        # Implementation here
        pass

    def delete_budget(self, budget_id: int) -> bool:
        """Delete a budget."""
        # Implementation here
        pass

    def get_budget_status(self, budget_id: int) -> dict:
        """Get current status of a budget (spent vs allocated)."""
        # Implementation here
        pass


class GoalService:
    """Service for managing financial goals."""

    def __init__(self, database):
        """Initialize with database connection."""
        self.db = database

    def create_goal(self, goal: "Goal") -> "Goal":
        """Create a new financial goal."""
        # Implementation here
        pass

    def get_goals(self) -> List["Goal"]:
        """Retrieve all goals."""
        # Implementation here
        pass

    def update_goal(self, goal: "Goal") -> "Goal":
        """Update an existing goal."""
        # Implementation here
        pass

    def delete_goal(self, goal_id: int) -> bool:
        """Delete a goal."""
        # Implementation here
        pass

    def update_goal_progress(self, goal_id: int, amount: Decimal) -> "Goal":
        """Update the progress toward a goal."""
        # Implementation here
        pass


class ReportService:
    """Service for generating financial reports."""

    def __init__(self, database):
        """Initialize with database connection."""
        self.db = database

    def generate_income_expense_report(
        self, start_date: datetime, end_date: datetime
    ) -> dict:
        """Generate income vs expense report."""
        # Implementation here
        pass

    def generate_category_report(
        self, start_date: datetime, end_date: datetime
    ) -> dict:
        """Generate spending by category report."""
        # Implementation here
        pass

    def generate_budget_report(self, start_date: datetime, end_date: datetime) -> dict:
        """Generate budget performance report."""
        # Implementation here
        pass


def seed_default_categories():
    """
    Seed the database with default categories and subcategories.
    Only seeds if no categories exist in the database.
    """
    db = SessionLocal()
    try:
        # Check if any Category records exist
        existing_categories = db.query(Category).first()
        if existing_categories:
            return  # Categories already exist, do nothing
        
        # Define category structure
        categories_data = [
            {
                "name": "Income",
                "subcategories": [
                    "Primary income",
                    "Side income",
                    "Reimbursements",
                    "Refunds",
                    "Other cash inflow"
                ]
            },
            {
                "name": "Housing & Living",
                "subcategories": [
                    "Rent / Mortgage",
                    "Property tax",
                    "HOA",
                    "Electric",
                    "Gas",
                    "Water / Sewer",
                    "Trash",
                    "Internet",
                    "Cell phones",
                    "Appliances (repair/replacement fund)",
                    "Home maintenance",
                    "Furniture & household supplies"
                ]
            },
            {
                "name": "Transportation",
                "subcategories": [
                    "Car payment",
                    "Auto insurance",
                    "Fuel",
                    "Maintenance & repairs",
                    "Registration / plates",
                    "Parking / tolls",
                    "Car wash",
                    "Public transportation / rideshare"
                ]
            },
            {
                "name": "Insurance",
                "subcategories": [
                    "Health insurance",
                    "Dental insurance",
                    "Vision insurance",
                    "Auto insurance",
                    "Renters / Homeowners insurance",
                    "Life insurance (term)",
                    "Disability insurance",
                    "Umbrella insurance"
                ]
            },
            {
                "name": "Health & Wellness",
                "subcategories": [
                    "Doctor visits",
                    "Specialist visits",
                    "Prescriptions",
                    "Labs / imaging",
                    "Medical devices",
                    "Medical copays / deductibles",
                    "Therapy",
                    "Psychiatry",
                    "Mental health medications",
                    "Wellness apps / programs",
                    "Gym / fitness",
                    "Supplements",
                    "Preventive care",
                    "Alternative treatments"
                ]
            },
            {
                "name": "Food",
                "subcategories": [
                    "Groceries",
                    "Household consumables",
                    "Meal prep services",
                    "Restaurants",
                    "Fast food",
                    "Coffee shops",
                    "Delivery (DoorDash / Uber Eats, etc.)"
                ]
            },
            {
                "name": "Credit & Debt",
                "subcategories": [
                    "Credit card – General",
                    "Credit card – Store",
                    "Personal loans",
                    "Student loans",
                    "Buy now / pay later",
                    "Medical debt"
                ]
            },
            {
                "name": "Savings & Emergency",
                "subcategories": [
                    "Emergency fund – general",
                    "Medical buffer",
                    "Auto buffer",
                    "Housing buffer",
                    "Down payment savings",
                    "Travel savings",
                    "Holiday savings",
                    "School expenses savings",
                    "Home upgrades savings",
                    "Long-term savings",
                    "Retirement – 401(k)",
                    "Retirement – IRA / Roth",
                    "Retirement – Employer match"
                ]
            },
            {
                "name": "Subscriptions",
                "subcategories": [
                    "Streaming services",
                    "Amazon Prime",
                    "Audible / Kindle",
                    "Cloud storage",
                    "Software / apps",
                    "Gaming subscriptions",
                    "Digital content"
                ]
            },
            {
                "name": "Children & Family",
                "subcategories": [
                    "Childcare",
                    "School fees",
                    "Lunch accounts",
                    "Activities & sports",
                    "Kids clothing",
                    "Babysitters",
                    "Kids medical copays",
                    "Kids gifts / birthdays"
                ]
            },
            {
                "name": "Miscellaneous",
                "subcategories": [
                    "Gifts & giving",
                    "Clothing (adult)",
                    "Personal care (hair, nails, skincare)",
                    "Entertainment",
                    "Hobbies",
                    "Impulse purchases"
                ]
            },
            {
                "name": "Fees & Penalties",
                "subcategories": [
                    "Bank fees",
                    "Late fees",
                    "Interest charges",
                    "Convenience fees"
                ]
            }
        ]
        
        # Insert categories and subcategories
        for cat_data in categories_data:
            category = Category(
                name=cat_data["name"],
                is_default=True
            )
            db.add(category)
            db.flush()  # Flush to get the category ID
            
            # Add subcategories for this category
            for subcat_name in cat_data["subcategories"]:
                subcategory = Subcategory(
                    category_id=category.id,
                    name=subcat_name,
                    is_active=True
                )
                db.add(subcategory)
        
        # Commit all changes
        db.commit()
    finally:
        db.close()


def get_all_categories():
    """Get all categories from the database."""
    db = SessionLocal()
    try:
        return db.query(Category).order_by(Category.name).all()
    finally:
        db.close()


def get_subcategories_by_category(category_id: int):
    """Get all subcategories for a given category."""
    db = SessionLocal()
    try:
        return db.query(Subcategory).filter(
            Subcategory.category_id == category_id,
            Subcategory.is_active == True
        ).order_by(Subcategory.name).all()
    finally:
        db.close()

