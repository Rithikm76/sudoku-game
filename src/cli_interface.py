"""
Command Line Interface for Sudoku Game
======================================

This module provides a command-line interface for playing Sudoku.
"""

from .sudoku_core import SudokuGame


def get_board_size() -> int:
    """Get board size from user input"""
    while True:
        try:
            block_size = int(input("Enter block size (3 for 9x9, 4 for 16x16): "))
            if 2 <= block_size <= 5:
                return block_size
            else:
                print("Please enter a number between 2 and 5.")
        except ValueError:
            print("Please enter a valid number.")


def get_difficulty() -> str:
    """Get difficulty level from user input"""
    print("\nChoose difficulty:")
    print("1. Easy (45% clues)")
    print("2. Medium (35% clues)")
    print("3. Hard (25% clues)")
    
    while True:
        try:
            difficulty_choice = int(input("Enter difficulty (1-3): "))
            if difficulty_choice in [1, 2, 3]:
                return ['easy', 'medium', 'hard'][difficulty_choice - 1]
            else:
                print("Please enter 1, 2, or 3.")
        except ValueError:
            print("Please enter a valid number.")


def cli_interface():
    """Main command line interface"""
    print("🧩 Welcome to Sudoku Game!")
    print("=" * 50)
    
    # Get board size and difficulty
    block_size = get_board_size()
    difficulty = get_difficulty()
    
    # Create and generate game
    game = SudokuGame(block_size=block_size)
    print(f"\nGenerating {difficulty} {game.grid_size}x{game.grid_size} Sudoku puzzle...")
    
    if game.generate_puzzle(difficulty):
        print(f"\nGenerated Sudoku Puzzle ({difficulty}):")
        game.print_board()
        
        # Ask if user wants to see solution
        while True:
            show_solution = input("\nWould you like to see the solution? (y/n): ").lower()
            if show_solution in ['y', 'yes']:
                print("\nSolving puzzle...")
                if game.solve_puzzle():
                    print("Solved Sudoku:")
                    game.print_board()
                    if game.is_solved_correctly():
                        print("✅ Solution is correct!")
                    else:
                        print("❌ Solution verification failed!")
                else:
                    print("❌ Failed to solve the puzzle!")
                break
            elif show_solution in ['n', 'no']:
                print("Good luck solving it yourself! 🍀")
                break
            else:
                print("Please enter 'y' or 'n'.")
    else:
        print("❌ Failed to generate puzzle!")


def generate_multiple_puzzles():
    """Generate and display multiple puzzles"""
    print("🧩 Sudoku Puzzle Generator")
    print("=" * 40)
    
    # Generate multiple puzzles
    for difficulty in ['easy', 'medium', 'hard']:
        print(f"\n{difficulty.upper()} PUZZLE:")
        print("-" * 20)
        game = SudokuGame(block_size=3)
        if game.generate_puzzle(difficulty):
            game.print_board()
        else:
            print(f"Failed to generate {difficulty} puzzle")


if __name__ == "__main__":
    cli_interface()
