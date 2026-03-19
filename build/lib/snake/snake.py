"""Snake model module."""

from typing import List, Tuple


class Snake:
    """Represents the snake entity in the game."""

    def __init__(self):
        """Initialize a new snake."""
        # Start in the middle with 3 segments
        self.body = [(10, 10), (9, 10), (8, 10)]
        self.direction = (1, 0)  # Moving right
        self.grow_pending = False

    def move(self):
        """Move the snake one step forward."""
        head_x, head_y = self.body[0]
        dir_x, dir_y = self.direction
        new_head = (head_x + dir_x, head_y + dir_y)
        
        self.body.insert(0, new_head)
        
        if not self.grow_pending:
            self.body.pop()
        self.grow_pending = False

    def grow(self):
        """Make the snake grow by one segment."""
        self.grow_pending = True

    def turn(self, direction: str):
        """Change the snake's direction."""
        direction_map = {
            'up': (0, -1),
            'down': (0, 1),
            'left': (-1, 0),
            'right': (1, 0)
        }
        
        new_direction = direction_map.get(direction)
        if new_direction:
            # Prevent reversing direction
            if (new_direction[0] * -1, new_direction[1] * -1) != self.direction:
                self.direction = new_direction

    def get_head_position(self) -> Tuple[int, int]:
        """Return the position of the snake's head."""
        return self.body[0]

    def get_body(self) -> List[Tuple[int, int]]:
        """Return all body segments of the snake."""
        return self.body

    def check_self_collision(self) -> bool:
        """Check if the snake has collided with itself."""
        return self.get_head_position() in self.body[1:]
