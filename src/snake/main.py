"""Main entry point for Snake game."""

import sys

try:
    import pygame
except ImportError:
    print("Error: pygame is not installed.")
    print("Install it with: pip install pygame")
    sys.exit(1)

from snake.game import Game


def main():
    """Start the Snake game."""
    game = Game()
    game.run()


if __name__ == "__main__":
    main()