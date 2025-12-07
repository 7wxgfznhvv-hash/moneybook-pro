"""
Application settings and constants for MoneyBook Pro.
"""
from pathlib import Path

# Application metadata
APP_NAME = "MoneyBook Pro"
APP_VERSION = "0.1.0"

# Paths
PROJECT_ROOT = Path(__file__).parent.parent.parent
DATA_DIR = PROJECT_ROOT / "data"
DB_PATH = DATA_DIR / "moneybook.db"

# Database settings
DB_TIMEOUT = 30.0

# Default currency
DEFAULT_CURRENCY = "USD"

# Date formats
DATE_FORMAT = "%Y-%m-%d"
DATETIME_FORMAT = "%Y-%m-%d %H:%M:%S"

# Transaction types
TRANSACTION_TYPES = ["income", "expense"]

# Budget periods
BUDGET_PERIODS = ["daily", "weekly", "monthly", "yearly"]

# Account types
ACCOUNT_TYPES = ["checking", "savings", "credit", "investment", "other"]

# UI settings
WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 800
WINDOW_TITLE = APP_NAME

