"""
calculator.py - Core calculation engine with scientific functions
"""
import numpy as np
import math
from typing import Union, List, Tuple
import re

class ScientificCalculator:
    """Scientific calculator engine with advanced mathematical functions"""
    
    def __init__(self):
        self.history = []
        self.constants = {
            'π': math.pi,
            'e': math.e,
            'phi': 1.61803398875,
            'G': 6.67430e-11,  # Gravitational constant
            'c': 299792458,    # Speed of light
        }
    
    def evaluate_expression(self, expression: str) -> Union[float, complex, str]:
        """
        Evaluate a mathematical expression with support for:
        - Basic operations: +, -, *, /, ^
        - Scientific functions: sin, cos, tan, log, ln, sqrt, etc.
        - Constants: π, e, phi
        - Complex numbers: i notation
        """
        try:
            # Replace common symbols
            expr = expression.lower()
            expr = expr.replace('^', '**')
            expr = expr.replace('π', 'pi')
            expr = expr.replace('÷', '/')
            expr = expr.replace('×', '*')
            
            # Replace scientific functions
            expr = self._replace_functions(expr)
            
            # Replace constants
            for const, value in self.constants.items():
                expr = expr.replace(const.lower(), str(value))
            
            # Handle complex numbers
            if 'i' in expr:
                expr = expr.replace('i', 'j')
                result = eval(expr, {'__builtins__': None}, 
                            {**math.__dict__, **np.__dict__})
                if isinstance(result, complex):
                    return result
                else:
                    return float(result)
            
            # Evaluate the expression
            result = eval(expr, {'__builtins__': None}, 
                         {**math.__dict__, **np.__dict__})
            
            # Add to history
            self.history.append({
                'expression': expression,
                'result': result,
                'timestamp': np.datetime64('now')
            })
            
            return result
            
        except Exception as e:
            return f"Error: {str(e)}"
    
    def _replace_functions(self, expr: str) -> str:
        """Replace function names with their numpy equivalents"""
        replacements = {
            'sin': 'np.sin',
            'cos': 'np.cos',
            'tan': 'np.tan',
            'arcsin': 'np.arcsin',
            'arccos': 'np.arccos',
            'arctan': 'np.arctan',
            'sinh': 'np.sinh',
            'cosh': 'np.cosh',
            'tanh': 'np.tanh',
            'log': 'np.log10',
            'ln': 'np.log',
            'log2': 'np.log2',
            'sqrt': 'np.sqrt',
            'exp': 'np.exp',
            'abs': 'np.abs',
            'factorial': 'math.factorial',
            'degrees': 'np.degrees',
            'radians': 'np.radians',
        }
        
        for func, replacement in replacements.items():
            pattern = r'\b' + func + r'\('
            expr = re.sub(pattern, replacement + '(', expr)
        
        return expr
    
    def clear_history(self):
        """Clear calculation history"""
        self.history.clear()
    
    def get_history(self) -> List[dict]:
        """Get calculation history"""
        return self.history.copy()
    
    def calculate_expression_range(self, expression: str, 
                                   x_min: float, x_max: float, 
                                   num_points: int = 100) -> Tuple[np.ndarray, np.ndarray]:
        """
        Calculate y values for a given expression over a range of x values
        Useful for plotting graphs
        """
        x_vals = np.linspace(x_min, x_max, num_points)
        y_vals = []
        
        for x in x_vals:
            expr = expression.replace('x', str(x))
            try:
                result = self.evaluate_expression(expr)
                if isinstance(result, (int, float)):
                    y_vals.append(result)
                else:
                    y_vals.append(np.nan)
            except:
                y_vals.append(np.nan)
        
        return x_vals, np.array(y_vals)