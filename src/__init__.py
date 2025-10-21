"""
Sudoku Game Package
==================

A complete Sudoku game implementation with multiple interfaces.

Modules:
- sudoku_core: Core game logic and algorithms
- cli_interface: Command-line interface
- web_interface: Flask web application
"""

from .sudoku_core import SudokuGame
from .cli_interface import cli_interface, generate_multiple_puzzles
from .web_interface import run_web_app

__version__ = "1.0.0"
__author__ = "Sudoku Game Team"

__all__ = [
    'SudokuGame',
    'cli_interface', 
    'generate_multiple_puzzles',
    'run_web_app'
]
