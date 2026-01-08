"""
gui.py - Main GUI application using PyQt6
"""
import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLineEdit, QPushButton, QTextEdit, QTabWidget, QTableWidget,
    QTableWidgetItem, QLabel, QGroupBox, QGridLayout, QMessageBox,
    QFileDialog, QSplitter, QToolBar, QStatusBar, QMenuBar, QMenu,
    QDialog, QDialogButtonBox, QFormLayout, QSpinBox, QDoubleSpinBox
)
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QFont, QIcon, QAction, QPalette, QColor

from .calculator import ScientificCalculator
from .graph_plotter import GraphCanvas
from .history_manager import HistoryManager

class CalculatorGUI(QMainWindow):
    """Main GUI window for the scientific calculator"""
    
    def __init__(self):
        super().__init__()
        self.calculator = ScientificCalculator()
        self.history_manager = HistoryManager()
        self.init_ui()
    
    def init_ui(self):
        """Initialize the user interface"""
        self.setWindowTitle("Scientific Calculator with Graphing & History")
        self.setGeometry(100, 100, 1200, 800)
        
        # Set application style
        self.setStyleSheet("""
            QMainWindow {
                background-color: #2b2b2b;
            }
            QPushButton {
                background-color: #3c3c3c;
                color: white;
                border: 1px solid #555;
                border-radius: 4px;
                padding: 8px;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #4c4c4c;
            }
            QPushButton:pressed {
                background-color: #2c2c2c;
            }
            QLineEdit, QTextEdit, QTableWidget {
                background-color: #3c3c3c;
                color: white;
                border: 1px solid #555;
                border-radius: 4px;
                padding: 5px;
            }
            QTabWidget::pane {
                border: 1px solid #555;
                background-color: #2b2b2b;
            }
            QTabBar::tab {
                background-color: #3c3c3c;
                color: white;
                padding: 8px;
                margin-right: 2px;
            }
            QTabBar::tab:selected {
                background-color: #4c4c4c;
            }
            QLabel {
                color: white;
            }
        """)
        
        # Create central widget and main layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        
        # Create tab widget
        self.tabs = QTabWidget()
        main_layout.addWidget(self.tabs)
        
        # Create tabs
        self.create_calculator_tab()
        self.create_graphing_tab()
        self.create_history_tab()
        
        # Create status bar
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.showMessage("Ready")
        
        # Create menu bar
        self.create_menu_bar()
    
    def create_calculator_tab(self):
        """Create the calculator tab"""
        calculator_tab = QWidget()
        layout = QVBoxLayout(calculator_tab)
        
        # Input display
        self.display = QLineEdit()
        self.display.setFont(QFont("Courier", 16))
        self.display.setPlaceholderText("Enter expression (e.g., sin(π/2) + 2^3)")
        self.display.returnPressed.connect(self.calculate)
        layout.addWidget(self.display)
        
        # Button grid for quick input
        button_grid = self.create_button_grid()
        layout.addLayout(button_grid)
        
        # Result display
        result_group = QGroupBox("Result")
        result_layout = QVBoxLayout()
        self.result_display = QTextEdit()
        self.result_display.setFont(QFont("Courier", 14))
        self.result_display.setReadOnly(True)
        self.result_display.setMaximumHeight(100)
        result_layout.addWidget(self.result_display)
        result_group.setLayout(result_layout)
        layout.addWidget(result_group)
        
        # Control buttons
        control_layout = QHBoxLayout()
        self.calc_button = QPushButton("Calculate (Enter)")
        self.calc_button.clicked.connect(self.calculate)
        self.clear_button = QPushButton("Clear")
        self.clear_button.clicked.connect(self.clear_calculator)
        control_layout.addWidget(self.calc_button)
        control_layout.addWidget(self.clear_button)
        layout.addLayout(control_layout)
        
        self.tabs.addTab(calculator_tab, "Calculator")
    
    def create_button_grid(self):
        """Create grid of calculator buttons"""
        grid = QGridLayout()
        
        # Button definitions
        buttons = [
            ('7', '8', '9', '/', 'sin('),
            ('4', '5', '6', '*', 'cos('),
            ('1', '2', '3', '-', 'tan('),
            ('0', '.', 'π', '+', 'log('),
            ('(', ')', '^', '√(', 'ln('),
            ('e', '←', 'C', '=', '**')
        ]
        
        # Add buttons to grid
        for row, row_buttons in enumerate(buttons):
            for col, text in enumerate(row_buttons):
                btn = QPushButton(text)
                btn.clicked.connect(lambda checked, t=text: self.on_button_click(t))
                grid.addWidget(btn, row, col)
        
        return grid
    
    def on_button_click(self, text):
        """Handle button clicks"""
        if text == '=':
            self.calculate()
        elif text == 'C':
            self.display.clear()
        elif text == '←':
            current = self.display.text()
            self.display.setText(current[:-1])
        elif text == '√(':
            self.display.setText(self.display.text() + 'sqrt(')
        else:
            self.display.setText(self.display.text() + text)
    
    def create_graphing_tab(self):
        """Create the graphing tab"""
        graphing_tab = QWidget()
        layout = QVBoxLayout(graphing_tab)
        
        # Input area for graphing
        graph_input_layout = QHBoxLayout()
        
        self.graph_expression = QLineEdit()
        self.graph_expression.setPlaceholderText("Enter function of x (e.g., sin(x) * x^2)")
        graph_input_layout.addWidget(QLabel("f(x) ="))
        graph_input_layout.addWidget(self.graph_expression)
        
        # Range inputs
        self.x_min_input = QDoubleSpinBox()
        self.x_min_input.setRange(-1000, 1000)
        self.x_min_input.setValue(-10)
        self.x_min_input.setSingleStep(0.5)
        
        self.x_max_input = QDoubleSpinBox()
        self.x_max_input.setRange(-1000, 1000)
        self.x_max_input.setValue(10)
        self.x_max_input.setSingleStep(0.5)
        
        graph_input_layout.addWidget(QLabel("x min:"))
        graph_input_layout.addWidget(self.x_min_input)
        graph_input_layout.addWidget(QLabel("x max:"))
        graph_input_layout.addWidget(self.x_max_input)
        
        # Plot button
        self.plot_button = QPushButton("Plot")
        self.plot_button.clicked.connect(self.plot_graph)
        graph_input_layout.addWidget(self.plot_button)
        
        # Clear plot button
        self.clear_plot_button = QPushButton("Clear Plot")
        self.clear_plot_button.clicked.connect(self.clear_graph)
        graph_input_layout.addWidget(self.clear_plot_button)
        
        # Save plot button
        self.save_plot_button = QPushButton("Save Plot")
        self.save_plot_button.clicked.connect(self.save_graph)
        graph_input_layout.addWidget(self.save_plot_button)
        
        layout.addLayout(graph_input_layout)
        
        # Create graph canvas
        self.graph_canvas = GraphCanvas()
        layout.addWidget(self.graph_canvas)
        
        self.tabs.addTab(graphing_tab, "Graphing")
    
