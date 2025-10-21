"""
Sudoku Core Logic Module
========================

This module contains the core Sudoku game logic including:
- Board representation and manipulation
- Validation algorithms
- Puzzle generation and solving
- Game state management
"""

import random
from typing import List, Tuple, Optional


class SudokuGame:
    """Complete Sudoku game implementation with 3D board structure"""
    
    def __init__(self, block_size: int = 3):
        """
        Initialize a new Sudoku game
        
        Args:
            block_size: Size of each box (3 for 9x9, 4 for 16x16, etc.)
        """
        self.block_size = block_size
        self.grid_size = block_size * block_size
        self.board = self._create_empty_board()
        self.backtrack_count = 0
        self.box_row_ranges = [range(i, i + block_size) for i in range(0, self.grid_size, block_size)]
        
    def _create_empty_board(self) -> List[List[List[int]]]:
        """Create empty 3D Sudoku board structure"""
        return [[[0 for _ in range(self.block_size)] for _ in range(self.block_size)] for _ in range(self.grid_size)]
    
    def print_board(self, show_zeros: bool = False) -> None:
        """Print the board in a readable format"""
        for row in range(self.grid_size):
            row_output = []
            for group in range(self.block_size):
                row_output.append(" ".join(
                    str(num) if num != 0 or show_zeros else ' ' 
                    for num in self.board[row][group]
                ))
            print(" ".join(row_output))
        print()
    
    def is_in_row(self, row: int, num: int) -> bool:
        """Check if number exists in the given row"""
        return any(num in group for group in self.board[row])
    
    def is_in_col(self, group: int, index: int, num: int) -> bool:
        """Check if number exists in the given column"""
        return any(self.board[row][group][index] == num for row in range(self.grid_size))
    
    def is_in_box(self, row: int, group: int, num: int) -> bool:
        """Check if number exists in the same box"""
        for row_range in self.box_row_ranges:
            if row in row_range:
                for r in row_range:
                    for val in self.board[r][group]:
                        if val == num:
                            return True
                break
        return False
    
    def is_valid_placement(self, row: int, group: int, index: int, num: int) -> bool:
        """Check if placing number at position is valid"""
        return not (
            self.is_in_row(row, num) or
            self.is_in_col(group, index, num) or
            self.is_in_box(row, group, num)
        )
    
    def set_value(self, row: int, group: int, index: int, num: int) -> None:
        """Set value at specific position"""
        self.board[row][group][index] = num
    
    def get_value(self, row: int, group: int, index: int) -> int:
        """Get value at specific position"""
        return self.board[row][group][index]
    
    def is_empty(self, row: int, group: int, index: int) -> bool:
        """Check if cell is empty"""
        return self.board[row][group][index] == 0
    
    def fill_board(self) -> bool:
        """Fill the board using backtracking algorithm"""
        for row in range(self.grid_size):
            for group in range(self.block_size):
                for index in range(self.block_size):
                    if self.board[row][group][index] == 0:
                        nums = list(range(1, self.grid_size + 1))
                        random.shuffle(nums)
                        for num in nums:
                            if self.is_valid_placement(row, group, index, num):
                                self.set_value(row, group, index, num)
                                if self.fill_board():
                                    return True
                                self.board[row][group][index] = 0
                                self.backtrack_count += 1
                        return False
        return True
    
    def solve_puzzle(self) -> bool:
        """Solve the current puzzle"""
        original_board = [[[self.board[r][g][i] for i in range(self.block_size)] 
                          for g in range(self.block_size)] for r in range(self.grid_size)]
        
        if self.fill_board():
            return True
        else:
            self.board = original_board
            return False
    
    def is_solved_correctly(self) -> bool:
        """Verify if the puzzle is solved correctly"""
        expected = list(range(1, self.grid_size + 1))
        
        # Check each row
        for row in range(self.grid_size):
            row_values = [num for group in self.board[row] for num in group]
            if sorted(row_values) != expected:
                return False
        
        # Check each column
        for group in range(self.block_size):
            for index in range(self.block_size):
                col_values = [self.board[row][group][index] for row in range(self.grid_size)]
                if sorted(col_values) != expected:
                    return False
        
        # Check each box
        for group in range(self.block_size):
            for row_range in self.box_row_ranges:
                box_values = [self.board[r][group][i] for r in row_range for i in range(self.block_size)]
                if sorted(box_values) != expected:
                    return False
        
        return True
    
    def generate_puzzle(self, difficulty: str = 'medium') -> bool:
        """
        Generate a new puzzle with specified difficulty
        
        Args:
            difficulty: 'easy', 'medium', or 'hard'
            
        Returns:
            True if successful, False otherwise
        """
        # Fill complete board first
        if not self.fill_board():
            return False
        
        # Define clue counts for different difficulties
        total_cells = self.grid_size * self.grid_size
        difficulty_clues = {
            'easy': int(total_cells * 0.45),
            'medium': int(total_cells * 0.35),
            'hard': int(total_cells * 0.25)
        }
        
        clues = difficulty_clues.get(difficulty, difficulty_clues['medium'])
        clues = max(17, min(clues, total_cells))  # Ensure valid range
        
        # Remove cells to create puzzle
        cells_to_remove = total_cells - clues
        indices = [(r, g, i) for r in range(self.grid_size) 
                  for g in range(self.block_size) for i in range(self.block_size)]
        random.shuffle(indices)
        
        for _ in range(cells_to_remove):
            row, group, index = indices.pop()
            self.board[row][group][index] = 0
        
        return True
    
    def get_board_flat(self) -> List[int]:
        """Get board as flat list for web interface"""
        flat_board = []
        for row in range(self.grid_size):
            for group in range(self.block_size):
                for index in range(self.block_size):
                    flat_board.append(self.board[row][group][index])
        return flat_board
    
    def set_board_flat(self, flat_board: List[int]) -> None:
        """Set board from flat list"""
        idx = 0
        for row in range(self.grid_size):
            for group in range(self.block_size):
                for index in range(self.block_size):
                    self.board[row][group][index] = flat_board[idx]
                    idx += 1
    
    def copy(self) -> 'SudokuGame':
        """Create a copy of the current game"""
        new_game = SudokuGame(self.block_size)
        new_game.board = [[[self.board[r][g][i] for i in range(self.block_size)] 
                          for g in range(self.block_size)] for r in range(self.grid_size)]
        return new_game
    
    def get_difficulty_info(self) -> dict:
        """Get information about difficulty levels"""
        total_cells = self.grid_size * self.grid_size
        return {
            'easy': int(total_cells * 0.45),
            'medium': int(total_cells * 0.35),
            'hard': int(total_cells * 0.25),
            'total_cells': total_cells
        }
