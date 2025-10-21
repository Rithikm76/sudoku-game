"""
Configuration Settings for Sudoku Game
======================================

This module contains configuration settings for the Sudoku game application.
"""

import os

# Application Settings
APP_NAME = "Sudoku Game"
APP_VERSION = "1.0.0"
APP_DESCRIPTION = "A complete Sudoku game with multiple interfaces"

# Web Interface Settings
DEFAULT_HOST = "0.0.0.0"
DEFAULT_PORT = 5000
DEBUG_MODE = True

# Game Settings
DEFAULT_BLOCK_SIZE = 3
MIN_BLOCK_SIZE = 2
MAX_BLOCK_SIZE = 5

# Difficulty Settings
DIFFICULTY_LEVELS = {
    'easy': {
        'name': 'Easy',
        'clue_percentage': 0.45,
        'description': '45% of cells filled'
    },
    'medium': {
        'name': 'Medium', 
        'clue_percentage': 0.35,
        'description': '35% of cells filled'
    },
    'hard': {
        'name': 'Hard',
        'clue_percentage': 0.25,
        'description': '25% of cells filled'
    }
}

# File Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SRC_DIR = os.path.join(BASE_DIR, 'src')
TEMPLATES_DIR = os.path.join(BASE_DIR, 'templates')
STATIC_DIR = os.path.join(BASE_DIR, 'static')

# Logging Settings
LOG_LEVEL = 'INFO'
LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'

# Development Settings
DEVELOPMENT_MODE = os.environ.get('DEVELOPMENT', 'false').lower() == 'true'
