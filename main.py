"""
main.py - Entry point for the Scientific Calculator application
"""
import sys
import os

# Add src directory to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from PyQt6.QtWidgets import QApplication
from src.gui import CalculatorGUI
