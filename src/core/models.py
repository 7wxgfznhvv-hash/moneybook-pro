"""
SQLAlchemy ORM models for MoneyBook Pro.
"""
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Numeric, Text, ForeignKey
from sqlalchemy.orm import relationship
from data.database import Base


class Category(Base):
    """Represents a transaction category."""
    
    __tablename__ = "categories"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False, index=True)
    description = Column(String(255), nullable=True)
    is_default = Column(Boolean, default=True, nullable=False)
    
    # Relationship to Subcategory
    subcategories = relationship("Subcategory", back_populates="category", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Category(id={self.id}, name='{self.name}', is_default={self.is_default})>"


class Subcategory(Base):
    """Represents a subcategory within a category."""
    
    __tablename__ = "subcategories"
    
    id = Column(Integer, primary_key=True, index=True)
    category_id = Column(Integer, ForeignKey("categories.id"), nullable=False, index=True)
    name = Column(String(100), nullable=False)
    description = Column(String(255), nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)
    
    # Relationship back to Category
    category = relationship("Category", back_populates="subcategories")
    
    def __repr__(self):
        return f"<Subcategory(id={self.id}, name='{self.name}', category_id={self.category_id}, is_active={self.is_active})>"


class Account(Base):
    """Represents a financial account."""
    
    __tablename__ = "accounts"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False, index=True)
    type = Column(String(50), nullable=False)  # e.g. 'checking', 'savings', 'credit_card', 'loan', 'cash'
    starting_balance = Column(Numeric(12, 2), default=0, nullable=False)
    current_balance = Column(Numeric(12, 2), default=0, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
    
    # Relationship to Transaction
    transactions = relationship("Transaction", back_populates="account", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Account(id={self.id}, name='{self.name}', type='{self.type}', current_balance={self.current_balance}, is_active={self.is_active})>"


class Transaction(Base):
    """Represents a financial transaction."""
    
    __tablename__ = "transactions"
    
    id = Column(Integer, primary_key=True, index=True)
    date = Column(DateTime, nullable=False, index=True)
    account_id = Column(Integer, ForeignKey("accounts.id"), nullable=False, index=True)
    amount = Column(Numeric(12, 2), nullable=False)  # positive for income, negative for expense
    payee = Column(String(255), nullable=True)
    category_id = Column(Integer, ForeignKey("categories.id"), nullable=True, index=True)
    subcategory_id = Column(Integer, ForeignKey("subcategories.id"), nullable=True, index=True)
    tags = Column(String(255), nullable=True)  # simple comma-separated tags
    notes = Column(Text, nullable=True)
    is_recurring = Column(Boolean, default=False, nullable=False)
    is_fee = Column(Boolean, default=False, nullable=False)
    
    # Relationships
    account = relationship("Account", back_populates="transactions")
    category = relationship("Category")
    subcategory = relationship("Subcategory")
    
    def __repr__(self):
        return f"<Transaction(id={self.id}, date={self.date}, amount={self.amount}, account_id={self.account_id}, payee='{self.payee}')>"
