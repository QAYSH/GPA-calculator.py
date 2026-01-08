"""
history_manager.py - Manage calculation history with file persistence
"""
import json
import pandas as pd
from datetime import datetime
from typing import List, Dict
import os

class HistoryManager:
    """Manages calculation history with save/load functionality"""
    
    def __init__(self, history_file: str = 'data/calculation_history.json'):
        self.history_file = history_file
        self.history = []
        self.load_history()
    
    def add_entry(self, expression: str, result, timestamp=None):
        """Add a calculation to history"""
        entry = {
            'id': len(self.history) + 1,
            'expression': expression,
            'result': str(result),
            'timestamp': timestamp or datetime.now().isoformat(),
            'type': 'calculation'
        }
        self.history.append(entry)
        self.save_history()
        return entry
    
    def add_graph_entry(self, expression: str, x_range: tuple, timestamp=None):
        """Add a graph plot to history"""
        entry = {
            'id': len(self.history) + 1,
            'expression': expression,
            'x_min': x_range[0],
            'x_max': x_range[1],
            'timestamp': timestamp or datetime.now().isoformat(),
            'type': 'graph'
        }
        self.history.append(entry)
        self.save_history()
        return entry
    
    def save_history(self):
        """Save history to JSON file"""
        os.makedirs(os.path.dirname(self.history_file), exist_ok=True)
        with open(self.history_file, 'w') as f:
            json.dump(self.history, f, indent=2)
    
    def load_history(self):
        """Load history from JSON file"""
        try:
            if os.path.exists(self.history_file):
                with open(self.history_file, 'r') as f:
                    self.history = json.load(f)
        except:
            self.history = []
    
    def clear_history(self):
        """Clear all history"""
        self.history = []
        self.save_history()
    
    def get_recent(self, n: int = 10) -> List[Dict]:
        """Get recent n entries"""
        return self.history[-n:] if n <= len(self.history) else self.history
    
    def export_to_csv(self, filename: str = 'data/history_export.csv'):
        """Export history to CSV"""
        df = pd.DataFrame(self.history)
        df.to_csv(filename, index=False)
        return filename
    
    def export_to_excel(self, filename: str = 'data/history_export.xlsx'):
        """Export history to Excel"""
        df = pd.DataFrame(self.history)
        df.to_excel(filename, index=False)
        return filename
    
    def search_history(self, keyword: str) -> List[Dict]:
        """Search history by keyword"""
        results = []
        keyword = keyword.lower()
        for entry in self.history:
            if (keyword in entry['expression'].lower() or 
                keyword in entry['result'].lower()):
                results.append(entry)
        return results