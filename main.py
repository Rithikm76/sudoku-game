#!/usr/bin/env python3
"""
Sudoku Game - Main Entry Point
==============================

This is the main entry point for the Sudoku game application.
It provides multiple interfaces: web, CLI, and puzzle generation.

Usage:
    Web Interface: python main.py --web
    CLI Interface: python main.py --cli
    Generate Only: python main.py --generate
    Help: python main.py --help
"""

import argparse
import sys
import os

# Add src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src import cli_interface, generate_multiple_puzzles, run_web_app


def main():
    """Main function with argument parsing"""
    parser = argparse.ArgumentParser(
        description='Complete Sudoku Game with multiple interfaces',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py --web          # Start web interface
  python main.py --cli          # Start command line interface  
  python main.py --generate     # Generate sample puzzles
        """
    )
    
    parser.add_argument(
        '--web', 
        action='store_true', 
        help='Start web interface (Flask app)'
    )
    parser.add_argument(
        '--cli', 
        action='store_true', 
        help='Start command line interface'
    )
    parser.add_argument(
        '--generate', 
        action='store_true', 
        help='Generate sample puzzles'
    )
    parser.add_argument(
        '--port', 
        type=int, 
        default=5000, 
        help='Port for web interface (default: 5000)'
    )
    parser.add_argument(
        '--host', 
        default='0.0.0.0', 
        help='Host for web interface (default: 0.0.0.0)'
    )
    parser.add_argument(
        '--debug', 
        action='store_true', 
        help='Enable debug mode for web interface'
    )
    
    args = parser.parse_args()
    
    # Check if at least one mode is specified
    if not any([args.web, args.cli, args.generate]):
        parser.print_help()
        print("\n" + "="*60)
        print("🚀 Quick Start:")
        print("  python main.py --web     # Web interface (recommended)")
        print("  python main.py --cli     # Command line")
        print("  python main.py --generate # Generate puzzles")
        return
    
    try:
        if args.web:
            print("🌐 Starting Sudoku Web Interface...")
            run_web_app(debug=args.debug, host=args.host, port=args.port)
            
        elif args.cli:
            cli_interface()
            
        elif args.generate:
            generate_multiple_puzzles()
            
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")
    except Exception as e:
        print(f"❌ Error: {e}")
        if args.debug:
            import traceback
            traceback.print_exc()


if __name__ == "__main__":
    main()
