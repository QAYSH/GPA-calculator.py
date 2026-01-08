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
    
    def create_history_tab(self):
        """Create the history tab"""
        history_tab = QWidget()
        layout = QVBoxLayout(history_tab)
        
        # History table
        self.history_table = QTableWidget()
        self.history_table.setColumnCount(4)
        self.history_table.setHorizontalHeaderLabels(["ID", "Expression", "Result", "Timestamp"])
        self.history_table.horizontalHeader().setStretchLastSection(True)
        layout.addWidget(self.history_table)
        
        # History controls
        control_layout = QHBoxLayout()
        
        self.refresh_history_button = QPushButton("Refresh")
        self.refresh_history_button.clicked.connect(self.refresh_history)
        
        self.clear_history_button = QPushButton("Clear History")
        self.clear_history_button.clicked.connect(self.clear_history)
        
        self.export_csv_button = QPushButton("Export to CSV")
        self.export_csv_button.clicked.connect(self.export_history_csv)
        
        self.export_excel_button = QPushButton("Export to Excel")
        self.export_excel_button.clicked.connect(self.export_history_excel)
        
        control_layout.addWidget(self.refresh_history_button)
        control_layout.addWidget(self.clear_history_button)
        control_layout.addWidget(self.export_csv_button)
        control_layout.addWidget(self.export_excel_button)
        
        layout.addLayout(control_layout)
        
        self.tabs.addTab(history_tab, "History")
        self.refresh_history()
    
    def create_menu_bar(self):
        """Create the menu bar"""
        menubar = self.menuBar()
        
        # File menu
        file_menu = menubar.addMenu("File")
        
        export_action = QAction("Export History...", self)
        export_action.triggered.connect(self.export_history_dialog)
        file_menu.addAction(export_action)
        
        file_menu.addSeparator()
        
        exit_action = QAction("Exit", self)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # View menu
        view_menu = menubar.addMenu("View")
        
        theme_action = QAction("Toggle Dark/Light Theme", self)
        theme_action.triggered.connect(self.toggle_theme)
        view_menu.addAction(theme_action)
        
        # Help menu
        help_menu = menubar.addMenu("Help")
        
        about_action = QAction("About", self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)
        
        docs_action = QAction("User Manual", self)
        docs_action.triggered.connect(self.show_user_manual)
        help_menu.addAction(docs_action)
    
    def calculate(self):
        """Perform calculation"""
        expression = self.display.text()
        if not expression:
            return
        
        result = self.calculator.evaluate_expression(expression)
        
        # Display result
        self.result_display.setText(f"{expression} = {result}")
        
        # Add to history
        self.history_manager.add_entry(expression, result)
        
        # Update status
        self.status_bar.showMessage(f"Calculated: {expression} = {result}", 3000)
        
        # Refresh history table
        self.refresh_history()
    
    def clear_calculator(self):
        """Clear calculator display"""
        self.display.clear()
        self.result_display.clear()
    
    def plot_graph(self):
        """Plot the graph"""
        expression = self.graph_expression.text()
        if not expression:
            QMessageBox.warning(self, "Warning", "Please enter an expression to plot")
            return
        
        x_min = self.x_min_input.value()
        x_max = self.x_max_input.value()
        
        # Add to graph history
        self.history_manager.add_graph_entry(expression, (x_min, x_max))
        
        # Plot the graph
        self.graph_canvas.plot_expression(expression, x_min, x_max)
        
        self.status_bar.showMessage(f"Plotted: {expression} from x={x_min} to {x_max}", 3000)
        self.refresh_history()
    
    def clear_graph(self):
        """Clear the graph"""
        self.graph_canvas.clear_plot()
    
    def save_graph(self):
        """Save the current graph to file"""
        filename, _ = QFileDialog.getSaveFileName(
            self, "Save Graph", "", "PNG Files (*.png);;PDF Files (*.pdf);;All Files (*)"
        )
        if filename:
            self.graph_canvas.save_plot(filename)
            self.status_bar.showMessage(f"Graph saved to {filename}", 3000)
    
    def refresh_history(self):
        """Refresh the history table"""
        self.history_table.setRowCount(0)
        
        for entry in self.history_manager.history:
            row = self.history_table.rowCount()
            self.history_table.insertRow(row)
            
            self.history_table.setItem(row, 0, QTableWidgetItem(str(entry['id'])))
            self.history_table.setItem(row, 1, QTableWidgetItem(entry['expression']))
            self.history_table.setItem(row, 2, QTableWidgetItem(str(entry['result'])))
            self.history_table.setItem(row, 3, QTableWidgetItem(entry['timestamp']))
    
    def clear_history(self):
        """Clear all history"""
        reply = QMessageBox.question(
            self, "Clear History", 
            "Are you sure you want to clear all history?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            self.history_manager.clear_history()
            self.refresh_history()
            self.status_bar.showMessage("History cleared", 3000)
    
    def export_history_csv(self):
        """Export history to CSV"""
        filename = self.history_manager.export_to_csv()
        QMessageBox.information(self, "Export Successful", 
                              f"History exported to {filename}")
    
    def export_history_excel(self):
        """Export history to Excel"""
        filename = self.history_manager.export_to_excel()
        QMessageBox.information(self, "Export Successful", 
                              f"History exported to {filename}")
    
    def export_history_dialog(self):
        """Show export history dialog"""
        dialog = QDialog(self)
        dialog.setWindowTitle("Export History")
        layout = QVBoxLayout(dialog)
        
        form = QFormLayout()
        
        format_combo = QComboBox()
        format_combo.addItems(["CSV", "Excel", "JSON", "TXT"])
        form.addRow("Format:", format_combo)
        
        layout.addLayout(form)
        
        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | 
            QDialogButtonBox.StandardButton.Cancel
        )
        buttons.accepted.connect(dialog.accept)
        buttons.rejected.connect(dialog.reject)
        layout.addWidget(buttons)
        
        if dialog.exec() == QDialog.DialogCode.Accepted:
            format_choice = format_combo.currentText()
            # Implementation for different formats would go here
    
    def toggle_theme(self):
        """Toggle between dark and light themes"""
        # Simplified theme toggle - would need full implementation
        QMessageBox.information(self, "Theme Toggle", 
                              "Theme toggle functionality would be implemented here")
    
    def show_about(self):
        """Show about dialog"""
        about_text = """
        Scientific Calculator with Graphing & History
        
        Version 1.0
        Developed for Bells University of Technology - ICT323 Project
        
        Features:
        - Scientific calculations with 50+ functions
        - Function graphing with zoom/pan
        - Calculation history with search & export
        - Modern dark theme UI
        
        © 2025 Student Team - All rights reserved
        """
        QMessageBox.about(self, "About", about_text)
    
    def show_user_manual(self):
        """Show user manual"""
        manual_text = """
        USER MANUAL - Scientific Calculator
        
        1. CALCULATOR TAB:
           - Enter expressions in the input field
           - Use buttons or keyboard for input
           - Press Enter or click Calculate
        
        2. GRAPHING TAB:
           - Enter function of x (e.g., sin(x))
           - Set x range
           - Click Plot to visualize
        
        3. HISTORY TAB:
           - View all calculations
           - Export to CSV/Excel
           - Clear history
        
        Keyboard Shortcuts:
        - Enter: Calculate
        - Ctrl+C: Copy result
        - Ctrl+S: Save graph
        - Ctrl+Q: Exit
        """
        dialog = QDialog(self)
        dialog.setWindowTitle("User Manual")
        dialog.setMinimumSize(500, 400)
        
        text_edit = QTextEdit()
        text_edit.setPlainText(manual_text)
        text_edit.setReadOnly(True)
        
        layout = QVBoxLayout(dialog)
        layout.addWidget(text_edit)
        
        dialog.exec()

# Note: Need to add QComboBox import for the export dialog
from PyQt6.QtWidgets import QComboBox