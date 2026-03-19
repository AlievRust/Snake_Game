"""Food module."""

import random


class Food:
    """Represents food in the game."""

    def __init__(self):
        """Initialize food at a random position."""
        # Grid dimensions: 640x480 window with 20px cells = 32x24 grid
        self.width_cells = 32
        self.height_cells = 24
        self.position = self._get_random_position()

    def _get_random_position(self):
        """Get a random position on the grid."""
        x = random.randint(0, self.width_cells - 1)
        y = random.randint(0, self.height_cells - 1)
        return (x, y)

    def respawn(self, snake_cells):
        """Respawn food at a new position avoiding snake cells."""
        snake_cells_set = set(snake_cells)
        new_position = self._get_random_position()
        
        # Keep trying until we find a position not on the snake
        while new_position in snake_cells_set:
            new_position = self._get_random_position()
        
        self.position = new_position

    def get_position(self):
        """Return the current position of the food."""
        return self.position
