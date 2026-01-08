"""
graph_plotter.py - Graphing functionality using Matplotlib
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from matplotlib.backends.backend_qt5agg import NavigationToolbar2QT as NavigationToolbar
from PyQt6.QtWidgets import QVBoxLayout, QWidget

class GraphCanvas(QWidget):
    """Matplotlib canvas widget for PyQt"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        
        # Create figure and canvas
        self.figure = Figure(figsize=(8, 6), dpi=100)
        self.canvas = FigureCanvas(self.figure)
        self.toolbar = NavigationToolbar(self.canvas, self)
        
        # Setup layout
        layout = QVBoxLayout()
        layout.addWidget(self.toolbar)
        layout.addWidget(self.canvas)
        self.setLayout(layout)
        
        # Initialize axes
        self.ax = self.figure.add_subplot(111)
        self.clear_plot()
    
    def plot_expression(self, expression: str, x_min: float, x_max: float, 
                       num_points: int = 100):
        """
        Plot a mathematical expression
        """
        from .calculator import ScientificCalculator
        
        # Clear previous plot
        self.ax.clear()
        
        # Calculate points
        calc = ScientificCalculator()
        x_vals, y_vals = calc.calculate_expression_range(expression, x_min, x_max, num_points)
        
        # Plot
        self.ax.plot(x_vals, y_vals, 'b-', linewidth=2, label=expression)
        self.ax.axhline(y=0, color='k', linestyle='-', alpha=0.3)
        self.ax.axvline(x=0, color='k', linestyle='-', alpha=0.3)
        self.ax.grid(True, alpha=0.3)
        self.ax.set_xlabel('x')
        self.ax.set_ylabel('y = f(x)')
        self.ax.set_title(f'Graph of: {expression}')
        self.ax.legend()
        
        # Adjust limits
        valid_y = y_vals[np.isfinite(y_vals)]
        if len(valid_y) > 0:
            y_min, y_max = np.nanmin(valid_y), np.nanmax(valid_y)
            y_range = y_max - y_min if y_max != y_min else 1
            self.ax.set_ylim(y_min - 0.1*y_range, y_max + 0.1*y_range)
        
        self.canvas.draw()
    
    def plot_multiple(self, expressions: list, x_min: float, x_max: float):
        """Plot multiple expressions on the same graph"""
        self.ax.clear()
        
        colors = ['b-', 'r-', 'g-', 'm-', 'c-']
        from .calculator import ScientificCalculator
        calc = ScientificCalculator()
        
        for idx, expr in enumerate(expressions):
            x_vals, y_vals = calc.calculate_expression_range(expr, x_min, x_max)
            color = colors[idx % len(colors)]
            self.ax.plot(x_vals, y_vals, color, linewidth=2, label=expr)
        
        self.ax.axhline(y=0, color='k', linestyle='-', alpha=0.3)
        self.ax.axvline(x=0, color='k', linestyle='-', alpha=0.3)
        self.ax.grid(True, alpha=0.3)
        self.ax.set_xlabel('x')
        self.ax.set_ylabel('y')
        self.ax.set_title('Multiple Functions Graph')
        self.ax.legend()
        
        self.canvas.draw()
    
    def clear_plot(self):
        """Clear the plot"""
        self.ax.clear()
        self.ax.axhline(y=0, color='k', linestyle='-', alpha=0.3)
        self.ax.axvline(x=0, color='k', linestyle='-', alpha=0.3)
        self.ax.grid(True, alpha=0.3)
        self.ax.set_xlabel('x')
        self.ax.set_ylabel('y')
        self.ax.set_title('Enter an expression to plot (e.g., sin(x))')
        self.canvas.draw()
    
    def save_plot(self, filename: str):
        """Save plot to file"""
        self.figure.savefig(filename, dpi=300, bbox_inches='tight')