"""
Main application window for MoneyBook Pro.
"""
from PyQt6.QtWidgets import (
    QMainWindow,
    QLabel,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QStackedWidget,
    QMenuBar,
    QMessageBox,
)
from PyQt6.QtCore import Qt
from ui.transactions_view import TransactionsView


class AppWindow(QMainWindow):
    """Main application window controller."""

    def __init__(self):
        """Initialize the main application window."""
        super().__init__()
        self.setWindowTitle("MoneyBook Pro")
        self.setGeometry(100, 100, 800, 600)
        
        # Create menu bar
        self._create_menu_bar()
        
        # Create central widget with sidebar and stacked widget
        self._create_central_widget()

    def _create_menu_bar(self):
        """Create the application menu bar."""
        menubar = self.menuBar()
        
        # File menu
        file_menu = menubar.addMenu("File")
        exit_action = file_menu.addAction("Exit")
        exit_action.triggered.connect(self.close)
        
        # Help menu
        help_menu = menubar.addMenu("Help")
        about_action = help_menu.addAction("About")
        about_action.triggered.connect(self._show_about)

    def _create_central_widget(self):
        """Create the central widget with sidebar and stacked widget."""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Create horizontal layout for sidebar and content
        main_layout = QHBoxLayout()
        central_widget.setLayout(main_layout)
        
        # Create sidebar with navigation buttons
        sidebar = self._create_sidebar()
        main_layout.addWidget(sidebar)
        
        # Create stacked widget for views
        self.stacked_widget = self._create_stacked_widget()
        main_layout.addWidget(self.stacked_widget, stretch=1)

    def _create_sidebar(self):
        """Create the left sidebar with navigation buttons."""
        sidebar = QWidget()
        sidebar.setFixedWidth(150)
        sidebar_layout = QVBoxLayout()
        sidebar.setLayout(sidebar_layout)
        
        # Navigation buttons
        self.dashboard_btn = QPushButton("Dashboard")
        self.transactions_btn = QPushButton("Transactions")
        self.budgets_btn = QPushButton("Budgets")
        self.goals_btn = QPushButton("Goals")
        
        # Connect buttons to view switching
        self.dashboard_btn.clicked.connect(lambda: self._switch_view(0))
        self.transactions_btn.clicked.connect(lambda: self._switch_view(1))
        self.budgets_btn.clicked.connect(lambda: self._switch_view(2))
        self.goals_btn.clicked.connect(lambda: self._switch_view(3))
        
        # Add buttons to sidebar
        sidebar_layout.addWidget(self.dashboard_btn)
        sidebar_layout.addWidget(self.transactions_btn)
        sidebar_layout.addWidget(self.budgets_btn)
        sidebar_layout.addWidget(self.goals_btn)
        sidebar_layout.addStretch()  # Push buttons to top
        
        return sidebar

    def _create_stacked_widget(self):
        """Create the stacked widget with placeholder views."""
        stacked_widget = QStackedWidget()
        
        # Create placeholder views
        dashboard_view = QLabel("Dashboard")
        dashboard_view.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        transactions_view = TransactionsView()
        
        budgets_view = QLabel("Budgets")
        budgets_view.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        goals_view = QLabel("Goals")
        goals_view.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Add views to stacked widget
        stacked_widget.addWidget(dashboard_view)
        stacked_widget.addWidget(transactions_view)
        stacked_widget.addWidget(budgets_view)
        stacked_widget.addWidget(goals_view)
        
        # Set initial view to Dashboard
        stacked_widget.setCurrentIndex(0)
        
        return stacked_widget

    def _switch_view(self, index):
        """Switch to the view at the given index."""
        self.stacked_widget.setCurrentIndex(index)

    def _show_about(self):
        """Show the About dialog."""
        QMessageBox.about(
            self,
            "About MoneyBook Pro",
            "MoneyBook Pro\n\nA comprehensive personal finance management application.\n\nVersion 0.1.0"
        )

    def run(self):
        """Start the application main loop."""
        self.show()

