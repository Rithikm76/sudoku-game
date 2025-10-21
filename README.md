# 🧩 Sudoku Game

A complete Sudoku game implementation with multiple interfaces including web UI, command-line interface, and puzzle generation.

## ✨ Features

- **Multiple Interfaces**: Web UI, CLI, and puzzle generation
- **Flexible Board Sizes**: Support for 4x4, 9x9, 16x16, 25x25, etc.
- **Difficulty Levels**: Easy, Medium, Hard
- **Modern Web Interface**: Beautiful, responsive design
- **Complete Game Logic**: Generation, solving, validation
- **Well-Organized Code**: Modular structure with separate components

## 🚀 Quick Start

### Web Interface (Recommended)
```bash
python main.py --web
```
Then open your browser to `http://localhost:5000`

### Command Line Interface
```bash
python main.py --cli
```

### Generate Sample Puzzles
```bash
python main.py --generate
```

## 📁 Project Structure

```
sudoku project/
├── main.py                 # Main entry point
├── config.py              # Configuration settings
├── requirements.txt       # Python dependencies
├── README.md             # This file
└── src/                  # Source code
    ├── __init__.py       # Package initialization
    ├── sudoku_core.py    # Core game logic
    ├── cli_interface.py  # Command-line interface
    └── web_interface.py  # Flask web application
```

## 🎮 How to Play

### Web Interface
1. Run `python main.py --web`
2. Open browser to `http://localhost:5000`
3. Select difficulty and click "New Game"
4. Fill in the numbers (1-9 for 9x9 grid)
5. Click "Check Solution" when done

### Command Line
1. Run `python main.py --cli`
2. Enter board size (3 for 9x9, 4 for 16x16)
3. Select difficulty level
4. Choose whether to see the solution

## 🔧 Development

### Installing Dependencies
```bash
pip install -r requirements.txt
```

### Running in Development Mode
```bash
python main.py --web --debug
```

### Project Architecture

- **`sudoku_core.py`**: Contains the `SudokuGame` class with all core logic
- **`web_interface.py`**: Flask application with HTML templates
- **`cli_interface.py`**: Command-line interface functions
- **`main.py`**: Entry point with argument parsing
- **`config.py`**: Configuration settings

## 🎯 Difficulty Levels

- **Easy**: 45% of cells pre-filled
- **Medium**: 35% of cells pre-filled  
- **Hard**: 25% of cells pre-filled

## 🛠️ Customization

You can modify game settings in `config.py`:
- Default board sizes
- Difficulty percentages
- Web server settings
- UI preferences

## 📋 Requirements

- Python 3.6+
- Flask 2.3.3+

## 🤝 Contributing

Feel free to submit issues, feature requests, or pull requests to improve the game!

## 📄 License

This project is open source and available under the MIT License.
