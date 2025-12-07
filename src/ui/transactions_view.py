"""
Transactions view for managing and viewing transactions.
"""
from datetime import datetime
from decimal import Decimal
from typing import Optional

from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QDialog,
    QFormLayout,
    QDateEdit,
    QLineEdit,
    QDoubleSpinBox,
    QComboBox,
    QTextEdit,
    QDialogButtonBox,
    QMessageBox,
)
from PyQt6.QtCore import QDate, Qt

from data.database import SessionLocal
from core.services import TransactionService, get_all_categories, get_subcategories_by_category


class AddTransactionDialog(QDialog):
    """Dialog for adding a new transaction."""

    def __init__(self, parent=None):
        """Initialize the add transaction dialog."""
        super().__init__(parent)
        self.setWindowTitle("Add Transaction")
        self.setModal(True)
        self.resize(500, 400)
        
        # Form fields
        self.date_edit = QDateEdit()
        self.date_edit.setDate(QDate.currentDate())
        self.date_edit.setCalendarPopup(True)
        
        self.payee_edit = QLineEdit()
        
        self.amount_spin = QDoubleSpinBox()
        self.amount_spin.setDecimals(2)
        self.amount_spin.setRange(-999999.99, 999999.99)
        self.amount_spin.setValue(0.00)
        
        self.account_edit = QLineEdit()
        
        self.category_combo = QComboBox()
        self.category_combo.currentIndexChanged.connect(self._on_category_changed)
        
        self.subcategory_combo = QComboBox()
        
        self.tags_edit = QLineEdit()
        
        self.notes_edit = QTextEdit()
        self.notes_edit.setMaximumHeight(100)
        
        # Buttons
        button_box = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Save | QDialogButtonBox.StandardButton.Cancel
        )
        button_box.accepted.connect(self._on_save)
        button_box.rejected.connect(self.reject)
        
        # Layout
        layout = QFormLayout()
        layout.addRow("Date:", self.date_edit)
        layout.addRow("Payee:", self.payee_edit)
        layout.addRow("Amount:", self.amount_spin)
        layout.addRow("Account Name:", self.account_edit)
        layout.addRow("Category:", self.category_combo)
        layout.addRow("Subcategory:", self.subcategory_combo)
        layout.addRow("Tags:", self.tags_edit)
        layout.addRow("Notes:", self.notes_edit)
        layout.addRow(button_box)
        
        self.setLayout(layout)
        
        # Load categories
        self._load_categories()
    
    def _load_categories(self):
        """Load categories into the combo box."""
        categories = get_all_categories()
        self.category_combo.clear()
        self.category_combo.addItem("", None)  # Empty option
        for category in categories:
            self.category_combo.addItem(category.name, category.id)
    
    def _on_category_changed(self, index: int):
        """Handle category selection change."""
        category_id = self.category_combo.itemData(index)
        self.subcategory_combo.clear()
        
        if category_id:
            subcategories = get_subcategories_by_category(category_id)
            self.subcategory_combo.addItem("", None)  # Empty option
            for subcategory in subcategories:
                self.subcategory_combo.addItem(subcategory.name, subcategory.id)
    
    def _on_save(self):
        """Handle save button click."""
        # Validate required fields
        if not self.account_edit.text().strip():
            QMessageBox.warning(self, "Validation Error", "Account Name is required.")
            return
        
        # Get values
        date = self.date_edit.date().toPyDate()
        date_time = datetime.combine(date, datetime.min.time())
        payee = self.payee_edit.text().strip() or None
        amount = Decimal(str(self.amount_spin.value()))
        account_name = self.account_edit.text().strip()
        category_id = self.category_combo.currentData()
        subcategory_id = self.subcategory_combo.currentData()
        tags = self.tags_edit.text().strip() or None
        notes = self.notes_edit.toPlainText().strip() or None
        
        # Create transaction
        try:
            db = SessionLocal()
            service = TransactionService(db)
            service.create_transaction(
                date=date_time,
                account_name=account_name,
                amount=amount,
                payee=payee,
                category_id=category_id,
                subcategory_id=subcategory_id,
                tags=tags,
                notes=notes
            )
            db.close()
            self.accept()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to create transaction: {str(e)}")


class TransactionsView(QWidget):
    """Transactions view component."""

    def __init__(self):
        """Initialize the transactions view."""
        super().__init__()
        self._setup_ui()
        self._load_transactions()
    
    def _setup_ui(self):
        """Set up the UI components."""
        layout = QVBoxLayout()
        self.setLayout(layout)
        
        # Add Transaction button
        add_btn = QPushButton("Add Transaction")
        add_btn.clicked.connect(self._on_add_transaction)
        layout.addWidget(add_btn)
        
        # Transactions table
        self.table = QTableWidget()
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels([
            "Date",
            "Account",
            "Payee",
            "Category",
            "Subcategory",
            "Amount",
            "Tags"
        ])
        self.table.setAlternatingRowColors(True)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.horizontalHeader().setStretchLastSection(True)
        layout.addWidget(self.table)
    
    def _on_add_transaction(self):
        """Handle Add Transaction button click."""
        dialog = AddTransactionDialog(self)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            self._load_transactions()
    
    def _load_transactions(self):
        """Load transactions into the table."""
        try:
            db = SessionLocal()
            service = TransactionService(db)
            transactions = service.get_all_transactions()
            db.close()
            
            self.table.setRowCount(len(transactions))
            
            for row, transaction in enumerate(transactions):
                # Date
                date_str = transaction.date.strftime("%Y-%m-%d")
                self.table.setItem(row, 0, QTableWidgetItem(date_str))
                
                # Account name
                account_name = transaction.account.name if transaction.account else "N/A"
                self.table.setItem(row, 1, QTableWidgetItem(account_name))
                
                # Payee
                payee = transaction.payee or ""
                self.table.setItem(row, 2, QTableWidgetItem(payee))
                
                # Category
                category_name = transaction.category.name if transaction.category else ""
                self.table.setItem(row, 3, QTableWidgetItem(category_name))
                
                # Subcategory
                subcategory_name = transaction.subcategory.name if transaction.subcategory else ""
                self.table.setItem(row, 4, QTableWidgetItem(subcategory_name))
                
                # Amount
                amount_str = f"{float(transaction.amount):.2f}"
                amount_item = QTableWidgetItem(amount_str)
                if transaction.amount < 0:
                    amount_item.setForeground(Qt.GlobalColor.red)
                else:
                    amount_item.setForeground(Qt.GlobalColor.green)
                self.table.setItem(row, 5, amount_item)
                
                # Tags
                tags = transaction.tags or ""
                self.table.setItem(row, 6, QTableWidgetItem(tags))
            
            # Resize columns to content
            self.table.resizeColumnsToContents()
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load transactions: {str(e)}")
