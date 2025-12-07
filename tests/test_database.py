"""
Tests for database operations.
"""
import pytest
import tempfile
import os
from pathlib import Path

from src.data.database import Database
from src.data.migrations import run_migrations


class TestDatabase:
    """Tests for Database class."""

    def test_database_initialization(self):
        """Test database initialization."""
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = os.path.join(tmpdir, "test.db")
            db = Database(db_path=db_path)
            assert db.db_path == db_path

    def test_schema_creation(self):
        """Test database schema creation."""
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = os.path.join(tmpdir, "test.db")
            db = Database(db_path=db_path)
            run_migrations(db)

            # Verify tables exist
            tables = db.execute_query(
                "SELECT name FROM sqlite_master WHERE type='table'"
            )
            table_names = [table["name"] for table in tables]
            assert "transactions" in table_names
            assert "budgets" in table_names
            assert "goals" in table_names
            assert "accounts" in table_names

    def test_execute_query(self):
        """Test executing a query."""
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = os.path.join(tmpdir, "test.db")
            db = Database(db_path=db_path)
            run_migrations(db)

            # Test query
            results = db.execute_query("SELECT COUNT(*) as count FROM transactions")
            assert results[0]["count"] == 0

    def test_execute_insert(self):
        """Test executing an insert."""
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = os.path.join(tmpdir, "test.db")
            db = Database(db_path=db_path)
            run_migrations(db)

            # Test insert
            row_id = db.execute_insert(
                """
                INSERT INTO transactions (amount, description, category, date, transaction_type)
                VALUES (?, ?, ?, ?, ?)
                """,
                ("100.00", "Test", "Food", "2024-01-01", "expense"),
            )
            assert row_id is not None
            assert row_id > 0

