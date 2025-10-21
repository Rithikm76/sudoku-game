"""
Web Interface for Sudoku Game
============================

This module provides a Flask web interface for playing Sudoku.
"""

from flask import Flask, render_template_string, request, jsonify, redirect, url_for
from .sudoku_core import SudokuGame

app = Flask(__name__)
current_game = None

# HTML Template
MAIN_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Sudoku Game</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            margin: 0;
            padding: 20px;
            min-height: 100vh;
        }
        .container {
            max-width: 800px;
            margin: 0 auto;
            background: white;
            border-radius: 15px;
            box-shadow: 0 20px 40px rgba(0,0,0,0.1);
            overflow: hidden;
        }
        .header {
            background: linear-gradient(45deg, #667eea, #764ba2);
            color: white;
            padding: 20px;
            text-align: center;
        }
        .header h1 {
            margin: 0;
            font-size: 2.5em;
            font-weight: 300;
        }
        .controls {
            padding: 20px;
            background: #f8f9fa;
            border-bottom: 1px solid #dee2e6;
        }
        .controls form {
            display: inline-block;
            margin: 5px;
        }
        .btn {
            background: linear-gradient(45deg, #667eea, #764ba2);
            color: white;
            border: none;
            padding: 10px 20px;
            border-radius: 25px;
            cursor: pointer;
            font-size: 14px;
            transition: all 0.3s;
        }
        .btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(0,0,0,0.2);
        }
        .btn-danger {
            background: linear-gradient(45deg, #ff6b6b, #ee5a52);
        }
        .btn-success {
            background: linear-gradient(45deg, #51cf66, #40c057);
        }
        .game-board {
            padding: 20px;
            text-align: center;
        }
        .sudoku-grid {
            display: inline-block;
            border: 3px solid #333;
            background: #fff;
        }
        .sudoku-row {
            display: flex;
        }
        .sudoku-cell {
            width: 40px;
            height: 40px;
            border: 1px solid #ccc;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 18px;
            font-weight: bold;
            background: white;
            transition: all 0.2s;
        }
        .sudoku-cell:hover {
            background: #f0f0f0;
        }
        .sudoku-cell input {
            width: 100%;
            height: 100%;
            border: none;
            text-align: center;
            font-size: 18px;
            font-weight: bold;
            background: transparent;
        }
        .sudoku-cell input:focus {
            outline: none;
            background: #e3f2fd;
        }
        .box-border-right {
            border-right: 3px solid #333 !important;
        }
        .box-border-bottom {
            border-bottom: 3px solid #333 !important;
        }
        .status {
            padding: 20px;
            text-align: center;
            font-size: 18px;
        }
        .status.success {
            color: #51cf66;
            background: #d3f9d8;
        }
        .status.error {
            color: #ff6b6b;
            background: #ffe0e0;
        }
        .difficulty-selector {
            margin: 10px 0;
        }
        .difficulty-selector select {
            padding: 8px 15px;
            border: 2px solid #ddd;
            border-radius: 20px;
            font-size: 14px;
            background: white;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🧩 Sudoku Game</h1>
            <p>Challenge your mind with the classic number puzzle!</p>
        </div>
        
        <div class="controls">
            <form method="post" action="{{ url_for('new_game') }}">
                <div class="difficulty-selector">
                    <select name="difficulty">
                        <option value="easy">Easy</option>
                        <option value="medium" selected>Medium</option>
                        <option value="hard">Hard</option>
                    </select>
                </div>
                <button type="submit" class="btn">🎮 New Game</button>
            </form>
            
            <form method="post" action="{{ url_for('solve_game') }}">
                <button type="submit" class="btn btn-success">✅ Solve</button>
            </form>
            
            <form method="post" action="{{ url_for('check_solution') }}">
                <button type="submit" class="btn btn-danger">🔍 Check Solution</button>
            </form>
        </div>
        
        <div class="game-board">
            {% if symbols %}
                <div class="sudoku-grid">
                    <form method="post" action="{{ url_for('update_board') }}">
                        {% for row in range(grid_size) %}
                            <div class="sudoku-row">
                                {% for group in range(block_size) %}
                                    {% for index in range(block_size) %}
                                        <div class="sudoku-cell {% if group == block_size-1 %}box-border-right{% endif %} {% if row == grid_size-1 %}box-border-bottom{% endif %}">
                                            {% set value = symbols[row * grid_size + group * block_size + index] %}
                                            <input type="number" 
                                                   name="cell_{{ row }}_{{ group }}_{{ index }}" 
                                                   value="{% if value != 0 %}{{ value }}{% endif %}"
                                                   min="1" 
                                                   max="{{ grid_size }}"
                                                   {% if value != 0 %}readonly style="background: #e9ecef;"{% endif %}>
                                        </div>
                                    {% endfor %}
                                {% endfor %}
                            </div>
                        {% endfor %}
                        <br><br>
                        <button type="submit" class="btn">💾 Save Changes</button>
                    </form>
                </div>
            {% else %}
                <p>Click "New Game" to start playing!</p>
            {% endif %}
        </div>
        
        {% if status %}
            <div class="status {{ status.type }}">
                {{ status.message }}
            </div>
        {% endif %}
    </div>
</body>
</html>
"""


@app.route('/')
def index():
    """Main game page"""
    global current_game
    symbols = None
    grid_size = 9
    block_size = 3
    
    if current_game:
        symbols = current_game.get_board_flat()
        grid_size = current_game.grid_size
        block_size = current_game.block_size
    
    return render_template_string(MAIN_TEMPLATE, 
                                symbols=symbols, 
                                grid_size=grid_size, 
                                block_size=block_size)


@app.route('/new_game', methods=['POST'])
def new_game():
    """Start a new game"""
    global current_game
    difficulty = request.form.get('difficulty', 'medium')
    current_game = SudokuGame(block_size=3)
    current_game.generate_puzzle(difficulty)
    return redirect(url_for('index'))


@app.route('/solve_game', methods=['POST'])
def solve_game():
    """Solve the current puzzle"""
    global current_game
    if current_game:
        current_game.solve_puzzle()
    return redirect(url_for('index'))


@app.route('/check_solution', methods=['POST'])
def check_solution():
    """Check if current solution is correct"""
    global current_game
    if current_game and current_game.is_solved_correctly():
        return redirect(url_for('index', status={'type': 'success', 'message': '🎉 Congratulations! Your solution is correct!'}))
    else:
        return redirect(url_for('index', status={'type': 'error', 'message': '❌ Solution is incorrect. Keep trying!'}))


@app.route('/update_board', methods=['POST'])
def update_board():
    """Update the board with user input"""
    global current_game
    if current_game:
        for row in range(current_game.grid_size):
            for group in range(current_game.block_size):
                for index in range(current_game.block_size):
                    cell_name = f'cell_{row}_{group}_{index}'
                    value = request.form.get(cell_name, '')
                    if value.isdigit():
                        current_game.set_value(row, group, index, int(value))
                    else:
                        current_game.set_value(row, group, index, 0)
    return redirect(url_for('index'))


def run_web_app(debug=True, host='0.0.0.0', port=5000):
    """Run the Flask web application"""
    print("🌐 Starting Sudoku Web Interface...")
    print(f"Open your browser and go to: http://{host}:{port}")
    print("Press Ctrl+C to stop the server")
    app.run(debug=debug, host=host, port=port)


if __name__ == "__main__":
    run_web_app()
