"""
MoneyBook Pro - Main Entry Point
"""
import sys
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from PyQt6.QtWidgets import QApplication
from data.database import init_db
from core.services import seed_default_categories
from ui.app_window import AppWindow


def main():
    """Application entry point."""
    # Initialize database before creating UI
    init_db()
    seed_default_categories()
    
    app = QApplication(sys.argv)
    window = AppWindow()
    window.run()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()

