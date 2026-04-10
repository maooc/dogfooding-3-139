import random
from config import GRID_WIDTH, GRID_HEIGHT, UP, DOWN, LEFT, RIGHT


class Snake:
    """Snake entity representing the player-controlled snake in the game."""

    def __init__(self):
        self.reset()

    def reset(self):
        """Reset snake to initial state at center of the grid."""
        self.body = [(GRID_WIDTH // 2, GRID_HEIGHT // 2)]
        self.direction = RIGHT
        self.grow_pending = 0

    def move(self):
        """Move snake one step in current direction, handling growth if needed."""
        head_x, head_y = self.body[0]
        dir_x, dir_y = self.direction
        new_head = (head_x + dir_x, head_y + dir_y)
        self.body.insert(0, new_head)
        if self.grow_pending > 0:
            self.grow_pending -= 1
        else:
            self.body.pop()

    def grow(self):
        """Mark snake to grow by one segment on next move."""
        self.grow_pending += 1

    def change_direction(self, new_direction):
        """Change movement direction, preventing 180-degree turns.

        Args:
            new_direction: Tuple representing direction vector (dx, dy)
        """
        if (new_direction[0] * -1, new_direction[1] * -1) != self.direction:
            self.direction = new_direction

    def check_collision_with_walls(self):
        """Check if snake head has collided with screen boundaries.

        Returns:
            True if collision detected, False otherwise
        """
        head_x, head_y = self.body[0]
        return head_x < 0 or head_x >= GRID_WIDTH or head_y < 0 or head_y >= GRID_HEIGHT

    def check_collision_with_self(self):
        """Check if snake head has collided with its own body.

        Returns:
            True if collision detected, False otherwise
        """
        return self.body[0] in self.body[1:]

    def get_head_position(self):
        """Get coordinates of snake's head.

        Returns:
            Tuple of (x, y) grid coordinates
        """
        return self.body[0]

    def get_body(self):
        """Get full list of snake body segments.

        Returns:
            List of (x, y) tuples representing each body segment
        """
        return self.body


class Food:
    """Food entity that snake eats to grow and score points."""

    def __init__(self):
        self.position = (0, 0)
        self.respawn([])

    def respawn(self, snake_body):
        """Spawn food at random position not overlapping with snake.

        Args:
            snake_body: List of snake body positions to avoid
        """
        while True:
            x = random.randint(0, GRID_WIDTH - 1)
            y = random.randint(0, GRID_HEIGHT - 1)
            if (x, y) not in snake_body:
                self.position = (x, y)
                break

    def get_position(self):
        """Get current food position.

        Returns:
            Tuple of (x, y) grid coordinates
        """
        return self.position
