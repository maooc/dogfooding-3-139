import pygame
from config import (
    SCREEN_WIDTH, SCREEN_HEIGHT, GRID_SIZE,
    BLACK, WHITE, GRAY, SNAKE_HEAD_COLOR, SNAKE_BODY_COLOR, FOOD_COLOR,
    FONT_SIZE_LARGE, FONT_SIZE_MEDIUM, FONT_SIZE_SMALL
)


class Renderer:
    """Handle all rendering operations for the game.

    Separates drawing logic from game state management.
    """

    def __init__(self, screen):
        self.screen = screen
        self._init_fonts()

    def _init_fonts(self):
        """Initialize font objects for different text sizes."""
        self.font_large = pygame.font.Font(None, FONT_SIZE_LARGE)
        self.font_medium = pygame.font.Font(None, FONT_SIZE_MEDIUM)
        self.font_small = pygame.font.Font(None, FONT_SIZE_SMALL)

    def clear(self):
        """Clear the screen with background color."""
        self.screen.fill(BLACK)

    def draw_grid(self):
        """Draw the grid lines overlay on the game area."""
        for x in range(0, SCREEN_WIDTH, GRID_SIZE):
            pygame.draw.line(self.screen, GRAY, (x, 0), (x, SCREEN_HEIGHT))
        for y in range(0, SCREEN_HEIGHT, GRID_SIZE):
            pygame.draw.line(self.screen, GRAY, (0, y), (SCREEN_WIDTH, y))

    def draw_snake(self, snake_body):
        """Draw the snake on the screen.

        Args:
            snake_body: List of (x, y) tuples for each segment
        """
        for i, (x, y) in enumerate(snake_body):
            color = SNAKE_HEAD_COLOR if i == 0 else SNAKE_BODY_COLOR
            rect = pygame.Rect(x * GRID_SIZE, y * GRID_SIZE, GRID_SIZE - 1, GRID_SIZE - 1)
            pygame.draw.rect(self.screen, color, rect)

    def draw_food(self, position):
        """Draw the food item on the screen.

        Args:
            position: (x, y) tuple of food coordinates
        """
        x, y = position
        rect = pygame.Rect(x * GRID_SIZE, y * GRID_SIZE, GRID_SIZE - 1, GRID_SIZE - 1)
        pygame.draw.rect(self.screen, FOOD_COLOR, rect)

    def draw_score(self, score, high_score):
        """Draw current score and high score in screen corners.

        Args:
            score: Current game score
            high_score: Recorded high score
        """
        score_text = self.font_small.render(f"Score: {score}", True, WHITE)
        high_score_text = self.font_small.render(f"High Score: {high_score}", True, WHITE)
        self.screen.blit(score_text, (10, 10))
        self.screen.blit(high_score_text, (SCREEN_WIDTH - high_score_text.get_width() - 10, 10))

    def draw_start_screen(self):
        """Draw the start/welcome screen with game title and instructions."""
        title_text = self.font_large.render("SNAKE GAME", True, WHITE)
        start_text = self.font_medium.render("Press SPACE or ENTER to Start", True, WHITE)
        controls_text = self.font_small.render("Use Arrow Keys or WASD to Move", True, WHITE)

        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 80))
        start_rect = start_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        controls_rect = controls_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 60))

        self.screen.blit(title_text, title_rect)
        self.screen.blit(start_text, start_rect)
        self.screen.blit(controls_text, controls_rect)

    def draw_game_over_screen(self, score):
        """Draw the game over screen with final score.

        Args:
            score: Final game score
        """
        game_over_text = self.font_large.render("GAME OVER", True, WHITE)
        score_text = self.font_medium.render(f"Final Score: {score}", True, WHITE)
        restart_text = self.font_small.render("Press SPACE or ENTER to Restart", True, WHITE)

        game_over_rect = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 60))
        score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 60))

        self.screen.blit(game_over_text, game_over_rect)
        self.screen.blit(score_text, score_rect)
        self.screen.blit(restart_text, restart_rect)

    def present(self):
        """Update the display with all rendered content."""
        pygame.display.flip()
