import pygame
from enum import Enum
from config import SCREEN_WIDTH, SCREEN_HEIGHT, FPS, HIGH_SCORE_FILE
from entities import Snake, Food
from input_handler import InputHandler
from renderer import Renderer


class GameState(Enum):
    """Enumeration of possible game states."""
    START = 1
    PLAYING = 2
    GAME_OVER = 3


class Game:
    """Main game class that coordinates all game components.

    Manages the game loop, state transitions, and component interactions.
    """

    def __init__(self):
        pygame.init()
        pygame.display.set_caption("Snake Game")
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.clock = pygame.time.Clock()

        self.snake = Snake()
        self.food = Food()
        self.input_handler = InputHandler()
        self.renderer = Renderer(self.screen)

        self.state = GameState.START
        self.score = 0
        self.high_score = self._load_high_score()

    def _load_high_score(self):
        """Load high score from file.

        Returns:
            High score as integer, 0 if file doesn't exist
        """
        try:
            with open(HIGH_SCORE_FILE, "r") as f:
                return int(f.read().strip())
        except (FileNotFoundError, ValueError):
            return 0

    def _save_high_score(self):
        """Save current high score to file."""
        with open(HIGH_SCORE_FILE, "w") as f:
            f.write(str(self.high_score))

    def _reset_game(self):
        """Reset game to initial state for new round."""
        self.snake.reset()
        self.food.respawn(self.snake.get_body())
        self.score = 0

    def _update_high_score(self):
        """Update and save high score if current score is higher."""
        if self.score > self.high_score:
            self.high_score = self.score
            self._save_high_score()

    def _handle_start_state(self):
        """Handle user input in start screen state."""
        if self.input_handler.should_start():
            self._reset_game()
            self.state = GameState.PLAYING

    def _handle_playing_state(self):
        """Update game logic for playing state.

        Handles movement, collision detection, and scoring.
        """
        direction_change = self.input_handler.get_direction_change()
        if direction_change:
            self.snake.change_direction(direction_change)

        self.snake.move()

        if self.snake.check_collision_with_walls() or self.snake.check_collision_with_self():
            self._update_high_score()
            self.state = GameState.GAME_OVER
            return

        if self.snake.get_head_position() == self.food.get_position():
            self.snake.grow()
            self.score += 10
            self.food.respawn(self.snake.get_body())

    def _handle_game_over_state(self):
        """Handle user input in game over state."""
        if self.input_handler.should_restart():
            self._reset_game()
            self.state = GameState.PLAYING

    def _render(self):
        """Render current game state to the screen."""
        self.renderer.clear()

        if self.state == GameState.START:
            self.renderer.draw_start_screen()
        elif self.state == GameState.PLAYING:
            self.renderer.draw_grid()
            self.renderer.draw_snake(self.snake.get_body())
            self.renderer.draw_food(self.food.get_position())
            self.renderer.draw_score(self.score, self.high_score)
        elif self.state == GameState.GAME_OVER:
            self.renderer.draw_game_over_screen(self.score)

        self.renderer.present()

    def run(self):
        """Start the main game loop.

        Processes input, updates game state, and renders each frame.
        """
        while True:
            self.input_handler.process_events()

            if self.input_handler.should_quit():
                break

            if self.state == GameState.START:
                self._handle_start_state()
            elif self.state == GameState.PLAYING:
                self._handle_playing_state()
            elif self.state == GameState.GAME_OVER:
                self._handle_game_over_state()

            self._render()
            self.clock.tick(FPS)

        pygame.quit()


if __name__ == "__main__":
    game = Game()
    game.run()
